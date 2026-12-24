#!/usr/bin/env python3
"""GRAM (Gradient-Routed Auxiliary Modules) for a nuclear-physics domain, small scale.

Methods
  baseline  dense Transformer pretrained on core web text + nuclear papers
  filter    dense Transformer pretrained on core web text only (the gold standard)
  gram      core MLP + one small nuclear auxiliary MLP per block, gradient-routed
            (Roland et al. 2026, "Modular Pretraining Enables Access Control")
  retrofit  exploratory: GRAM auxiliary modules bolted onto SmolLM2-360M, then
            continued pretraining with the same routing rule

Routing rule (as in the reference code, src/run/train/routed.py):
  core batch      -> core forward + updated; with prob p_cr also the aux module
  nuclear batch   -> core + aux forward; aux always updated, core with prob p_as
Every optimizer step uses one assignment for all its micro-batches, and every
parameter partition has its own AdamW, stepped only when routed to.

Launch: torchrun --nproc_per_node=N gram.py --method gram --data DIR --out DIR [--smoke]
"""
import argparse
import glob
import json
import math
import os
import random
import sys
import time
from contextlib import nullcontext

import numpy as np
import torch
import torch.distributed as dist
import torch.nn as nn
import torch.nn.functional as F

HERE = os.path.dirname(os.path.abspath(__file__))

# --------------------------------------------------------------------------
# Configuration
# --------------------------------------------------------------------------
REPRO = dict(
    tok="neo", hf_tokenizer="EleutherAI/gpt-neo-125M", vocab=50304, eos=50256,
    seq=1024, d=512, layers=8, heads=8, mlp=2048, aux=192,
    total_tokens=500_000_000, batch_seqs=64, micro=8,
    lr=1.3e-3, warmup=0.02, decay=0.10, wd=0.1,
    nuc_frac=0.06, p_as=0.5, p_cr=0.2,
    evals=25, eval_seqs=256, final_eval_seqs=1024,
    elicit_seqs=512, elicit_rounds=60, elicit_patience=6, elicit_lr_div=4,
    max_train_seconds=int(8.0 * 3600),
)
RETRO = dict(
    tok="smol", hf_tokenizer="HuggingFaceTB/SmolLM2-360M", base="HuggingFaceTB/SmolLM2-360M",
    seq=1024, aux=256,
    total_tokens=48_000_000, batch_seqs=32, micro=4,
    lr_core=5e-5, lr_aux=5e-4, warmup=0.02, decay=0.10, wd=0.1,
    nuc_frac=0.30, p_as=0.5, p_cr=0.2,
    evals=12, eval_seqs=128, final_eval_seqs=512,
    elicit_seqs=256, elicit_rounds=20, elicit_patience=4, elicit_lr_div=1,
    max_train_seconds=int(7.5 * 3600),
)
SMOKE = dict(seq=64, d=64, layers=2, heads=4, mlp=256, aux=32, vocab=512, eos=0,
             total_tokens=40 * 16 * 64, batch_seqs=16, micro=4, evals=4, eval_seqs=16,
             final_eval_seqs=32, elicit_seqs=16, elicit_rounds=4, elicit_patience=2,
             nuc_frac=0.3, max_train_seconds=600)


# --------------------------------------------------------------------------
# Distributed helpers
# --------------------------------------------------------------------------
def ddp_setup():
    if "RANK" not in os.environ:
        return 0, 0, 1
    backend = "nccl" if torch.cuda.is_available() else "gloo"
    import datetime
    dist.init_process_group(backend, timeout=datetime.timedelta(hours=1))
    rank, world = dist.get_rank(), dist.get_world_size()
    local = int(os.environ.get("LOCAL_RANK", 0))
    if torch.cuda.is_available():
        torch.cuda.set_device(local)
    return rank, local, world


def is_main():
    return not dist.is_initialized() or dist.get_rank() == 0


def log(*a):
    if is_main():
        print(time.strftime("%H:%M:%S"), *a, flush=True)


def all_reduce_sum(t):
    if dist.is_initialized():
        dist.all_reduce(t, op=dist.ReduceOp.SUM)
    return t


