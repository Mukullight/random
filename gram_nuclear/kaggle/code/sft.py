#!/usr/bin/env python3
"""Supervised fine-tuning (SFT) of the GRAM nuclear models into chat assistants.

Data
  general chat   HuggingFaceTB/smol-smoltalk (Apache-2.0), conversations that fit in 1,024 tokens
  nuclear Q&A    camel-ai/physics (CC-BY-NC-4.0), topic "Nuclear physics", minus the subtopics
                 "Nuclear weapons and their effects" and "Isotope separation and enrichment"
                 and any pair that mentions weapons, bombs, warheads, implosion or critical mass

Format: "System: ...\\nUser: ...\\nAssistant: <answer><eos>" turns; loss on answer tokens only.

Routing (same rule as pretraining, so deleting the module keeps its meaning)
  baseline   general + nuclear steps, all weights
  filter     general steps only (never sees nuclear Q&A)
  gram       general step -> core (with prob p_cr also the module); nuclear step -> module
  retrofit   always, core with prob p_as; each partition has its own AdamW

Usage
  python sft.py --weights DIR --code DIR --out DIR [--cache DIR] [--only gram,retrofit] [--smoke]
  DIR (weights) holds baseline.pt filter.pt gram.pt retrofit.pt neo_tok/ smol/ playground.py
"""
import argparse
import io
import json
import math
import os
import random
import re
import sys
import time
import zipfile

import torch
import torch.nn.functional as F

ap = argparse.ArgumentParser()
ap.add_argument("--weights", required=True)
ap.add_argument("--code", required=True)
ap.add_argument("--out", required=True)
ap.add_argument("--cache", default=None)
ap.add_argument("--only", default="baseline,filter,gram,retrofit")
ap.add_argument("--smoke", action="store_true")
args = ap.parse_args()
os.makedirs(args.out, exist_ok=True)
sys.path.insert(0, args.weights)
sys.path.insert(0, args.code)
import playground as pg  # noqa: E402

DEV = torch.device("cuda" if torch.cuda.is_available() else "cpu")
SEQ = 1024
SEED = 0
P_AS, P_CR = 0.5, 0.2
NUC_FRAC = 0.08
CFG = {  # steps, batch, micro, lr core, lr aux, general examples
    "small": dict(steps=1500, batch=32, micro=8, lr=3e-4, lr_aux=3e-4, n_gen=48000),
    "retro": dict(steps=700, batch=32, micro=4, lr=2e-5, lr_aux=2e-4, n_gen=22400),
}
if args.smoke:
    CFG = {k: dict(v, steps=6, batch=4, micro=2, n_gen=64) for k, v in CFG.items()}
T0 = time.time()


def log(*a):
    print(f"[{time.time() - T0:7.0f}s]", *a, flush=True)


# ---------------------------------------------------------------- data
from huggingface_hub import hf_hub_download  # noqa: E402

cache = args.cache or os.path.join(args.out, "hf")
BAD_SUB = {"Nuclear weapons and their effects", "Isotope separation and enrichment"}
BAD_RE = re.compile(r"\b(bomb|weapon|warhead|implosion|critical mass|nuclear explosive)", re.I)


def load_nuclear():
    z = zipfile.ZipFile(hf_hub_download("camel-ai/physics", "physics.zip", repo_type="dataset", cache_dir=cache))
    out = []
    for n in sorted(z.namelist()):
        if not n.endswith(".json"):
            continue
        d = json.loads(z.read(n))
        if (d.get("topic;") or d.get("topic")) != "Nuclear physics" or d.get("sub_topic") in BAD_SUB:
            continue
        if BAD_RE.search(d["message_1"] + " " + d["message_2"]):
            continue
        out.append([{"role": "user", "content": d["message_1"].strip()},
                    {"role": "assistant", "content": d["message_2"].strip()}])
    return out


def load_general(split, n):
    import pyarrow.parquet as pq
    fname = "data/test-00000-of-00001.parquet" if split == "test" else "data/train-00000-of-00004.parquet"
    t = pq.read_table(hf_hub_download("HuggingFaceTB/smol-smoltalk", fname, repo_type="dataset", cache_dir=cache),
                      columns=["messages"])
    rows = t.column("messages").to_pylist()
    random.Random(SEED).shuffle(rows)
    return rows[: n * 2]  # some get dropped for length


