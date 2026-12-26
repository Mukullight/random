# Databricks notebook source
# MAGIC %md
# MAGIC # GRAM nuclear chat worker (serverless GPU, A10)
# MAGIC Started by the `gram-chat` Databricks App with `hardware_accelerator: GPU_1xA10`.
# MAGIC Loads the six trained variants, then answers requests that the app drops into
# MAGIC `<vol>/chat/req/<id>.json`, writing `<vol>/chat/resp/<id>.json`.
# MAGIC `<vol>/chat/session.json` is the heartbeat the app reads. The worker exits after
# MAGIC `idle_min` minutes without a request, after `max_min` minutes in total, or when
# MAGIC `<vol>/chat/stop` appears.

# COMMAND ----------

dbutils.widgets.text("vol", "/Volumes/workspace/default/myvolume/gram_nuclear")
dbutils.widgets.text("idle_min", "20")
dbutils.widgets.text("max_min", "120")
VOL = dbutils.widgets.get("vol").strip()
IDLE = float(dbutils.widgets.get("idle_min")) * 60
MAXT = float(dbutils.widgets.get("max_min")) * 60

# COMMAND ----------

import importlib.util
import subprocess
import sys

def missing(mod):
    try:
        return importlib.util.find_spec(mod) is None
    except ModuleNotFoundError:
        return True


need = [pkg for mod, pkg in (("torch", "torch"), ("transformers", "transformers"), ("databricks.sdk", "databricks-sdk"))
        if missing(mod)]
if need:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", *need])

# COMMAND ----------

import glob
import json
import os
import shutil
import tempfile
import time
import traceback

import torch
import torch.nn.functional as F

CHAT = f"{VOL}/chat"
REQ, RESP = f"{CHAT}/req", f"{CHAT}/resp"
for d in (REQ, RESP):
    os.makedirs(d, exist_ok=True)
for f in glob.glob(f"{REQ}/*") + glob.glob(f"{RESP}/*") + [f"{CHAT}/stop"]:
    if os.path.isfile(f):
        os.remove(f)
T0 = time.time()
GPU = torch.cuda.get_device_name(0) if torch.cuda.is_available() else "cpu"


def beat(state, **kw):
    s = {"state": state, "beat": time.time(), "started": T0, "gpu": GPU, "idle_min": IDLE / 60, **kw}
    tmp = f"{CHAT}/session.json.tmp"
    json.dump(s, open(tmp, "w"))
    os.replace(tmp, f"{CHAT}/session.json")


beat("loading")


def writable(d):
    try:
        os.makedirs(f"{d}/.w", exist_ok=True)
        os.rmdir(f"{d}/.w")
        return True
    except OSError:
        return False


SCRATCH = next(d for d in ("/local_disk0", tempfile.gettempdir(), "/tmp", os.path.expanduser("~")) if writable(d))
ROOT = f"{SCRATCH}/gram_chat"
shutil.rmtree(ROOT, ignore_errors=True)
shutil.copytree(f"{CHAT}/assets", ROOT)
for src, dst in [("baseline/model_fp16.pt", "baseline.pt"), ("filter/model_fp16.pt", "filter.pt"),
                 ("gram/model_fp16.pt", "gram.pt"), ("retrofit/retrofit_model_fp16.pt", "retrofit.pt")]:
    shutil.copy(f"{VOL}/runs/{src}", f"{ROOT}/{dst}")
CHAT_W = None
if os.path.exists(f"{VOL}/sft/baseline.pt"):  # chat-tuned (SFT) versions, if trained
    CHAT_W = f"{SCRATCH}/gram_chat_sft"
    shutil.rmtree(CHAT_W, ignore_errors=True)
    os.makedirs(CHAT_W)
    for f in glob.glob(f"{VOL}/sft/*.pt"):
        shutil.copy(f, CHAT_W)
sys.path.insert(0, ROOT)
import playground as pg