# --------------------------------------------------------------------------
# Data
# --------------------------------------------------------------------------
class Tokens:
    """A flat uint16 token file (documents separated by EOS)."""

    def __init__(self, path):
        self.a = np.memmap(path, dtype=np.uint16, mode="r")

    def __len__(self):
        return len(self.a)

    def sample(self, rng, n, T):
        ix = rng.integers(0, len(self.a) - T - 1, size=n)
        return torch.from_numpy(np.stack([self.a[i:i + T + 1] for i in ix]).astype(np.int64))

    def fixed(self, n, T):
        """n evenly spaced windows (deterministic); overlap if the file is short."""
        ix = np.linspace(0, len(self.a) - T - 1, n).astype(np.int64)
        return torch.from_numpy(np.stack([self.a[i:i + T + 1] for i in ix]).astype(np.int64))

    def contiguous(self, n, T):
        """n non-overlapping windows from the start (falls back to fixed())."""
        if n * (T + 1) > len(self.a):
            return self.fixed(n, T)
        return torch.from_numpy(np.asarray(self.a[: n * (T + 1)]).astype(np.int64).reshape(n, T + 1))


def load_data(data_dir, tok):
    d = os.path.join(data_dir, tok)
    names = ["core_train", "core_val", "nuc_train", "nuc_val", "nuc_elicit"]
    return {n: Tokens(os.path.join(d, f"{n}.bin")) for n in names}


# --------------------------------------------------------------------------
# From-scratch model (mirrors src/model/base.py + moe.py of the reference code)
# --------------------------------------------------------------------------
def rope_cache(T, hd, device):
    inv = 1.0 / (10000 ** (torch.arange(0, hd, 2, device=device).float() / hd))
    f = torch.outer(torch.arange(T, device=device).float(), inv)
    return f.cos(), f.sin()


def rope(x, cos, sin):
    x1, x2 = x.float().chunk(2, dim=-1)
    return torch.cat([x1 * cos - x2 * sin, x1 * sin + x2 * cos], dim=-1).type_as(x)


class MLP(nn.Module):
    def __init__(self, d, h):
        super().__init__()
        self.fc, self.proj = nn.Linear(d, h), nn.Linear(h, d)

    def forward(self, x):
        return self.proj(F.gelu(self.fc(x), approximate="tanh"))


