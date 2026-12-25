#!/usr/bin/env python3
"""Unattended scheduler for the GRAM nuclear experiments on Kaggle.

Run by cron every 15 minutes (standard library only). Each tick it:
  0. gates everything on `env`: a tiny kernel that must see a GPU and the
     internet (Kaggle grants neither until the account is phone-verified);
     until it passes it is re-run every 30 minutes;
  1. then runs the data kernel and the GPU `probe` (real sizes, ~30 steps);
     the experiments start only once both have succeeded, at most
     MAX_GPU_CONCURRENT at once;
  2. downloads results.json / progress.json / the log of each finished kernel;
  3. when Kaggle refuses a run for quota or session limits, marks the stage
     waiting_quota and simply tries again on later ticks, so the work resumes
     by itself when the weekly GPU quota resets;
  4. retries a crashed kernel once, then gives up on it;
  5. when every stage is finished or failed, writes results/REPORT.md and
     removes its own crontab line.

State: results/state.json   Log: results/orchestrator.log
"""
import datetime
import fcntl
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
KDIR = os.path.join(ROOT, "kaggle", "kernels")
RES = os.path.join(ROOT, "results")
STATE = os.path.join(RES, "state.json")
USER = "mukulnamagiripm"
KAGGLE = os.path.expanduser("~/.local/bin/kaggle")
TOKEN_FILE = os.path.expanduser("~/.config/gram-nuclear/kaggle_token")
STAGES = ["env", "data", "probe", "gram", "baseline", "filter", "retrofit"]
GPU_STAGES = ["gram", "baseline", "filter", "retrofit"]
ACCEL = {"env", "probe", *GPU_STAGES}  # pushed with --accelerator
ACCELERATOR = "NvidiaTeslaT4"
ENV_RETRY_MIN = 30
MAX_GPU_CONCURRENT = 2
MAX_ATTEMPTS = 2
CRON_TAG = "gram_nuclear/orchestrate.py"
WAIT_PATTERNS = re.compile(r"quota|session count|maximum .*session|too many|rate limit|429|"
                           r"exceeded|no gpu|not available|insufficient", re.I)


def now():
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def log(msg):
    line = f"{now()} {msg}"
    print(line, flush=True)
    with open(os.path.join(RES, "orchestrator.log"), "a") as f:
        f.write(line + "\n")


def kaggle(*args, timeout=900):
    env = dict(os.environ, KAGGLE_API_TOKEN=open(TOKEN_FILE).read().strip())
    try:
        p = subprocess.run([KAGGLE, *args], capture_output=True, text=True, timeout=timeout, env=env)
        return p.returncode, (p.stdout + p.stderr).strip()
    except subprocess.TimeoutExpired:
        return 1, "timeout"


def slug(stage):
    return f"gram-nuclear-{stage}"


def remote_status(stage):
    rc, out = kaggle("kernels", "status", f"{USER}/{slug(stage)}", timeout=120)
    o = out.lower()
    for word in ("complete", "error", "cancel", "running", "queued"):
        if word in o:
            return word, out
    return "unknown", out


def push(stage, st):
    extra = ["--accelerator", ACCELERATOR] if stage in ACCEL else []
    rc, out = kaggle("kernels", "push", "-p", os.path.join(KDIR, stage), *extra)
    s = st["stages"][stage]
    others = any(st["stages"][g]["status"] == "running" for g in GPU_STAGES if g != stage)
    if "successfully pushed" in out.lower():
        s.update(status="running", pushed_at=now(), attempts=s.get("attempts", 0) + 1)
        log(f"{stage}: pushed (attempt {s['attempts']})")
    elif WAIT_PATTERNS.search(out) or (stage in GPU_STAGES and others):
        s.update(status="waiting_quota", note=out[-300:])
        log(f"{stage}: Kaggle refused for now, will retry: {out[-200:]}")
    else:
        s["push_failures"] = s.get("push_failures", 0) + 1
        s["note"] = out[-300:]
        log(f"{stage}: push failed ({s['push_failures']}): {out[-300:]}")
        if s["push_failures"] >= 6:
            s["status"] = "failed"


def fetch(stage, pattern):
    d = os.path.join(RES, stage)
    os.makedirs(d, exist_ok=True)
    kaggle("kernels", "output", f"{USER}/{slug(stage)}", "-p", d, "-o", "-q", "--file-pattern", pattern)
    return d


def log_tail(stage):
    d = fetch(stage, r".*\.log$")
    txt = ""
    for f in os.listdir(d):
        if f.endswith(".log"):
            raw = open(os.path.join(d, f), errors="replace").read()
            try:  # Kaggle logs are a JSON list of {"stream_name", "time", "data"}
                raw = "".join(e.get("data", "") for e in json.loads(raw))
            except (ValueError, AttributeError):
                pass
            txt += raw[-8000:]
    return txt