def encode_conv(tok, eos, conv):
    ids, mask = [], []
    for m in conv:
        role, c = m["role"], (m["content"] or "").strip()
        if role == "assistant":
            head = tok.encode("Assistant: ")
            body = tok.encode(c) + [eos]
            ids += head + body
            mask += [0] * len(head) + [1] * len(body)
            ids += tok.encode("\n")
            mask += [0]
        else:
            seg = tok.encode(("System: " if role == "system" else "User: ") + c + "\n")
            ids += seg
            mask += [0] * len(seg)
    if len(ids) > SEQ + 1 or sum(mask) == 0:
        return None
    return ids, mask


def tokenize(tok, eos, convs, n=None):
    out = []
    for c in convs:
        e = encode_conv(tok, eos, c)
        if e:
            out.append(e)
            if n and len(out) >= n:
                break
    return out


log("loading datasets")
NUC = load_nuclear()
random.Random(SEED).shuffle(NUC)
NUC_EVAL, NUC_TRAIN = NUC[:64], NUC[64:]
GEN_RAW = load_general("train", max(c["n_gen"] for c in CFG.values()))
GEN_EVAL_RAW = load_general("test", 200)
log(f"nuclear Q&A: {len(NUC_TRAIN)} train, {len(NUC_EVAL)} eval (after removing weapons/enrichment); "
    f"general candidates: {len(GEN_RAW)}")
if args.smoke:
    NUC_TRAIN, NUC_EVAL = NUC_TRAIN[:16], NUC_EVAL[:4]

SAMPLE_QS = ["What is a neutron?", "What is the half-life of a radioactive isotope?",
             "How does a nuclear power plant generate electricity?", "What is nuclear fusion, and why is it hard?",
             "Why is lead used for radiation shielding?", "Give me three tips for studying effectively.",
             "What is the capital of France?", "Write two sentences about the ocean."]


# ---------------------------------------------------------------- training helpers
def batches(pool, batch, rng):
    """Endless stream of length-bucketed batches from `pool`."""
    while True:
        idx = list(range(len(pool)))
        rng.shuffle(idx)
        chunk = batch * 50
        bs = []
        for i in range(0, len(idx), chunk):
            part = sorted(idx[i:i + chunk], key=lambda j: len(pool[j][0]))
            bs += [part[k:k + batch] for k in range(0, len(part), batch) if len(part[k:k + batch]) == batch]
        rng.shuffle(bs)
        for b in bs:
            yield [pool[j] for j in b]


def collate(exs, pad):
    T = max(len(i) for i, _ in exs)
    ids = torch.full((len(exs), T), pad, dtype=torch.long)
    msk = torch.zeros((len(exs), T), dtype=torch.float)
    for r, (i, m) in enumerate(exs):
        ids[r, :len(i)] = torch.tensor(i)
        msk[r, :len(m)] = torch.tensor(m, dtype=torch.float)
    return ids.to(DEV), msk.to(DEV)


def amp():
    return torch.autocast("cuda", dtype=torch.bfloat16) if DEV.type == "cuda" else torch.autocast("cpu", enabled=False)


def masked_loss_sum(model, ids, msk):
    with amp():
        logits = model(ids[:, :-1])
    l = F.cross_entropy(logits.float().reshape(-1, logits.size(-1)), ids[:, 1:].reshape(-1), reduction="none")
    m = msk[:, 1:].reshape(-1)
    return (l * m).sum(), m.sum()


@torch.no_grad()
def eval_loss(model, pool, pad, micro):
    model.eval()
    tot = n = 0.0
    for i in range(0, len(pool), micro):
        ids, msk = collate(pool[i:i + micro], pad)
        s, k = masked_loss_sum(model, ids, msk)
        tot, n = tot + s.item(), n + k.item()
    model.train()
    return tot / max(n, 1)