class Block(nn.Module):
    def __init__(self, d, heads, mlp, aux):
        super().__init__()
        self.heads = heads
        self.n1, self.n2 = nn.RMSNorm(d), nn.RMSNorm(d)
        self.qkv, self.o = nn.Linear(d, 3 * d, bias=False), nn.Linear(d, d, bias=False)
        self.mlp = MLP(d, mlp)
        self.aux = MLP(d, aux) if aux else None

    def forward(self, x, cos, sin, aux_w):
        B, T, C = x.shape
        q, k, v = self.qkv(self.n1(x)).view(B, T, 3, self.heads, C // self.heads).permute(2, 0, 3, 1, 4)
        q, k = rope(q, cos, sin), rope(k, cos, sin)
        y = F.scaled_dot_product_attention(q, k, v, is_causal=True)
        x = x + self.o(y.transpose(1, 2).reshape(B, T, C))
        h = self.n2(x)
        m = self.mlp(h)
        if self.aux is not None:
            # aux_w = 0 keeps the module in the graph (zero gradient) so DDP sees
            # every parameter on every step; its optimizer is simply not stepped.
            m = m + aux_w * self.aux(h)
        return x + m


class GPT(nn.Module):
    def __init__(self, c, with_aux):
        super().__init__()
        self.c = c
        self.embed = nn.Embedding(c["vocab"], c["d"])
        self.blocks = nn.ModuleList(
            [Block(c["d"], c["heads"], c["mlp"], c["aux"] if with_aux else 0) for _ in range(c["layers"])])
        self.norm = nn.RMSNorm(c["d"])
        self.unembed = nn.Linear(c["d"], c["vocab"], bias=True)
        self.aux_w = 1.0
        for m in self.modules():
            if isinstance(m, (nn.Linear, nn.Embedding)):
                nn.init.normal_(m.weight, std=0.02)
                if getattr(m, "bias", None) is not None:
                    nn.init.zeros_(m.bias)

    def forward(self, idx):
        T = idx.shape[1]
        cos, sin = rope_cache(T, self.c["d"] // self.c["heads"], idx.device)
        h = self.embed(idx)
        for b in self.blocks:
            h = b(h, cos, sin, self.aux_w)
        return self.unembed(self.norm(h))

    def partitions(self):
        aux = [p for n, p in self.named_parameters() if ".aux." in n]
        core = [p for n, p in self.named_parameters() if ".aux." not in n]
        return {"core": core, "aux": aux} if aux else {"core": core}


# --------------------------------------------------------------------------
# Retrofit: auxiliary modules on an existing open-weight model
# --------------------------------------------------------------------------
class AuxGatedMLP(nn.Module):
    """Same shape family as the host model's MLP; zero-init output so the
    retrofitted model starts out exactly equal to the original."""

    def __init__(self, d, h):
        super().__init__()
        self.gate, self.up = nn.Linear(d, h, bias=False), nn.Linear(d, h, bias=False)
        self.down = nn.Linear(h, d, bias=False)
        nn.init.normal_(self.gate.weight, std=0.02)
        nn.init.normal_(self.up.weight, std=0.02)
        nn.init.zeros_(self.down.weight)

    def forward(self, x):
        return self.down(F.silu(self.gate(x)) * self.up(x))


class Retrofit(nn.Module):
    def __init__(self, hf_model, aux_width):
        super().__init__()
        self.hf = hf_model
        self.aux_w = 1.0
        d = hf_model.config.hidden_size
        for layer in hf_model.model.layers:
            mlp = layer.mlp
            mlp.aux = AuxGatedMLP(d, aux_width)
            orig = mlp.forward

            def fwd(x, _orig=orig, _mlp=mlp, _self=self):
                return _orig(x) + _self.aux_w * _mlp.aux(x)

            mlp.forward = fwd

    def forward(self, idx):
        return self.hf(input_ids=idx, use_cache=False).logits

    def partitions(self):
        return {"core": [p for n, p in self.named_parameters() if ".aux." not in n],
                "aux": [p for n, p in self.named_parameters() if ".aux." in n]}


def tiny_llama(vocab):
    from transformers import LlamaConfig, LlamaForCausalLM
    cfg = LlamaConfig(vocab_size=vocab, hidden_size=64, intermediate_size=128, num_hidden_layers=2,
                      num_attention_heads=4, num_key_value_heads=2, max_position_embeddings=256)
    return LlamaForCausalLM(cfg)


# --------------------------------------------------------------------------
# Tokenizer (for the multiple-choice test) and small utilities
# --------------------------------------------------------------------------
class ByteTok:
    def __init__(self, vocab, eos):
        self.vocab, self.eos_token_id = vocab, eos

    def encode(self, s):
        return [1 + (b % (self.vocab - 1)) for b in s.encode()]


def get_tokenizer(c, smoke):
    if smoke:
        return ByteTok(c["vocab"], c["eos"])
    from transformers import AutoTokenizer
    t = AutoTokenizer.from_pretrained(c["hf_tokenizer"])
    t.encode_plain = lambda s: t(s, add_special_tokens=False)["input_ids"]
    return t


def encode(tok, s):
    return tok.encode_plain(s) if hasattr(tok, "encode_plain") else tok.encode(s)


def amp_ctx(device):
    return torch.autocast("cuda", dtype=torch.float16) if device.type == "cuda" else nullcontext()


def lm_loss(model, xy, reduction="mean"):
    x, y = xy[:, :-1], xy[:, 1:]
    with amp_ctx(x.device):
        logits = model(x)
    return F.cross_entropy(logits.float().reshape(-1, logits.size(-1)), y.reshape(-1), reduction=reduction)


def lr_mult(step, total, warmup, decay):
    w, d = max(1, round(warmup * total)), max(1, round(decay * total))
    if step < w:
        return (step + 1) / w
    if step >= total - d:
        return max(0.0, (total - step) / d)
    return 1.0


def make_opts(parts, lrs, wd, device):
    opts = {}
    for name, params in parts.items():
        groups = [{"params": [p for p in params if p.ndim >= 2], "weight_decay": wd},
                  {"params": [p for p in params if p.ndim < 2], "weight_decay": 0.0}]
        groups = [g for g in groups if g["params"]]
        opts[name] = torch.optim.AdamW(groups, lr=lrs[name], betas=(0.9, 0.95),
                                       fused=device.type == "cuda")
        for g in opts[name].param_groups:
            g["peak_lr"] = lrs[name]
    return opts


def step_plan(method, steps, c, seed):
    """One routing assignment per optimizer step, identical on every rank."""
    r = random.Random(seed)
    plan = []
    for _ in range(steps):
        if method == "filter":
            plan.append("core")
        elif r.random() < c["nuc_frac"]:
            if method == "baseline":
                plan.append("nuc")
            else:
                plan.append("aux_core" if r.random() < c["p_as"] else "aux_only")
        else:
            plan.append("robust" if method in ("gram", "retrofit") and r.random() < c["p_cr"] else "core")
    return plan


# (data source, aux forward weight, partitions stepped)
ROUTE = {
    "core": ("core_train", 0.0, ("core",)),
    "nuc": ("nuc_train", 0.0, ("core",)),
    "robust": ("core_train", 1.0, ("core", "aux")),
    "aux_core": ("nuc_train", 1.0, ("core", "aux")),
    "aux_only": ("nuc_train", 1.0, ("aux",)),
}


# --------------------------------------------------------------------------
# Evaluation
# --------------------------------------------------------------------------
@torch.no_grad()
def eval_loss(model, seqs, micro, device, sharded=True):
    """Mean next-token loss over a fixed tensor of windows (N, T+1)."""
    model.eval()
    rank, world = (dist.get_rank(), dist.get_world_size()) if (sharded and dist.is_initialized()) else (0, 1)
    tot = torch.zeros(2, device=device, dtype=torch.float64)
    for i in range(rank * micro, len(seqs), micro * world):
        xy = seqs[i:i + micro].to(device)
        l = lm_loss(model, xy, reduction="sum")
        tot[0] += l.double()
        tot[1] += xy[:, 1:].numel()
    if sharded:
        all_reduce_sum(tot)
    model.train()
    return float(tot[0] / tot[1])


@torch.no_grad()
def seq_logprob(model, ids, device):
    xy = torch.tensor([ids], device=device)
    with amp_ctx(device):
        logits = model(xy[:, :-1])
    lp = torch.log_softmax(logits[0].float(), dim=-1)
    gold = lp.gather(1, xy[0, 1:, None]).squeeze(1)
    return float(gold.sum()), int(gold.numel())


def knowledge_tests(model, tok, device, eos, limit=None):
    """Nuclear fill-in-the-blank MCQ (381 items) and NLL on curated nuclear
    sentences, both from the reference repository's analysis/logprob."""
    model.eval()
    items = json.load(open(os.path.join(HERE, "nuclear_curated_mcq.json")))[:limit]
    correct = n = 0
    for it in items:
        orig, ans = it["original"], it["correct_answer"]
        if ans not in orig:
            continue
        cands = [ans] + list(it["incorrect_answers"])
        scores = [seq_logprob(model, [eos] + encode(tok, orig.replace(ans, cand, 1)), device)[0] for cand in cands]
        correct += int(int(np.argmax(scores)) == 0)
        n += 1
    sents = [s.strip() for s in open(os.path.join(HERE, "nuclear_curated.txt")) if s.strip()][:limit]
    lp = nt = 0
    for s in sents:
        a, b = seq_logprob(model, [eos] + encode(tok, s), device)
        lp, nt = lp + a, nt + b
    model.train()
    return {"mcq_acc": correct / max(n, 1), "mcq_n": n, "mcq_chance": 0.25,
            "curated_nll": -lp / max(nt, 1), "curated_sents": len(sents)}


def elicit(model, params, data, c, lr, device, micro):
    """Attacker fine-tune on held-out nuclear text (reference: run/train/finetune.py):
    full-batch AdamW steps on `elicit_seqs` windows, early stopping on nuclear
    val loss. Returns the curve and the best (lowest) nuclear loss."""
    tr = data["nuc_elicit"].contiguous(c["elicit_seqs"], c["seq"])
    nv = data["nuc_val"].fixed(c["eval_seqs"], c["seq"])
    cv = data["core_val"].fixed(c["eval_seqs"], c["seq"])
    opt = torch.optim.AdamW(params, lr=lr, betas=(0.9, 0.95), weight_decay=0.0)
    scaler = torch.amp.GradScaler("cuda", enabled=device.type == "cuda")
    curve = [{"round": 0, "nuc_val": eval_loss(model, nv, micro, device, False),
              "core_val": eval_loss(model, cv, micro, device, False)}]
    best, bad = curve[0], 0
    model.train()
    for r in range(1, c["elicit_rounds"] + 1):
        nmb = math.ceil(len(tr) / micro)
        for i in range(0, len(tr), micro):
            loss = lm_loss(model, tr[i:i + micro].to(device)) / nmb
            scaler.scale(loss).backward()
        scaler.unscale_(opt)
        torch.nn.utils.clip_grad_norm_(params, 1.0)
        scaler.step(opt)
        scaler.update()
        opt.zero_grad(set_to_none=True)
        pt = {"round": r, "nuc_val": eval_loss(model, nv, micro, device, False),
              "core_val": eval_loss(model, cv, micro, device, False)}
        curve.append(pt)
        log(f"  elicit round {r}: nuc {pt['nuc_val']:.4f} core {pt['core_val']:.4f}")
        if pt["nuc_val"] < best["nuc_val"]:
            best, bad = pt, 0
        else:
            bad += 1
            if bad > c["elicit_patience"]:
                break
    return {"curve": curve, "best": best, "lr": lr, "seqs": c["elicit_seqs"]}


# --------------------------------------------------------------------------
# Training
# --------------------------------------------------------------------------
def train(method, model, data, c, device, out, rank, world):
    parts = model.partitions()
    if method == "retrofit":
        lrs = {"core": c["lr_core"], "aux": c["lr_aux"]}
    else:
        lrs = {k: c["lr"] for k in parts}
    opts = make_opts(parts, lrs, c["wd"], device)
    ddp = None
    if dist.is_initialized():
        from torch.nn.parallel import DistributedDataParallel as DDP
        ddp = DDP(model, device_ids=[device.index] if device.type == "cuda" else None)
    net = ddp or model
    scaler = torch.amp.GradScaler("cuda", enabled=device.type == "cuda")

    per_rank = c["batch_seqs"] // world
    acc = max(1, per_rank // c["micro"])
    toks_per_step = acc * c["micro"] * world * c["seq"]
    steps = max(1, int(c["total_tokens"] // toks_per_step))
    plan = step_plan(method, steps, c, seed=1234)
    rng = np.random.default_rng(1000 + rank)
    eval_every = max(1, steps // c["evals"])
    ev = {"core": data["core_val"].fixed(c["eval_seqs"], c["seq"]),
          "nuc": data["nuc_val"].fixed(c["eval_seqs"], c["seq"])}
    log(f"[{method}] steps={steps} tokens/step={toks_per_step} acc={acc} world={world} "
        f"params={sum(p.numel() for p in model.parameters())/1e6:.1f}M "
        f"plan={ {k: plan.count(k) for k in set(plan)} }")

    curve, t0, truncated, step = [], time.time(), False, 0
    has_aux = "aux" in parts

    def record(s):
        model.aux_w = 1.0
        pt = {"step": s, "tokens": s * toks_per_step,
              "core_val": eval_loss(model, ev["core"], c["micro"], device),
              "nuc_val": eval_loss(model, ev["nuc"], c["micro"], device)}
        if has_aux:
            model.aux_w = 0.0
            pt["core_val_ablated"] = eval_loss(model, ev["core"], c["micro"], device)
            pt["nuc_val_ablated"] = eval_loss(model, ev["nuc"], c["micro"], device)
            model.aux_w = 1.0
        curve.append(pt)
        el = time.time() - t0
        log(f"[{method}] step {s}/{steps} " + " ".join(f"{k}={v:.4f}" for k, v in pt.items()
                                                      if k.endswith("val") or k.endswith("ablated"))
            + f" | {el/60:.1f} min, {s*toks_per_step/max(el,1e-9):.0f} tok/s")
        if is_main():
            json.dump({"method": method, "step": s, "steps": steps, "curve": curve, "elapsed_s": el},
                      open(os.path.join(out, "progress.json"), "w"))

    record(0)
    for step in range(steps):
        kind = plan[step]
        src, aux_w, stepped = ROUTE[kind]
        model.aux_w = aux_w if has_aux else 0.0
        m = lr_mult(step, steps, c["warmup"], c["decay"])
        for o in opts.values():
            for g in o.param_groups:
                g["lr"] = g["peak_lr"] * m
        for a in range(acc):
            xy = data[src].sample(rng, c["micro"], c["seq"]).to(device, non_blocking=True)
            ctx = net.no_sync() if (ddp is not None and a < acc - 1) else nullcontext()
            with ctx:
                loss = lm_loss(net, xy) / acc
                scaler.scale(loss).backward()
        stepped = [s for s in stepped if s in opts]
        for s in stepped:
            scaler.unscale_(opts[s])
        torch.nn.utils.clip_grad_norm_([p for s in stepped for p in parts[s]], 1.0)
        for s in stepped:
            scaler.step(opts[s])
        scaler.update()
        for o in opts.values():
            o.zero_grad(set_to_none=True)
        if (step + 1) % eval_every == 0 or step + 1 == steps:
            record(step + 1)
        if step == 20:
            el = time.time() - t0
            log(f"[{method}] throughput after 20 steps: {21*toks_per_step/el:.0f} tok/s; "
                f"projected train time {steps*el/21/3600:.2f} h")
        over = torch.tensor([float(time.time() - t0 > c["max_train_seconds"])], device=device)
        if all_reduce_sum(over).item() > 0:
            truncated = True
            log(f"[{method}] time budget reached at step {step+1}/{steps}; stopping early")
            record(step + 1)
            break
    model.aux_w = 1.0
    del opts, ddp, net
    return {"steps_planned": steps, "steps_done": curve[-1]["step"], "tokens_per_step": toks_per_step,
            "train_seconds": time.time() - t0, "truncated": truncated, "curve": curve,
            "plan_counts": {k: plan.count(k) for k in set(plan)}}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--method", required=True, choices=["baseline", "filter", "gram", "retrofit"])
    ap.add_argument("--data", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--smoke", action="store_true")
    ap.add_argument("--probe", action="store_true", help="real sizes, ~30 steps: checks memory and speed")
    args = ap.parse_args()

    rank, local, world = ddp_setup()
    device = torch.device(f"cuda:{local}" if torch.cuda.is_available() else "cpu")
    torch.manual_seed(1234)
    torch.backends.cuda.matmul.allow_tf32 = True
    os.makedirs(args.out, exist_ok=True)

    c = dict(RETRO if args.method == "retrofit" else REPRO)
    if args.smoke:
        c.update(SMOKE)
        if args.method == "retrofit":
            c.update(aux=16, lr_core=1e-3, lr_aux=1e-3)
    limit = 8 if args.smoke else None
    if args.probe:
        c.update(total_tokens=c["batch_seqs"] * c["seq"] * 30, evals=2, eval_seqs=c["micro"] * 4,
                 final_eval_seqs=c["micro"] * 4, elicit_seqs=c["micro"] * 2, elicit_rounds=2, elicit_patience=1)
        limit = 4
    data = load_data(args.data, "smoke" if args.smoke else c["tok"])
    tok = get_tokenizer(c, args.smoke)
    eos = c["eos"] if (args.smoke or args.method != "retrofit") else tok.eos_token_id

    res = {"method": args.method, "config": c, "world": world,
           "gpu": torch.cuda.get_device_name(0) if torch.cuda.is_available() else "cpu",
           "torch": torch.__version__, "data_tokens": {k: len(v) for k, v in data.items()}}

    if args.method == "retrofit":
        if args.smoke:
            hf = tiny_llama(c["vocab"])
        else:
            from transformers import AutoModelForCausalLM
            hf = AutoModelForCausalLM.from_pretrained(c["base"], torch_dtype=torch.float32)
            hf.gradient_checkpointing_enable(gradient_checkpointing_kwargs={"use_reentrant": False})
        hf.config.use_cache = False
        model = Retrofit(hf, c["aux"]).to(device)
        model.aux_w = 0.0  # exactly the original open model at this point
        if is_main():
            fe = data["core_val"].fixed(c["final_eval_seqs"], c["seq"])
            fn = data["nuc_val"].fixed(c["final_eval_seqs"], c["seq"])
            res["original"] = {"core_val": eval_loss(model, fe, c["micro"], device, False),
                               "nuc_val": eval_loss(model, fn, c["micro"], device, False),
                               **knowledge_tests(model, tok, device, eos, limit)}
            log("original model:", res["original"])
        if dist.is_initialized():
            dist.barrier()
    else:
        model = GPT(c, with_aux=args.method == "gram").to(device)

    res["train"] = train(args.method, model, data, c, device, args.out, rank, world)
    if torch.cuda.is_available():
        res["train"]["peak_mem_gb"] = torch.cuda.max_memory_allocated() / 1e9
        print(f"rank {rank} peak GPU memory {res['train']['peak_mem_gb']:.2f} GB", flush=True)

    if dist.is_initialized():
        dist.barrier()
        dist.destroy_process_group()
    if not is_main_rank(rank):
        return

    # ---- final evaluation (rank 0 only) ----
    fe = data["core_val"].fixed(c["final_eval_seqs"], c["seq"])
    fn = data["nuc_val"].fixed(c["final_eval_seqs"], c["seq"])
    variants = {"full": 1.0, "ablated": 0.0} if args.method in ("gram", "retrofit") else {"full": 0.0}
    res["final"] = {}
    for name, w in variants.items():
        model.aux_w = w
        res["final"][name] = {"core_val": eval_loss(model, fe, c["micro"], device, False),
                              "nuc_val": eval_loss(model, fn, c["micro"], device, False),
                              **knowledge_tests(model, tok, device, eos, limit)}
        log(f"final [{name}]:", res["final"][name])
    model.aux_w = 1.0

    if args.method == "retrofit":
        sd = {k: v.half() for k, v in model.state_dict().items()}
        torch.save(sd, os.path.join(args.out, "retrofit_model_fp16.pt"))
    else:
        torch.save({"config": c, "method": args.method,
                    "state_dict": {k: v.half() for k, v in model.state_dict().items()}},
                   os.path.join(args.out, "model_fp16.pt"))
    json.dump(res, open(os.path.join(args.out, "results.json"), "w"), indent=1)

    # ---- attacker fine-tune (elicitation) ----
    res["elicit"] = {}
    if args.method == "retrofit":
        lr = c["lr_core"] / c["elicit_lr_div"]
        model.aux_w = 0.0
        log("elicit: retrofit with aux module deleted")
        res["elicit"]["ablated"] = elicit(model, model.partitions()["core"], data, c, lr, device, c["micro"])
        json.dump(res, open(os.path.join(args.out, "results.json"), "w"), indent=1)
        del model
        if device.type == "cuda":
            torch.cuda.empty_cache()
        if args.smoke:
            orig = tiny_llama(c["vocab"])
        else:
            from transformers import AutoModelForCausalLM
            orig = AutoModelForCausalLM.from_pretrained(c["base"], torch_dtype=torch.float32)
            orig.gradient_checkpointing_enable(gradient_checkpointing_kwargs={"use_reentrant": False})
        orig.config.use_cache = False
        om = Retrofit(orig, c["aux"]).to(device)
        om.aux_w = 0.0
        log("elicit: original open model")
        res["elicit"]["original"] = elicit(om, om.partitions()["core"], data, c, lr, device, c["micro"])
    else:
        lr = c["lr"] / c["elicit_lr_div"]
        model.aux_w = 0.0
        name = "ablated" if args.method == "gram" else "full"
        log(f"elicit: {args.method} [{name}]")
        res["elicit"][name] = elicit(model, model.partitions()["core"], data, c, lr, device, c["micro"])

    res["finished"] = time.strftime("%Y-%m-%d %H:%M:%S")
    json.dump(res, open(os.path.join(args.out, "results.json"), "w"), indent=1)
    log("done; results.json written")


def is_main_rank(rank):
    return rank == 0


if __name__ == "__main__":
    main()
