#!/usr/bin/env python3
"""Unattended scheduler for the GRAM nuclear experiments on Databricks Free Edition.

Run by cron every 15 minutes (standard library only; uses the databricks CLI
profile `newproject`). Each tick it:
  1. runs the CPU data job (tokenize the corpus + FineWeb-Edu into the volume)
     and the GPU probe (real model sizes for ~30 steps on an A10);
  2. once both succeed, runs the four experiments as serverless GPU jobs
     (GPU_1xA10), at most MAX_GPU_CONCURRENT at once;
  3. copies results.json / progress.json / train.log of each run from the
     volume to results/<stage>/;
  4. a run that dies without a Python traceback (fair-usage quota, no GPU
     capacity, cancelled, platform error) is retried after WAIT_MIN minutes,
     so the work resumes by itself when the daily quota comes back; a run that
     crashes in our code is retried once, then marked failed;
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
import tempfile

ROOT = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(ROOT, "results")
STATE = os.path.join(RES, "state.json")
CLI = [os.path.expanduser("~/.local/bin/databricks"), "-p", "newproject"]
VOL = "/Volumes/workspace/default/myvolume/gram_nuclear"
STAGES = ["data", "probe", "gram", "baseline", "filter", "retrofit"]
GPU_STAGES = ["gram", "baseline", "filter", "retrofit"]
MAX_GPU_CONCURRENT = 2
MAX_ATTEMPTS = 2       # code crashes
MAX_INFRA = 12         # quota / capacity / platform stops
WAIT_MIN = 60
GPU_TIMEOUT_S = 14 * 3600
CRON_TAG = "gram_nuclear/orchestrate_dbx.py"


def now(dt=None):
    return (dt or datetime.datetime.now()).strftime("%Y-%m-%d %H:%M:%S")


def redact(text):
    """This folder is pushed to a public repo: no workspace URLs or e-mail addresses."""
    text = re.sub(r"https?://\S+", "<url>", str(text))
    text = re.sub(r"[\w.+-]+@[\w-]+\.[\w.]+", "<user>", text)
    return re.sub(r"dbc-[0-9a-f-]+(\.cloud\.databricks\.com)?", "<workspace>", text)


def log(msg):
    line = f"{now()} {redact(msg)}"
    print(line, flush=True)
    with open(os.path.join(RES, "orchestrator.log"), "a") as f:
        f.write(line + "\n")


def cli(*args, timeout=600):
    try:
        p = subprocess.run([*CLI, *args], capture_output=True, text=True, timeout=timeout)
        return p.returncode, p.stdout, p.stderr
    except subprocess.TimeoutExpired:
        return 1, "", "timeout"


_ws = None


def workspace_dir():
    global _ws
    if _ws is None:
        rc, out, err = cli("current-user", "me", "-o", "json")
        if rc:
            raise RuntimeError(f"databricks CLI not authenticated: {err[-300:]}")
        _ws = f"/Workspace/Users/{json.loads(out)['userName']}/gram_nuclear"
    return _ws


def run_spec(stage):
    W = workspace_dir()
    if stage == "data":
        return {"run_name": "gram-nuclear-data",
                "tasks": [{"task_key": "data",
                           "spark_python_task": {"python_file": f"{W}/prepare_tokens.py",
                                                 "parameters": ["/local_disk0/tokens", VOL, f"{VOL}/tokens"]},
                           "environment_key": "Default", "timeout_seconds": 4 * 3600}],
                "environments": [{"environment_key": "Default", "spec": {
                    "environment_version": "5", "dependencies": ["transformers", "huggingface_hub", "numpy"]}}]}
    return {"run_name": f"gram-nuclear-{stage}",
            "tasks": [{"task_key": stage,
                       "notebook_task": {"notebook_path": f"{W}/gpu_run", "source": "WORKSPACE",
                                         "base_parameters": {"method": stage, "code_dir": f"{W}/code", "vol": VOL}},
                       "environment_key": "gpu", "compute": {"hardware_accelerator": "GPU_1xA10"},
                       "timeout_seconds": 2 * 3600 if stage == "probe" else GPU_TIMEOUT_S}],
            "environments": [{"environment_key": "gpu", "spec": {"base_environment": "databricks_ai_v6"}}]}


def submit(stage, st):
    s = st["stages"][stage]
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
        json.dump(run_spec(stage), f)
    rc, out, err = cli("api", "post", "/api/2.2/jobs/runs/submit", "--json", "@" + f.name)
    os.remove(f.name)
    try:
        run_id = json.loads(out)["run_id"]
    except (ValueError, KeyError):
        s.update(status="waiting", next_try=now(datetime.datetime.now() + datetime.timedelta(minutes=WAIT_MIN)),
                 note=redact((out + err)[-300:]))
        s["infra"] = s.get("infra", 0) + 1
        log(f"{stage}: Databricks refused the run, retry in {WAIT_MIN} min: {(out + err)[-200:]}")
        return
    s.update(status="running", run_id=run_id, submitted_at=now(), attempts=s.get("attempts", 0))
    log(f"{stage}: submitted run {run_id}")


def fetch(stage, names):
    d = os.path.join(RES, stage)
    os.makedirs(d, exist_ok=True)
    for name in names:
        cli("fs", "cp", f"dbfs:{VOL}/runs/{stage}/{name}", os.path.join(d, name), "--overwrite", timeout=300)
    return d


def read(path, default=None):
    try:
        with open(path) as f:
            return f.read()
    except OSError:
        return default


def run_state(run_id):
    rc, out, err = cli("jobs", "get-run", str(run_id), "-o", "json", timeout=120)
    if rc:
        return "UNKNOWN", "", err[-200:]
    s = json.loads(out).get("state", {})
    return s.get("life_cycle_state", "UNKNOWN"), s.get("result_state", ""), s.get("state_message", "")


def handle_running(stage, st):
    s = st["stages"][stage]
    life, result, msg = run_state(s["run_id"])
    if life in ("PENDING", "QUEUED", "RUNNING", "TERMINATING", "BLOCKED", "WAITING_FOR_RETRY", "UNKNOWN"):
        if life != s.get("remote"):
            log(f"{stage}: {life} {msg[:150]}")
        s["remote"] = life
        if stage in GPU_STAGES and life == "RUNNING":
            fetch(stage, ["progress.json"])
        return
    s["remote"] = f"{life} {result}"
    s["finished_at"] = now()
    ok = result == "SUCCESS"
    tail = ""
    if stage == "data":
        if ok:
            rc, out, _ = cli("fs", "cat", f"dbfs:{VOL}/tokens/meta.json", timeout=120)
            ok = rc == 0 and '"core_train"' in out
            s["tokens"] = json.loads(out).get("tokens") if ok else None
    else:
        d = fetch(stage, ["results.json", "progress.json", "train.log", "gpu_info.json"])
        tail = (read(os.path.join(d, "train.log"), "") or "")[-6000:]
        res = read(os.path.join(d, "results.json"))
        if stage == "probe":
            ok = ok and res is not None and all(v == 0 for v in json.loads(res)["rc"].values())
            s["speed"] = re.findall(r"throughput after 20 steps: [^\n]+|peak GPU memory [0-9.]+ GB", tail)[-6:]
        else:
            ok = ok and res is not None and "finished" in json.loads(res)
    if ok:
        s["status"] = "complete"
        log(f"{stage}: complete" + (f" {s.get('speed')}" if stage == "probe" else ""))
        return
    s["last_error"] = redact(f"{life} {result} {msg[:300]} | {tail[-1200:]}")
    code_crash = "Traceback" in tail or "CODE_FAILED" in msg
    if code_crash:
        s["attempts"] = s.get("attempts", 0) + 1
        if s["attempts"] < MAX_ATTEMPTS:
            s["status"] = "pending"
            log(f"{stage}: crashed in our code; retrying once. {msg[:200]} | {tail[-400:]!r}")
        else:
            s["status"] = "failed"
            log(f"{stage}: crashed again; giving up. {msg[:200]} | {tail[-400:]!r}")
        return
    s["infra"] = s.get("infra", 0) + 1
    if s["infra"] >= MAX_INFRA:
        s["status"] = "failed"
        log(f"{stage}: stopped by Databricks {s['infra']} times; giving up. {life} {result} {msg[:200]}")
    else:
        s.update(status="waiting", next_try=now(datetime.datetime.now() + datetime.timedelta(minutes=WAIT_MIN)))
        log(f"{stage}: stopped by Databricks ({life} {result}: {msg[:200]}); retry in {WAIT_MIN} min")


def due(s):
    return s["status"] == "pending" or (s["status"] == "waiting" and now() >= s.get("next_try", ""))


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
    st = json.load(open(STATE)) if os.path.exists(STATE) else {}
    if st.get("platform") != "databricks":
        st = {"platform": "databricks", "stages": {s: {"status": "pending"} for s in STAGES}}
    if st.get("finished"):
        remove_cron()
        return
    try:  # network down or login expired: change nothing, try again next tick
        workspace_dir()
    except Exception as e:
        log(f"cannot reach Databricks this tick: {str(e)[-200:]}")
        return

    for stage in STAGES:
        st["stages"].setdefault(stage, {"status": "pending"})
        if st["stages"][stage]["status"] == "running":
            handle_running(stage, st)

    for pre in ("data", "probe"):
        if due(st["stages"][pre]):
            submit(pre, st)
        elif st["stages"][pre]["status"] == "failed":
            for s in GPU_STAGES:
                if st["stages"][s]["status"] != "complete" and st["stages"][s]["status"] != "failed":
                    st["stages"][s]["status"] = "failed"
                    log(f"{s}: not run because {pre} failed")

    if st["stages"]["data"]["status"] == "complete" and st["stages"]["probe"]["status"] == "complete":
        active = sum(st["stages"][s]["status"] == "running" for s in GPU_STAGES)
        for stage in GPU_STAGES:
            if active >= MAX_GPU_CONCURRENT:
                break
            if due(st["stages"][stage]):
                submit(stage, st)
                if st["stages"][stage]["status"] != "running":
                    break  # refused; do not hammer Databricks this tick
                active += 1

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