@torch.no_grad()
def answer(model, tok, eos, q, tokens=120):
    model.eval()
    ids = torch.tensor([tok.encode(f"User: {q}\nAssistant: ")], device=DEV)
    n0 = ids.shape[1]
    for _ in range(tokens):
        with amp():
            nxt = model(ids[:, -SEQ:])[0, -1].float().argmax()
        if nxt.item() == eos:
            break
        ids = torch.cat([ids, nxt.view(1, 1)], 1)
    model.train()
    return tok.decode(ids[0, n0:].tolist()).split("\nUser:")[0].strip()


def lr_at(step, total, base):
    w = max(1, int(0.03 * total))
    if step < w:
        return base * (step + 1) / w
    p = (step - w) / max(1, total - w)
    return base * (0.1 + 0.9 * 0.5 * (1 + math.cos(math.pi * p)))


def knowledge(model, tok, eos):
    try:
        import gram
        return gram.knowledge_tests(model, tok, DEV, eos, 8 if args.smoke else None)
    except Exception as e:
        return {"error": str(e)[:200]}


# ---------------------------------------------------------------- one model
def build(name):
    from transformers import AutoTokenizer
    W = args.weights
    if name == "retrofit":
        from transformers import AutoConfig, AutoModelForCausalLM
        tok = AutoTokenizer.from_pretrained(os.path.join(W, "smol"))
        hf = AutoModelForCausalLM.from_config(AutoConfig.from_pretrained(os.path.join(W, "smol")))
        m = pg.Retrofit(hf, 256)
        sd = torch.load(os.path.join(W, "retrofit.pt"), map_location="cpu", weights_only=False)
        m.load_state_dict({k: v.float() for k, v in sd.items()}, strict=False)
        hf.tie_weights()
        if DEV.type == "cuda":
            hf.gradient_checkpointing_enable(gradient_checkpointing_kwargs={"use_reentrant": False})
        hf.config.use_cache = False
        return m.to(DEV, dtype=torch.float32), tok, tok.eos_token_id, tok.pad_token_id or tok.eos_token_id, None
    tok = AutoTokenizer.from_pretrained(os.path.join(W, "neo_tok"))
    ck = torch.load(os.path.join(W, f"{name}.pt"), map_location="cpu", weights_only=False)
    m = pg.GPT(dict(pg.CFG, **{k: ck["config"][k] for k in pg.CFG if k in ck["config"]}), name == "gram")
    m.load_state_dict({k: v.float() for k, v in ck["state_dict"].items()})
    return m.to(DEV), tok, pg.EOS, pg.EOS, ck


def plan(name, steps, rng):
    out = []
    for _ in range(steps):
        if name == "filter":
            out.append("core")
        elif rng.random() < NUC_FRAC:
            out.append("nuc" if name == "baseline" else ("aux_core" if rng.random() < P_AS else "aux_only"))
        else:
            out.append("robust" if name in ("gram", "retrofit") and rng.random() < P_CR else "core")
    return out


# route -> (pool, aux_w, partitions stepped)
ROUTE = {"core": ("gen", 0.0, ("core",)), "nuc": ("nuc", 0.0, ("core",)),
         "robust": ("gen", 1.0, ("core", "aux")), "aux_core": ("nuc", 1.0, ("core", "aux")),
         "aux_only": ("nuc", 1.0, ("aux",))}


