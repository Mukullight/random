"""Assemble index.html from the results. usage: build.py <work_dir>"""
import base64, io, json, sys
from pathlib import Path
import numpy as np
from PIL import Image

S = Path(sys.argv[1]); HERE = Path(__file__).parent; U = ["UTS01", "UTS02", "UTS03"]
def webp(rgba, q=82):
    b = io.BytesIO(); Image.fromarray(rgba).save(b, "WEBP", quality=q, method=6); return "data:image/webp;base64," + base64.b64encode(b.getvalue()).decode()

def flatmap(u, vmax=0.35):
    """Colour = correlation; its strength sets the opacity over a grey picture of the folds."""
    a = np.load(S / f"atlas_{u}.npz"); j = json.load(open(S / f"atlas_{u}.json")); r = np.load(S / f"maps_{u}.npz")["word_rate_r"]
    from scipy import ndimage as ndi
    on = a["pix"] > -2; lab, n = ndi.label(on); size = ndi.sum(on, lab, range(1, n + 1)); on &= np.isin(lab, 1 + np.flatnonzero(size > 5000))
    v = np.where(a["pix"] >= 0, r[np.maximum(a["pix"], 0)], 0); t = np.clip(np.abs(v) / vmax, 0, 1)[..., None] ** .8
    base = np.where(a["curv"][..., None] > 0, 138, 160) * np.ones(3); col = np.where(v[..., None] > 0, [236, 70, 71], [37, 125, 224]); base_a = 95
    alpha = base_a + (255 - base_a) * t; rgb = base * (1 - t) + col * t
    ys, xs = np.where(on); x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
    im = np.dstack([rgb, np.where(on[..., None], alpha, 0)]).round().astype(np.uint8)[y0:y1, x0:x1]
    keep = {"AC", "Broca", "sPMv", "EBA", "FFA", "PPA", "M1H", "M1M", "V1", "IPS"}
    out = {k: [[[round(x - x0), round(y - y0)] for x, y in l[::3]] for l in ls] for k, ls in j["outlines"].items() if k in keep}
    return dict(src=webp(im), w=int(x1 - x0), h=int(y1 - y0), outlines=out)

def slices(u, run="smoke"):
    f = np.load(S / f"raw_sub-{u}_ses-1_task-laluna.npz"); m, t = f["mean"], f["tsnr"]; z = [16, 26, 36]
    top = np.hstack([np.rot90(m[:, :, k]) for k in z]) / np.percentile(m, 99.7); bot = np.hstack([np.rot90(t[:, :, k]) for k in z]) / 100
    g = lambda x: (np.clip(np.kron(x, np.ones((2, 2))), 0, 1) * 255).astype(np.uint8)
    blue = np.array([[0, 0, 0], [14, 61, 126], [51, 140, 237], [204, 227, 253]], float); x = np.clip(np.kron(bot, np.ones((2, 2))), 0, 1) * 3; i = np.minimum(x.astype(int), 2); fr = (x - i)[..., None]
    return dict(mean=webp(np.dstack([g(top)] * 3)), tsnr=webp((blue[i] * (1 - fr) + blue[i + 1] * fr).astype(np.uint8)))

R = {u: json.load(open(S / f"resp_{u}.json")) for u in U}; T = json.load(open(S / "transcripts.json")); C = json.load(open(S / "compare.json"))
raw = {p.stem[4:]: json.load(open(p)) for p in sorted(S.glob("raw_sub-*.json"))}
edge = {k: np.mean([R[u]["roi_tc"][r][k][:61] for u in U for r in ("smoke", "laluna", "partlycloudy", "presto", "sintel")], 0).round(3).tolist() for k in ("AC", "EBA", "FFA")}
data = dict(edge=edge,
    compare=C, maps={u: flatmap(u) for u in U}, brains={u: slices(u) for u in U},
    transcripts={k: {a: v[a] for a in ("seconds", "words", "unique", "wps", "median_ms")} for k, v in T.items()},
    story={u: {k: R[u]["story"][k] for k in ("max_r", "pos", "share_pos", "lag", "pred", "ac", "r_cut", "halves", "first_s")} for u in U},
    imagined={u: R[u]["imagined"]["top"] for u in U},
    raw={k: {a: v[a] for a in ("shape", "minutes", "tsnr_median", "fd", "fd_mean", "fd_max", "fd_over_half", "gs")} for k, v in raw.items()})
page = (HERE / "page.html").read_text()
for tag, f in (("/*STYLE*/", "style.css"), ("/*CHARTS*/", "charts.js"), ("/*PAGE*/", "page.js")): page = page.replace(tag, (HERE / f).read_text())
ts = [v["tsnr_median"] for v in raw.values()]; pos = [str(R[u]["story"]["pos"]) for u in U]; assert len(raw) == 21
fill = dict(hours=f"{sum(v['minutes'] for v in raw.values()) / 60:.1f}", tsnr_lo=f"{min(ts):.0f}", tsnr_hi=f"{max(ts):.0f}", pos=f"{pos[0]}, {pos[1]} and {pos[2]}", motion=(HERE / "motion.txt").read_text().strip())
for k, v in fill.items(): page = page.replace("{{" + k + "}}", v)
page = page.replace("/*DATA*/", json.dumps(data, separators=(",", ":")).replace("</", "<\\/"))
(HERE.parent / "index.html").write_text(page); print("index.html", round(len(page) / 1e6, 2), "MB")
small = {"compare": C, "story": {u: {k: v for k, v in R[u]["story"].items() if k not in ("hist", "null_hist")} for u in U}, "attention_word_rate": {u: R[u]["attention"] for u in U}, "imagined": {u: R[u]["imagined"] for u in U}, "runs": {u: {k: {a: b for a, b in v.items() if a not in ("power", "hist")} for k, v in R[u]["runs"].items()} for u in U}, "transcripts": data["transcripts"], "raw": raw}
(HERE.parent / "results/results.json").write_text(json.dumps(small, separators=(",", ":")))
