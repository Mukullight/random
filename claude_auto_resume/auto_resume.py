#!/usr/bin/env python3
"""Restart Claude Code sessions that a usage limit stopped, once the limit resets.

Run every few minutes by the systemd user timer claude-auto-resume.timer.
It only reads local transcripts, so it uses no Claude usage while waiting.

A session is restarted only if all of these hold:
  * the last thing that happened in it is a usage-limit stop,
  * the reset time recorded with that stop has passed,
  * that stop has not been handled before,
  * it has not been auto-restarted MAX_IN_A_ROW times since you last typed in it.

Turn off:   touch ~/.claude/auto-resume/off     (delete the file to turn on)
Preview:    python3 ~/.claude/auto-resume/auto_resume.py --dry-run
History:    ~/.claude/auto-resume/log.txt
"""
import argparse, fcntl, json, os, re, subprocess, sys, time
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
MARK = "[auto-resume]"
PROMPT = (MARK + " The usage limit that stopped this session has reset. Continue the task from "
          "where it stopped. Files may have changed while you were stopped, so check the current "
          "state before redoing anything. If the task was already finished, just say so.")
GRACE = 120              # seconds to wait after the recorded reset time
MAX_AGE = 8 * 86400      # ignore stops older than this
MAX_IN_A_ROW = 3         # same cap Claude Code uses for its own automatic continue
MAX_TRIES = 3            # attempts at one stop before giving up on it
CHECK_AFTER = 20         # seconds before checking that a restarted session is running
MIN_FREE_MB = 600        # do not start another session when memory is shorter than this
TAIL = 4_000_000         # bytes of transcript read from the end


def text_of(d):
    c = (d.get("message") or {}).get("content")
    if isinstance(c, str):
        return c
    return " ".join(b.get("text", "") for b in c or [] if isinstance(b, dict))


def is_limit_stop(d):
    return bool(d.get("isApiErrorMessage")) and (
        d.get("apiError") == "usage_limit_reached"
        or (d.get("error") == "rate_limit" and "hit your" in text_of(d)))


def reset_time(d):
    info = (d.get("apiErrorParams") or {}).get("rate_limit_info") or d.get("quotaLimits") or {}
    if info.get("resetsAt"):
        return float(info["resetsAt"])
    # No recorded reset time: assume a full five-hour window from the stop.
    return datetime.fromisoformat(d["timestamp"].replace("Z", "+00:00")).timestamp() + 5 * 3600


def is_human(d):
    """A prompt a person typed, not a tool result, notification or restart."""
    if d.get("type") != "user" or d.get("isMeta"):
        return False
    c = (d.get("message") or {}).get("content")
    if isinstance(c, list) and any(isinstance(b, dict) and b.get("type") == "tool_result" for b in c):
        return False
    t = text_of(d).strip()
    return bool(t) and not t.startswith((MARK, "<task-notification", "<system-reminder", "<ide_"))


def read_tail(path):
    size = path.stat().st_size
    with open(path, "rb") as fh:
        if size > TAIL:
            fh.seek(size - TAIL)
            fh.readline()
        for raw in fh:
            try:
                d = json.loads(raw)
            except ValueError:
                continue
            if d.get("type") in ("user", "assistant") and not d.get("isSidechain"):
                yield d


def inspect(path):
    """Return details of the limit stop this session is sitting on, or None."""
    stop = mode = cwd = None
    in_a_row = 0
    want = path.parent.name
    for d in read_tail(path):
        mode = d.get("permissionMode") or mode
        c = d.get("cwd")
        if c and re.sub(r"[^A-Za-z0-9]", "-", c) == want:
            cwd = c
        if is_limit_stop(d):
            stop = d
        elif d["type"] == "assistant":
            stop = None
        elif is_human(d):
            stop, in_a_row = None, 0
        elif text_of(d).startswith(MARK):
            stop, in_a_row = None, in_a_row + 1
    if not stop:
        return None
    return {"id": path.stem, "stop": stop["uuid"], "reset": reset_time(stop),
            "in_a_row": in_a_row, "mode": mode, "cwd": cwd}


def free_mb():
    for line in open("/proc/meminfo"):
        if line.startswith("MemAvailable"):
            return int(line.split()[1]) // 1024
    return 10 ** 6