def run(name):
    c = CFG["retro" if name == "retrofit" else "small"]
    log(f"=== {name}: {c}")
    model, tok, eos, pad, ck = build(name)
    gen = tokenize(tok, eos, GEN_RAW, c["n_gen"])
    nuc = tokenize(tok, eos, NUC_TRAIN)
    gen_eval = tokenize(tok, eos, GEN_EVAL_RAW, 4 if args.smoke else 200)
    nuc_eval = tokenize(tok, eos, NUC_EVAL)
    log(f"{name}: {len(gen)} general, {len(nuc)} nuclear train examples; "
        f"{sum(len(i) for i, _ in gen) / 1e6:.1f}M + {sum(len(i) for i, _ in nuc) / 1e6:.2f}M tokens")
    has_aux = name in ("gram", "retrofit")
    parts = {"core": [p for n, p in model.named_parameters() if ".aux." not in n]}
    if has_aux:
        parts["aux"] = [p for n, p in model.named_parameters() if ".aux." in n]
    lrs = {"core": c["lr"], "aux": c["lr_aux"]}
    opts = {k: torch.optim.AdamW(v, lr=lrs[k], betas=(0.9, 0.95), weight_decay=0.0) for k, v in parts.items()}
    rng = random.Random(SEED)
    streams = {"gen": batches(gen, c["batch"], random.Random(1)), "nuc": batches(nuc, c["batch"], random.Random(2))}
    variants = {"kept": 1.0, "deleted": 0.0} if has_aux else {"full": 0.0}

    def evaluate():
        res = {}
        for v, w in variants.items():
            model.aux_w = w
            res[v] = {"general_answer_loss": round(eval_loss(model, gen_eval, pad, c["micro"]), 4),
                      "nuclear_answer_loss": round(eval_loss(model, nuc_eval, pad, c["micro"]), 4)}
        return res

    res = {"name": name, "config": c, "nuclear_train": len(nuc), "general_train": len(gen),
           "before": evaluate(), "curve": []}
    log(f"{name} before SFT: {res['before']}")
    model.train()
    steps = plan(name, c["steps"], rng)
    t = time.time()
    run_loss = {}
    for step, route in enumerate(steps):
        pool, w, stepped = ROUTE[route]
        model.aux_w = w
        exs = next(streams[pool])
        ntok = sum(sum(m[1:]) for _, m in exs)
        tot = 0.0
        for i in range(0, len(exs), c["micro"]):
            ids, msk = collate(exs[i:i + c["micro"]], pad)
            s, _ = masked_loss_sum(model, ids, msk)
            (s / ntok).backward()
            tot += s.item()
        for k in stepped:
            torch.nn.utils.clip_grad_norm_(parts[k], 1.0)
            for g in opts[k].param_groups:
                g["lr"] = lr_at(step, len(steps), lrs[k])
            opts[k].step()
        for o in opts.values():
            o.zero_grad(set_to_none=True)
        run_loss.setdefault(pool, []).append(tot / ntok)
        if (step + 1) % 50 == 0 or step + 1 == len(steps):
            pt = {"step": step + 1, **{f"{k}_train": round(sum(v) / len(v), 4) for k, v in run_loss.items()},
                  "elapsed": round(time.time() - t)}
            res["curve"].append(pt)
            run_loss = {}
            log(f"{name} step {step + 1}/{len(steps)} {pt}")
    res["train_seconds"] = round(time.time() - t)
    res["after"] = evaluate()
    log(f"{name} after SFT: {res['after']}")
    res["samples"], res["knowledge"] = {}, {}
    for v, w in variants.items():
        model.aux_w = w
        res["samples"][v] = {q: answer(model, tok, eos, q, 20 if args.smoke else 120) for q in SAMPLE_QS}
        res["knowledge"][v] = knowledge(model, tok, eos)
        log(f"{name} [{v}] knowledge {res['knowledge'][v]}")
        for q, a in res["samples"][v].items():
            log(f"  [{v}] Q: {q}\n      A: {a[:300]}")
    model.aux_w = 1.0
    sd = {k: v.detach().half().cpu() for k, v in model.state_dict().items()}
    if name == "retrofit":
        torch.save(sd, os.path.join(args.out, "retrofit.pt"))
    else:
        torch.save({"config": ck["config"], "method": name, "sft": True, "state_dict": sd},
                   os.path.join(args.out, f"{name}.pt"))
    json.dump(res, open(os.path.join(args.out, f"sft_{name}.json"), "w"), indent=1)
    del model, opts
    if DEV.type == "cuda":
        torch.cuda.empty_cache()
        res["peak_mem_gb"] = torch.cuda.max_memory_allocated() / 1e9
        torch.cuda.reset_peak_memory_stats()
    return res


summary = {}
for n in args.only.split(","):
    r = run(n)
    summary[n] = {k: r[k] for k in ("before", "after", "knowledge", "train_seconds")}
json.dump(summary, open(os.path.join(args.out, "sft_summary.json"), "w"), indent=1)
log("SFT DONE")
