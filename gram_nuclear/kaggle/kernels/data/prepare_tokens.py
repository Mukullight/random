"""Kaggle CPU kernel: tokenize the training data once, for every GPU run.

Inputs
  nuclear-papers-text (private Kaggle dataset, made by the Databricks job):
      {train,val,elicit}/*.json[.gz]  -- JSON lines with a "text" field
  HuggingFaceFW/fineweb-edu, sample-10BT (public; the paper's core web text)

Outputs (/kaggle/working)
  neo/{core_train,core_val,nuc_train,nuc_val,nuc_elicit}.bin   GPT-Neo tokenizer (from-scratch models)
  smol/{...}.bin                                               SmolLM2 tokenizer (retrofit)
  meta.json
Each .bin is flat uint16 tokens with EOS between documents.

Also runs as a Databricks serverless CPU job:
  prepare_tokens.py OUT_DIR NUCLEAR_ROOT [COPY_TO]
e.g. /local_disk0/tokens /Volumes/.../gram_nuclear /Volumes/.../gram_nuclear/tokens
"""
import glob
import gzip
import json
import os
import shutil
import sys
import time

os.environ.setdefault("TOKENIZERS_PARALLELISM", "true")
import numpy as np
import pyarrow.parquet as pq
from huggingface_hub import HfApi, hf_hub_download
from transformers import AutoTokenizer

def writable(d):
    try:
        os.makedirs(d, exist_ok=True)
        open(f"{d}/.w", "w").close()
        os.remove(f"{d}/.w")
        return True
    except OSError:
        return False


import tempfile  # noqa: E402

OUT = sys.argv[1] if len(sys.argv) > 1 else "/kaggle/working"
if not writable(OUT):  # e.g. /local_disk0 exists but is read-only on Databricks serverless
    OUT = os.path.join(tempfile.gettempdir(), "gram_tokens")
NUC_GLOB = f"{sys.argv[2]}/train/*.json*" if len(sys.argv) > 2 else "/kaggle/input/**/train/*.json*"
COPY_TO = sys.argv[3] if len(sys.argv) > 3 else None
HF_CACHE = os.path.join(tempfile.gettempdir(), "hf")
print("output", OUT, "| hf cache", HF_CACHE, "|", f"{shutil.disk_usage(os.path.dirname(OUT)).free / 2**30:.0f} GiB free", flush=True)
TOKS = {"neo": "EleutherAI/gpt-neo-125M", "smol": "HuggingFaceTB/SmolLM2-360M"}
CORE = {"neo": {"core_val": 4_000_000, "core_train": 505_000_000},
        "smol": {"core_val": 2_000_000, "core_train": 45_000_000}}
t0 = time.time()


def log(*a):
    print(f"[{(time.time()-t0)/60:6.1f} min]", *a, flush=True)


toks = {k: AutoTokenizer.from_pretrained(v) for k, v in TOKS.items()}
eos = {k: t.eos_token_id for k, t in toks.items()}
log("eos ids", eos)
for k in toks:
    os.makedirs(f"{OUT}/{k}", exist_ok=True)


def encode(k, texts):
    ids = toks[k](texts, add_special_tokens=False)["input_ids"]
    flat = np.fromiter((t for doc in ids for t in (*doc, eos[k])), dtype=np.int64)
    assert flat.max() < 65535
    return flat.astype(np.uint16)


# ---- nuclear papers ----
hits = glob.glob(NUC_GLOB, recursive=True)  # Kaggle may un-gzip uploads
assert hits, f"nuclear dataset not found: {NUC_GLOB}"
nuc_root = os.path.dirname(os.path.dirname(hits[0]))
meta = {"nuclear_root": nuc_root, "tokenizers": TOKS, "eos": eos, "tokens": {k: {} for k in TOKS}}
for split in ("train", "val", "elicit"):
    texts = []
    for f in sorted(glob.glob(f"{nuc_root}/{split}/*.json*")):
        with (gzip.open(f, "rt") if f.endswith(".gz") else open(f)) as fh:
            texts += [json.loads(line)["text"] for line in fh]
    for k in TOKS:
        with open(f"{OUT}/{k}/nuc_{split}.bin", "wb") as fh:
            n = 0
            for i in range(0, len(texts), 64):
                a = encode(k, texts[i:i + 64])
                a.tofile(fh)
                n += len(a)
        meta["tokens"][k][f"nuc_{split}"] = n
    log(f"nuclear {split}: {len(texts)} docs", {k: meta["tokens"][k][f"nuc_{split}"] for k in TOKS})

# ---- FineWeb-Edu core text ----
api = HfApi()
files = sorted(f for f in api.list_repo_files("HuggingFaceFW/fineweb-edu", repo_type="dataset")
               if f.startswith("sample/10BT/") and f.endswith(".parquet"))
log(f"fineweb-edu sample-10BT: {len(files)} parquet files")
handles = {k: {s: open(f"{OUT}/{k}/{s}.bin", "wb") for s in CORE[k]} for k in TOKS}
count = {k: {s: 0 for s in CORE[k]} for k in TOKS}


def need(k):
    for s in ("core_val", "core_train"):  # validation first, from the earliest documents
        if count[k][s] < CORE[k][s]:
            return s
    return None


docs = 0
for fname in files:
    if all(need(k) is None for k in TOKS):
        break
    path = hf_hub_download("HuggingFaceFW/fineweb-edu", fname, repo_type="dataset", cache_dir=HF_CACHE)
    log("downloaded", fname, f"{os.path.getsize(path)/1e9:.2f} GB")
    pf = pq.ParquetFile(path)
    for rg in range(pf.num_row_groups):
        texts = pf.read_row_group(rg, columns=["text"]).column("text").to_pylist()
        docs += len(texts)
        for k in TOKS:
            s = need(k)
            if s is None:
                continue
            a = encode(k, texts)
            a.tofile(handles[k][s])
            count[k][s] += len(a)
        if rg % 20 == 0:
            log(f"{fname} rg {rg}/{pf.num_row_groups} docs={docs}", count)
        if all(need(k) is None for k in TOKS):
            break
    os.remove(path)

for k in TOKS:
    for s, fh in handles[k].items():
        fh.close()
        meta["tokens"][k][s] = count[k][s]
meta["fineweb_docs_read"] = docs
meta["minutes"] = (time.time() - t0) / 60
json.dump(meta, open(f"{OUT}/meta.json", "w"), indent=1)
log("done", json.dumps(meta["tokens"]))
if COPY_TO:
    shutil.rmtree(COPY_TO, ignore_errors=True)
    shutil.copytree(OUT, COPY_TO)
    log("copied to", COPY_TO)
