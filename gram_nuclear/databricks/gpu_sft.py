# Databricks notebook source
# MAGIC %md
# MAGIC # GRAM nuclear: chat fine-tuning (SFT) on serverless GPU (A10)
# MAGIC Runs `sft.py` on the four pretrained checkpoints in `<vol>/runs/` and writes the chat
# MAGIC versions to `<vol>/sft/` (same file format, so the chat worker loads them directly).

# COMMAND ----------

dbutils.widgets.text("code_dir", "")
dbutils.widgets.text("vol", "/Volumes/workspace/default/myvolume/gram_nuclear")
dbutils.widgets.text("only", "baseline,filter,gram,retrofit")
CODE = dbutils.widgets.get("code_dir").strip()
VOL = dbutils.widgets.get("vol").strip()
ONLY = dbutils.widgets.get("only").strip()
assert CODE, "code_dir parameter missing"

# COMMAND ----------

import importlib.util
import subprocess
import sys

need = [p for p in ("torch", "transformers", "pyarrow", "huggingface_hub") if importlib.util.find_spec(p) is None]
if need:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", *need])

# COMMAND ----------

import glob
import json
import os
import shutil
import tempfile
import threading
import time

import torch

OUT_VOL = f"{VOL}/sft"
os.makedirs(OUT_VOL, exist_ok=True)
GPU = torch.cuda.get_device_name(0) if torch.cuda.is_available() else None
if not GPU:
    raise RuntimeError("NO_GPU")


def writable(d):
    try:
        os.makedirs(f"{d}/.w", exist_ok=True)
        os.rmdir(f"{d}/.w")
        return True
    except OSError:
        return False


SCRATCH = next(d for d in ("/local_disk0", tempfile.gettempdir(), "/tmp", os.path.expanduser("~")) if writable(d))
WORK = f"{SCRATCH}/gram_sft"
shutil.rmtree(WORK, ignore_errors=True)
W, OUT = f"{WORK}/weights", f"{WORK}/out"
shutil.copytree(f"{VOL}/chat/assets", W)
for src, dst in [("baseline/model_fp16.pt", "baseline.pt"), ("filter/model_fp16.pt", "filter.pt"),
                 ("gram/model_fp16.pt", "gram.pt"), ("retrofit/retrofit_model_fp16.pt", "retrofit.pt")]:
    shutil.copy(f"{VOL}/runs/{src}", f"{W}/{dst}")
shutil.copytree(CODE, f"{WORK}/code")
os.makedirs(OUT)
LOG = f"{WORK}/sft.log"
print("GPU", GPU, "scratch", SCRATCH, flush=True)


def sync(final=False):
    if os.path.exists(LOG):
        shutil.copy(LOG, f"{OUT_VOL}/sft.log")
    for f in glob.glob(f"{OUT}/*.json") + (glob.glob(f"{OUT}/*.pt") if final else []):
        shutil.copy(f, OUT_VOL)


stop = threading.Event()


def syncer():
    while not stop.wait(120):
        try:
            sync()
        except Exception as e:
            print("sync failed:", e, flush=True)


threading.Thread(target=syncer, daemon=True).start()
cmd = [sys.executable, f"{WORK}/code/sft.py", "--weights", W, "--code", f"{WORK}/code", "--out", OUT,
       "--cache", f"{WORK}/hf", "--only", ONLY]
env = dict(os.environ, TOKENIZERS_PARALLELISM="false")
try:
    with open(LOG, "w") as fh:
        p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, env=env, bufsize=1)
        for line in p.stdout:
            fh.write(line)
            fh.flush()
            print(line, end="", flush=True)
        rc = p.wait()
finally:
    stop.set()
    sync(final=True)
if rc != 0:
    raise RuntimeError(f"CODE_FAILED: sft.py exited with {rc}; see {OUT_VOL}/sft.log")
print("SFT OK", flush=True)
