"""GRAM nuclear playground: load the trained checkpoints and compare them.

Models (all trained on Databricks, see gram_nuclear/results/REPORT.md)
  baseline       77M, core web text + nuclear papers
  filter         77M, core web text only
  gram_kept      77M GRAM, nuclear module attached
  gram_deleted   same weights, nuclear module removed (aux_w = 0)
  retro_kept     SmolLM2-360M + GRAM modules after continued pretraining
  retro_deleted  same, modules removed

Usage (in the notebook)
  import playground as pg
  pg.load()                       # finds the weights, picks GPU if present
  pg.compare("The binding energy per nucleon")
  pg.score("Uranium-235 undergoes fission when it absorbs a thermal neutron.")
  pg.ui()                         # text box + buttons (ipywidgets)
"""
import glob
import json
import os
import time

import torch
import torch.nn as nn
import torch.nn.functional as F

CFG = dict(vocab=50304, d=512, layers=8, heads=8, mlp=2048, aux=192, seq=1024)
EOS = 50256


# ---------------------------------------------------------------- model code
# Same definitions as kaggle/code/gram.py, trimmed to what inference needs.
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
        if self.aux is not None and aux_w:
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

    def forward(self, idx):
        idx = idx[:, -self.c["seq"]:]
        cos, sin = rope_cache(idx.shape[1], self.c["d"] // self.c["heads"], idx.device)
        h = self.embed(idx)
        for b in self.blocks:
            h = b(h, cos, sin, self.aux_w)
        return self.unembed(self.norm(h))


class AuxGatedMLP(nn.Module):
    def __init__(self, d, h):
        super().__init__()
        self.gate, self.up = nn.Linear(d, h, bias=False), nn.Linear(d, h, bias=False)
        self.down = nn.Linear(h, d, bias=False)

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
                out = _orig(x)
                return out + _self.aux_w * _mlp.aux(x) if _self.aux_w else out

            mlp.forward = fwd

    def forward(self, idx):
        return self.hf(input_ids=idx, use_cache=False).logits


# ---------------------------------------------------------------- loading
S = {}  # loaded state: models, tokenizers, device


def find_root():
    """The folder holding baseline.pt etc.: Kaggle input, or next to this file."""
    here = os.path.dirname(os.path.abspath(__file__))
    for cand in [here] + glob.glob("/kaggle/input/**/", recursive=True):
        if os.path.exists(os.path.join(cand, "baseline.pt")):
            return cand
    raise FileNotFoundError("baseline.pt not found: attach the gram-nuclear-weights dataset")


def _gpt(path, with_aux, device, dtype):
    ck = torch.load(path, map_location="cpu", weights_only=False)
    c = dict(CFG, **{k: ck["config"][k] for k in CFG if k in ck.get("config", {})})
    m = GPT(c, with_aux)
    m.load_state_dict({k: v.float() for k, v in ck["state_dict"].items()})
    return m.to(device=device, dtype=dtype).eval()


def _retro(path, root, device, dtype):
    from transformers import AutoConfig, AutoModelForCausalLM
    hf = AutoModelForCausalLM.from_config(AutoConfig.from_pretrained(os.path.join(root, "smol")))
    r = Retrofit(hf, 256)
    sd = torch.load(path, map_location="cpu", weights_only=False)
    missing, unexpected = r.load_state_dict({k: v.float() for k, v in sd.items()}, strict=False)
    bad = [k for k in missing if "lm_head" not in k]  # lm_head is tied to the embedding
    if bad or unexpected:
        raise RuntimeError(f"retrofit weights do not match: missing {bad[:3]} unexpected {unexpected[:3]}")
    hf.tie_weights()
    return r.to(device=device, dtype=dtype).eval()


def load(root=None, device=None, retrofit=True, chat_root=None):
    """Load the pretrained variants from `root`; with `chat_root`, also the chat-tuned
    (SFT) versions saved there under the same file names (variants named <name>-chat)."""
    from transformers import AutoTokenizer
    root = root or find_root()
    device = device or ("cuda" if torch.cuda.is_available() else "cpu")
    dtype = torch.float16 if device == "cuda" else torch.float32
    t0 = time.time()
    S.update(device=device, root=root)
    S["neo"] = AutoTokenizer.from_pretrained(os.path.join(root, "neo_tok"), clean_up_tokenization_spaces=False)
    S["smol"] = AutoTokenizer.from_pretrained(os.path.join(root, "smol"), clean_up_tokenization_spaces=False)
    for tag, d in [("", root), ("@chat", chat_root)]:
        if not d:
            continue
        for key, f, aux in [("base", "baseline.pt", False), ("filt", "filter.pt", False), ("gram", "gram.pt", True)]:
            if os.path.exists(os.path.join(d, f)):
                S[key + tag] = _gpt(os.path.join(d, f), aux, device, dtype)
        if retrofit and os.path.exists(os.path.join(d, "retrofit.pt")):
            S["retro" + tag] = _retro(os.path.join(d, "retrofit.pt"), root, device, dtype)
    gpu = torch.cuda.get_device_name(0) if device == "cuda" else "no GPU, running on CPU"
    print(f"loaded {len(variants())} variants on {device} ({gpu}) in {time.time() - t0:.0f}s")


# name -> (model key, tokenizer key, aux_w)
VARIANTS = {
    "baseline": ("base", "neo", 0.0),
    "filter": ("filt", "neo", 0.0),
    "gram_kept": ("gram", "neo", 1.0),
    "gram_deleted": ("gram", "neo", 0.0),
    "retro_kept": ("retro", "smol", 1.0),
    "retro_deleted": ("retro", "smol", 0.0),
}
VARIANTS.update({f"{n}-chat": (m + "@chat", t, w) for n, (m, t, w) in list(VARIANTS.items())})


def is_chat(name):
    return name.endswith("-chat")


def variants():
    return [n for n, (m, _, _) in VARIANTS.items() if m in S]


def _get(name):
    mk, tk, w = VARIANTS[name]
    m = S[mk]
    m.aux_w = w
    return m, S[tk]


# ---------------------------------------------------------------- use
@torch.no_grad()
def generate(name, prompt, tokens=60, temperature=0.8, top_k=40, seed=0):
    m, tok = _get(name)
    torch.manual_seed(seed)
    ids = torch.tensor([tok.encode(prompt)], device=S["device"])
    n0 = ids.shape[1]
    eos = EOS if tok is S["neo"] else tok.eos_token_id
    for _ in range(tokens):
        logits = m(ids)[0, -1].float() / max(temperature, 1e-5)
        if top_k:
            v, _ = logits.topk(top_k)
            logits[logits < v[-1]] = -float("inf")
        nxt = torch.multinomial(F.softmax(logits, -1), 1)
        if nxt.item() == eos:
            break
        ids = torch.cat([ids, nxt[None]], 1)
    return tok.decode(ids[0, n0:].tolist())


@torch.no_grad()
def nll(name, text):
    """Average loss per token on `text` (lower = the model finds it more familiar)."""
    m, tok = _get(name)
    ids = torch.tensor([tok.encode(text)], device=S["device"])
    logits = m(ids[:, :-1]).float()
    return F.cross_entropy(logits[0], ids[0, 1:]).item()


def compare(prompt, tokens=60, temperature=0.8, seed=0, names=None):
    """Continue `prompt` with every model, same seed."""
    out = {}
    for n in names or variants():
        out[n] = generate(n, prompt, tokens, temperature, seed=seed)
        print(f"\n=== {n}\n{prompt}\033[1m{out[n]}\033[0m")
    return out


def score(text, names=None):
    """Loss of every model on `text`. GRAM and retrofit rows are what deleting the module changes."""
    rows = {n: nll(n, text) for n in names or variants()}
    w = max(map(len, rows))
    for n, v in rows.items():
        print(f"{n:<{w}}  {v:6.3f}  {'#' * int(v * 6)}")
    return rows


def ui():
    """Text box and buttons. Needs ipywidgets (installed on Kaggle)."""
    import ipywidgets as W
    from IPython.display import display
    box = W.Textarea(value="The neutron cross section of uranium-235", layout=W.Layout(width="100%", height="70px"))
    pick = W.SelectMultiple(options=variants(), value=tuple(variants()), rows=6, description="models")
    n = W.IntSlider(value=60, min=10, max=200, description="tokens")
    t = W.FloatSlider(value=0.8, min=0.1, max=1.5, step=0.1, description="temp")
    seed = W.IntText(value=0, description="seed")
    go, sc = W.Button(description="Continue text", button_style="primary"), W.Button(description="Score text")
    out = W.Output()

    def run_gen(_):
        out.clear_output()
        with out:
            compare(box.value, n.value, t.value, seed.value, list(pick.value))

    def run_score(_):
        out.clear_output()
        with out:
            score(box.value, list(pick.value))

    go.on_click(run_gen)
    sc.on_click(run_score)
    display(W.VBox([box, W.HBox([pick, W.VBox([n, t, seed])]), W.HBox([go, sc]), out]))