def permission_args(mode):
    # Keep the mode the session already had, but never restart unattended with all checks off.
    mode = {"default": "manual", "bypassPermissions": "auto"}.get(mode, mode)
    return ["--permission-mode", mode] if mode in ("manual", "acceptEdits", "auto", "plan", "dontAsk") else []


def start(s):
    """Continue the session in the background. Returns (worked, message)."""
    # The scope keeps the session alive after this script, and the service running it, end.
    cmd = ["systemd-run", "--user", "--scope", "--quiet", "--collect",
           "claude", "--bg", "--resume", s["id"], *permission_args(s["mode"]), PROMPT]
    try:
        r = subprocess.run(cmd, cwd=s["cwd"], capture_output=True, text=True, timeout=120,
                           stdin=subprocess.DEVNULL)
        out = " ".join((r.stdout + " " + r.stderr).split())
        m = re.search(r"backgrounded \S+ (\w+)", out)
        if r.returncode != 0 or not m:
            return False, out[:300]
        # Exit code 0 only means it was accepted, so check that it is really running.
        time.sleep(CHECK_AFTER)
        r = subprocess.run(["claude", "agents", "--json", "--all"], capture_output=True, text=True,
                           timeout=60, stdin=subprocess.DEVNULL)
        state = next((x.get("state") for x in json.loads(r.stdout) if x.get("id") == m[1]), "missing")
        return state not in ("failed", "missing"), f"as {m[1]}, state: {state} (open with: claude attach {m[1]})"
    except (OSError, ValueError, subprocess.TimeoutExpired) as e:
        return False, str(e)[:300]


def switched_off():
    if (HERE / "off").exists():
        return True
    try:
        settings = json.loads((Path.home() / ".claude/settings.json").read_text())
    except (OSError, ValueError):
        return False
    return settings.get("autoContinueAtUsageLimit") is False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--projects", type=Path, default=Path.home() / ".claude/projects")
    ap.add_argument("--state", type=Path, default=HERE / "handled.json")
    ap.add_argument("--now", type=float, default=time.time())
    a = ap.parse_args()

    def log(msg):
        line = f"{datetime.now():%Y-%m-%d %H:%M:%S} {msg}"
        print(line)
        if not a.dry_run:
            with open(HERE / "log.txt", "a") as fh:
                fh.write(line + "\n")

    if switched_off():
        return 0
    lock = open(HERE / ".lock", "w")
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        return 0
    try:
        state = json.loads(a.state.read_text())
    except (OSError, ValueError):
        state = {}
    handled, tried = state.setdefault("handled", {}), state.setdefault("tried", {})

    def save():
        a.state.write_text(json.dumps(state))

    due = []
    for path in a.projects.glob("*/*.jsonl"):
        if a.now - path.stat().st_mtime > MAX_AGE:
            continue
        s = inspect(path)
        if not s or s["stop"] in handled:
            continue
        if a.now < s["reset"] + GRACE:
            if a.dry_run:
                print(f"waiting  {s['id']}  resets {datetime.fromtimestamp(s['reset']):%d %b %H:%M}")
            continue
        due.append(s)

    for s in sorted(due, key=lambda s: s["reset"]):
        started = False
        if s["in_a_row"] >= MAX_IN_A_ROW:
            log(f"skipped  {s['id']}  already restarted {MAX_IN_A_ROW} times since you last typed in it")
        elif not s["cwd"] or not os.path.isdir(s["cwd"]):
            log(f"skipped  {s['id']}  its folder no longer exists")
        elif free_mb() < MIN_FREE_MB:
            if a.dry_run:
                print(f"held     {s['id']}  waiting for free memory")
            break                                   # try again on the next run
        elif a.dry_run:
            print(f"restart  {s['id']}  in {s['cwd']}  {' '.join(permission_args(s['mode']))}")
            continue
        else:
            ok, out = start(s)
            tries = tried.get(s["stop"], 0) + 1
            log(f"{'restarted' if ok else f'FAILED (try {tries} of {MAX_TRIES})'}  {s['id']}  {out}")
            if not ok and tries < MAX_TRIES:
                tried[s["stop"]] = tries
                save()
                continue                            # leave it for a later run, try the next one now
            started = True
        if not a.dry_run:
            handled[s["stop"]] = int(a.now)
            save()
            if started:
                break                               # one start per run, so they do not pile up
    return 0


if __name__ == "__main__":
    sys.exit(main())