def handle_running(stage, st):
    s = st["stages"][stage]
    word, raw = remote_status(stage)
    if word in ("running", "queued", "unknown"):
        if word != s.get("remote"):
            log(f"{stage}: {raw}")
        s["remote"] = word
        if stage in GPU_STAGES and word == "running":
            fetch(stage, r"progress\.json")
        return
    s["remote"] = word
    if stage == "env":
        tail = log_tail(stage)
        gpu = re.search(r"GPUs: ([1-9])", tail)
        net = "DNS huggingface.co" in tail and "DNS huggingface.co FAILED" not in tail
        if gpu and net:
            s["status"] = "complete"
            log(f"env: Kaggle now gives {gpu.group(1)} GPU(s) and internet")
        else:
            s.update(status="waiting_env", next_try=(datetime.datetime.now() + datetime.timedelta(
                minutes=ENV_RETRY_MIN)).strftime("%Y-%m-%d %H:%M:%S"))
            log(f"env: still no {'GPU' if not gpu else ''}{' / ' if not gpu and not net else ''}"
                f"{'internet' if not net else ''}; Kaggle phone verification needed; next check in {ENV_RETRY_MIN} min")
        return
    if stage == "probe":
        tail = log_tail(stage)
        ok = word == "complete" and '"gram": 0' in tail and '"retrofit": 0' in tail
        s["status"] = "complete" if ok else "failed"
        s["speed"] = re.findall(r"throughput after 20 steps: [^\n]+|peak GPU memory [0-9.]+ GB", tail)[-6:]
        log(f"probe: {'passed' if ok else 'FAILED; experiments held back'} {s['speed']}"
            + ("" if ok else f" Log tail: {tail[-600:]!r}"))
        return
    if word == "complete":
        if stage in GPU_STAGES:
            d = fetch(stage, r"(results|progress)\.json|.*\.log$")
            ok = os.path.exists(os.path.join(d, "results.json")) and \
                "finished" in json.load(open(os.path.join(d, "results.json")))
            s["status"] = "complete" if ok else "failed"
            log(f"{stage}: complete; results {'downloaded' if ok else 'MISSING'}")
        else:
            s["status"] = "complete"
            log(f"{stage}: complete")
        s["finished_at"] = now()
        return
    tail = log_tail(stage)
    s["last_error"] = tail[-1500:]
    if WAIT_PATTERNS.search(tail[-3000:]) and "Traceback" not in tail[-3000:]:
        s["status"] = "waiting_quota"
        log(f"{stage}: stopped by a Kaggle limit; will restart when allowed")
    elif s.get("attempts", 1) < MAX_ATTEMPTS:
        log(f"{stage}: {word}; retrying. Log tail: {tail[-400:]!r}")
        s["status"] = "pending"
    else:
        s["status"] = "failed"
        log(f"{stage}: {word} again; giving up. Log tail: {tail[-400:]!r}")


def remove_cron():
    p = subprocess.run(["crontab", "-l"], capture_output=True, text=True)
    if p.returncode != 0:
        return
    keep = [l for l in p.stdout.splitlines() if CRON_TAG not in l]
    subprocess.run(["crontab", "-"], input="\n".join(keep) + ("\n" if keep else ""), text=True)
    log("removed the crontab entry")


def main():
    os.makedirs(RES, exist_ok=True)
    lock = open(os.path.join(RES, ".lock"), "w")
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        return
    st = json.load(open(STATE)) if os.path.exists(STATE) else {"stages": {s: {"status": "pending"} for s in STAGES}}
    if st.get("finished"):
        remove_cron()
        return

    for stage in STAGES:
        st["stages"].setdefault(stage, {"status": "pending"})
        if st["stages"][stage]["status"] == "running":
            handle_running(stage, st)

    env = st["stages"]["env"]
    if env["status"] == "pending" or (env["status"] == "waiting_env" and now() >= env.get("next_try", "")):
        push("env", st)
    if env["status"] != "complete":
        st["updated"] = now()
        json.dump(st, open(STATE, "w"), indent=1)
        return

    for pre in ("data", "probe"):
        if st["stages"][pre]["status"] in ("pending", "waiting_quota"):
            push(pre, st)
        elif st["stages"][pre]["status"] == "failed":
            log(f"{pre} stage failed; experiments cannot run")
            for s in GPU_STAGES:
                if st["stages"][s]["status"] != "complete":
                    st["stages"][s]["status"] = "failed"

    if st["stages"]["data"]["status"] == "complete" and st["stages"]["probe"]["status"] == "complete":
        active = sum(st["stages"][s]["status"] == "running" for s in GPU_STAGES)
        for stage in GPU_STAGES:
            if active >= MAX_GPU_CONCURRENT:
                break
            if st["stages"][stage]["status"] in ("pending", "waiting_quota"):
                push(stage, st)
                if st["stages"][stage]["status"] == "running":
                    active += 1
                else:
                    break  # Kaggle said no; do not hammer it this tick

    st["updated"] = now()
    json.dump(st, open(STATE, "w"), indent=1)

    if all(st["stages"][s]["status"] in ("complete", "failed") for s in STAGES):
        p = subprocess.run([sys.executable, "-I", os.path.join(ROOT, "aggregate.py")], capture_output=True, text=True)
        log(f"aggregate: rc={p.returncode} {(p.stdout + p.stderr)[-500:]}")
        st["finished"] = now()
        json.dump(st, open(STATE, "w"), indent=1)
        remove_cron()


if __name__ == "__main__":
    main()
