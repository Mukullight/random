# Databricks notebook source
# MAGIC %md
# MAGIC # GRAM nuclear: one GPU run on Databricks serverless GPU (A10)
# MAGIC Started by `orchestrate_dbx.py` as a one-time job with `hardware_accelerator: GPU_1xA10`.
# MAGIC
# MAGIC * `method = probe`: GPU check, then the real model sizes for ~30 steps on random tokens.
# MAGIC * `method = gram | baseline | filter | retrofit`: one full experiment.
# MAGIC
# MAGIC Tokens come from `<vol>/tokens/` (written by the CPU data job), code from `code_dir`
# MAGIC (gram.py and the two nuclear_curated files). Everything a run produces is copied to
# MAGIC `<vol>/runs/<method>/`, the log and progress file every few minutes while it runs.

# COMMAND ----------

dbutils.widgets.text("method", "probe")
dbutils.widgets.text("code_dir", "")
dbutils.widgets.text("vol", "/Volumes/workspace/default/myvolume/gram_nuclear")
METHOD = dbutils.widgets.get("method").strip()
CODE = dbutils.widgets.get("code_dir").strip()
VOL = dbutils.widgets.get("vol").strip()
assert METHOD in ("probe", "gram", "baseline", "filter", "retrofit"), METHOD
assert CODE, "code_dir parameter missing"

# COMMAND ----------

import importlib.util
import subprocess
import sys

need = [p for p in ("torch", "transformers") if importlib.util.find_spec(p) is None]
if need:
    print("installing", need, flush=True)
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", *need])

# COMMAND ----------

import glob
import json
import os
import shutil
import threading
import time

import numpy as np
import torch

OUT_VOL = f"{VOL}/runs/{METHOD}"
os.makedirs(OUT_VOL, exist_ok=True)
for f in glob.glob(f"{OUT_VOL}/*"):  # a retry starts clean
    if os.path.isfile(f):
        os.remove(f)
n = torch.cuda.device_count()
info = {"method": METHOD, "gpus": n, "names": [torch.cuda.get_device_name(i) for i in range(n)],
        "torch": torch.__version__, "started": time.strftime("%Y-%m-%d %H:%M:%S")}
print("GPUs:", n, info["names"], "torch", torch.__version__, flush=True)
json.dump(info, open(f"{OUT_VOL}/gpu_info.json", "w"), indent=1)
if n == 0:
    raise RuntimeError("NO_GPU: this run has no CUDA device")

import tempfile


def writable(d):
    try:
        os.makedirs(f"{d}/.gram_w", exist_ok=True)
        os.rmdir(f"{d}/.gram_w")
        return True
    except OSError:
        return False


SCRATCH = next(d for d in ("/local_disk0", tempfile.gettempdir(), "/tmp", os.path.expanduser("~")) if writable(d))
print("scratch", SCRATCH, f"{shutil.disk_usage(SCRATCH).free / 2**30:.0f} GiB free", flush=True)
WORK = f"{SCRATCH}/gram_{METHOD}"
shutil.rmtree(WORK, ignore_errors=True)
code = f"{WORK}/code"
shutil.copytree(CODE, code)
out = f"{WORK}/out"
os.makedirs(out)
LOG = f"{WORK}/train.log"


def sync(final=False):
    for name in ("progress.json", "results.json"):
        if os.path.exists(f"{out}/{name}"):
            shutil.copy(f"{out}/{name}", f"{OUT_VOL}/{name}")
    if os.path.exists(LOG):
        shutil.copy(LOG, f"{OUT_VOL}/train.log")
    if final:
        for f in glob.glob(f"{out}/*.pt"):
            shutil.copy(f, OUT_VOL)


stop = threading.Event()


def syncer():
    while not stop.wait(300):
        try:
            sync()
        except Exception as e:  # a failed copy must not kill the run
            print("sync failed:", e, flush=True)


def run(args, data):
    # One GPU: plain process (torchrun's local rendezvous socket is blocked on serverless GPU).
    launch = [sys.executable] if n == 1 else [sys.executable, "-m", "torch.distributed.run", "--standalone",
                                              f"--nproc_per_node={n}"]
    cmd = [*launch, f"{code}/gram.py", *args, "--data", data]
    env = dict(os.environ, OMP_NUM_THREADS="4", TOKENIZERS_PARALLELISM="false")
    with open(LOG, "a") as fh:
        p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, env=env, bufsize=1)
        for line in p.stdout:
            fh.write(line)
            fh.flush()
            print(line, end="", flush=True)
        return p.wait()


threading.Thread(target=syncer, daemon=True).start()
try:
    if METHOD == "probe":
        data = f"{WORK}/synthetic"
        r = np.random.default_rng(0)
        for tok in ("neo", "smol"):
            os.makedirs(f"{data}/{tok}")
            for name, k in [("core_train", 3_000_000), ("core_val", 300_000), ("nuc_train", 1_000_000),
                            ("nuc_val", 300_000), ("nuc_elicit", 300_000)]:
                r.integers(1, 49000, size=k).astype(np.uint16).tofile(f"{data}/{tok}/{name}.bin")
        rc = {}
        for m in ("gram", "retrofit"):
            rc[m] = run(["--method", m, "--out", f"{out}/probe_{m}", "--probe"], data)
            for f in glob.glob(f"{out}/probe_{m}/*.pt"):
                os.remove(f)
        summary = {"rc": rc, "gpus": info["names"]}
        with open(LOG, "a") as fh:
            fh.write("PROBE SUMMARY " + json.dumps(rc) + "\n")
        json.dump(summary, open(f"{out}/results.json", "w"), indent=1)
        code_rc = max(rc.values())
    else:
        data = f"{WORK}/data"
        shutil.copytree(f"{VOL}/tokens", data)
        code_rc = run(["--method", METHOD, "--out", out], data)
finally:
    stop.set()
    sync(final=True)

if code_rc != 0:
    raise RuntimeError(f"CODE_FAILED: gram.py exited with {code_rc}; see {OUT_VOL}/train.log")
print("RUN OK", METHOD, flush=True)