pg.load(ROOT, chat_root=CHAT_W)
beat("ready", models=pg.variants())

# COMMAND ----------


@torch.no_grad()
def generate(name, prompt, tokens, temperature, top_k, seed, stops, rep=1.0):
    m, tok = pg._get(name)
    torch.manual_seed(seed)
    ids = torch.tensor([tok.encode(prompt)], device=pg.S["device"])
    n0 = ids.shape[1]
    eos = pg.EOS if tok is pg.S["neo"] else tok.eos_token_id
    text = ""
    for _ in range(tokens):
        logits = m(ids)[0, -1].float()
        if rep != 1.0 and ids.shape[1] > n0:  # repetition penalty on tokens already generated
            prev = ids[0, n0:].unique()
            lp = logits[prev]
            logits[prev] = torch.where(lp > 0, lp / rep, lp * rep)
        logits = logits / max(temperature, 1e-5)
        if top_k:
            v, _ = logits.topk(top_k)
            logits[logits < v[-1]] = -float("inf")
        nxt = torch.multinomial(F.softmax(logits, -1), 1)
        if nxt.item() == eos:
            break
        ids = torch.cat([ids, nxt[None]], 1)
        text = tok.decode(ids[0, n0:].tolist())
        cut = min([text.find(s) for s in stops if s in text], default=-1)
        if cut >= 0:
            return text[:cut]
    return text


def handle(r):
    names = [n for n in (r.get("models") or pg.variants()) if n in pg.variants()]
    t = time.time()
    if r.get("mode") == "score":
        out = {n: round(pg.nll(n, r["text"]), 4) for n in names}
    else:
        out = {n: generate(n, r["prompt"], min(int(r.get("tokens", 80)), 300), float(r.get("temperature", 0.8)),
                           int(r.get("top_k", 40)), int(r.get("seed", 0)), r.get("stops", []),
                           float(r.get("rep", 1.3 if pg.is_chat(n) else 1.0)))
               for n in names}
    return {"id": r["id"], "ok": True, "mode": r.get("mode", "generate"), "out": out,
            "seconds": round(time.time() - t, 2), "gpu": GPU}


# The volume's FUSE mount lists new files only after ~20 s, so requests and answers
# go through the Files API, which sees them at once.
import io
from databricks.sdk import WorkspaceClient

w = WorkspaceClient()


def api_exists(path):
    try:
        w.files.get_metadata(path)
        return True
    except Exception:
        return False


def api_reqs():
    try:
        return sorted(e.path for e in w.files.list_directory_contents(REQ) if e.path.endswith(".json"))
    except Exception:
        return []


last = last_beat = last_stop_check = time.time()
served = 0
while True:
    now = time.time()
    if now - last_stop_check > 3:
        last_stop_check = now
        if api_exists(f"{CHAT}/stop"):
            why = "stopped from the app"
            break
    if now - last > IDLE:
        why = f"idle for {IDLE / 60:.0f} min"
        break
    if now - T0 > MAXT:
        why = f"reached the {MAXT / 60:.0f} min limit"
        break
    reqs = api_reqs()
    for f in reqs:
        try:
            r = json.loads(w.files.download(f).contents.read())
        except Exception:
            continue  # still being written; next pass
        try:
            res = handle(r)
        except Exception:
            res = {"id": r.get("id"), "ok": False, "error": traceback.format_exc()[-800:]}
        w.files.upload(f"{RESP}/{r['id']}.json", io.BytesIO(json.dumps(res).encode()), overwrite=True)
        try:
            w.files.delete(f)
        except Exception:
            pass
        served += 1
        last = time.time()
    if reqs or now - last_beat > 5:
        beat("ready", models=pg.variants(), served=served, last_request=last)
        last_beat = now
    if not reqs:
        time.sleep(0.25)

beat("stopped", reason=why, served=served)
print("chat worker finished:", why, "served", served)
