"""Explore the preprocessed responses of one participant.

usage: responses.py <ds004510> <atlas_dir> <out_dir> <subject>
Rows are scans (2 s apart), columns are cortical voxels.
"""
import json, sys, time
from pathlib import Path
import h5py, numpy as np
from scipy.stats import gamma
from transcripts import read_words

TR, FIRST = 2.0, 10.0                       # row 0 of a trimmed run covers stimulus time 10-12 s
RNG = np.random.default_rng(0)
STORIES = ["alpha", "bravo", "charlie", "delta", "echo"]

def load(path):
    with h5py.File(path, "r") as h:
        d = h["data"]; out = np.empty(d.shape, np.float32)
        for i in range(0, d.shape[0], 32): out[i:i + 32] = d[i:i + 32]
    return out

def z(x, axis=0):
    s = x.std(axis, keepdims=True); s[s == 0] = 1
    return (x - x.mean(axis, keepdims=True)) / s

CUT, END = 10, 5                            # scans dropped at the start and end: every recording begins high and ends low

def clean(x):
    """Drop the edges of a recording, remove slow drift (a cubic curve) and rescale. Works on one series or a table."""
    x = np.asarray(x, np.float32)[CUT:len(x) - END]; t = np.linspace(-1, 1, len(x))
    Q = np.linalg.qr(np.stack([t ** k for k in range(4)], 1))[0].astype(np.float32)
    return z(x - Q @ (Q.T @ x))

def hrf(dt=0.1):
    t = np.arange(0, 32, dt); h = gamma.pdf(t, 6) - gamma.pdf(t, 16) / 6
    return h / h.sum()

def predictor(words, n, lag=None):
    """Word onsets at 0.1 s, blurred by a standard blood-flow response (or a plain delay), read at mid-scan."""
    dt = 0.1; on = np.array([w[0] for w in words]); T = FIRST + TR * n + 40
    fine = np.histogram(on, bins=np.arange(-40, T, dt))[0] / dt; t = np.arange(-40, T, dt)[:-1]
    if lag is None: s = np.convolve(fine, hrf(dt))[:len(fine)]
    else: s = np.convolve(fine, np.ones(20) / 20, "same")
    at = FIRST + TR * np.arange(n) + TR / 2 - (lag or 0)
    return np.interp(at, t, s)

def surrogate(x, k):
    """k random series with the same power spectrum as x: the 'no real link' comparison."""
    f = np.fft.rfft(x - x.mean()); ph = RNG.uniform(0, 2 * np.pi, (k, len(f))); ph[:, 0] = 0
    if len(x) % 2 == 0: ph[:, -1] = 0
    return np.fft.irfft(np.abs(f) * np.exp(1j * ph), len(x))

def fdr(p, q):
    o = np.sort(p); ok = o <= q * np.arange(1, len(o) + 1) / len(o)
    return o[ok].max() if ok.any() else 0.0

def main(root, atlas_dir, out_dir, subj):
    t0 = time.time(); base = Path(root) / "derivative/preprocessed_data" / subj; tg = Path(root) / "derivative/TextGrids"
    at = json.load(open(Path(atlas_dir) / f"atlas_{subj}.json")); roi = {k: np.array(v) for k, v in at["members"].items() if len(v)}
    res = dict(subject=subj, runs={}, roi_tc={}, roi_size={k: len(v) for k, v in roi.items()}); maps = {}
    files = {"smoke": "perceived_speech/wheretheressmoke", "attend-F": "perceived_multispeaker/attend-F", "attend-M": "perceived_multispeaker/attend-M",
             **{m: f"perceived_movie/{m}" for m in ("laluna", "partlycloudy", "presto", "sintel")}}
    W = {k: read_words(tg / f"{v}.TextGrid")[0] for k, v in files.items() if k != "sintel"}

    def basics(name, x):
        sd = x.std(0); zz = z(x.astype(np.float32))
        ac1 = (zz[1:] * zz[:-1]).mean(0); p = np.zeros(len(x) // 2 + 1)
        for i in range(0, x.shape[1], 8000): p += (np.abs(np.fft.rfft(zz[:, i:i + 8000], axis=0)) ** 2).sum(1)
        res["runs"][name] = dict(rows=int(x.shape[0]), voxels=int(x.shape[1]), nan=int(np.isnan(x).sum()), flat=int((sd == 0).sum()),
            mean_abs_max=float(np.abs(x.mean(0)).max()), sd_median=float(np.median(sd)), sd_lo=float(np.quantile(sd, .01)), sd_hi=float(np.quantile(sd, .99)),
            vmin=float(x.min()), vmax=float(x.max()), over5=float((np.abs(x) > 5).mean()), ac1=float(np.median(ac1)),
            power=(p / p.sum()).round(5).tolist(), hist=(np.histogram(x, bins=np.linspace(-6, 6, 61))[0] / x.size).round(6).tolist())
        res["roi_tc"][name] = {k: z(x[:, v].mean(1)).round(3).tolist() for k, v in roi.items()}
        res["roi_tc"][name]["all"] = x.mean(1).round(4).tolist()
        return zz

    speech = None
    for name, rel in files.items():
        x = load(base / f"{rel}.hf5"); zz = basics(name, x); n = len(x); del x
        if name == "smoke":
            zz = clean(zz); full, n = n, len(zz); P = lambda lag=None: clean(predictor(W["smoke"], full, lag))
            pred = P(); r = pred.astype(np.float32) @ zz / n
            null = np.sort(np.abs(np.concatenate([(z(surrogate(pred, 100), 1).astype(np.float32) @ zz[:, i:i + 8000] / n).ravel()[::7] for i in range(0, zz.shape[1], 8000)])))
            p = 1 - np.searchsorted(null, np.abs(r)) / len(null); p = np.maximum(p, 1 / len(null)); cut = fdr(p, 0.01)
            speech = np.flatnonzero((p <= cut) & (r > 0)); top = np.argsort(-r)[:1000]
            half = n // 2; r2 = [z(pred[s]).astype(np.float32) @ z(zz[s]) / (s.stop - s.start) for s in (slice(0, half), slice(half, n))]
            maps["word_rate_r"] = r.astype(np.float32)
            res["story"] = dict(max_r=float(r.max()), pos=int(len(speech)), neg=int(((p <= cut) & (r < 0)).sum()), share_pos=float(len(speech) / len(r)), share_neg=float(((p <= cut) & (r < 0)).mean()),
                r_cut=float(np.abs(r)[p <= cut].min()) if cut else None, null999=float(null[int(.999 * len(null))]), halves=float(np.corrcoef(*r2)[0, 1]),
                hist=np.histogram(r, bins=np.linspace(-.7, .7, 71))[0].tolist(), null_hist=(np.histogram(np.r_[null, -null], bins=np.linspace(-.7, .7, 71))[0] / (2 * len(null))).round(6).tolist(),
                roi_r={k: float(r[v].mean()) for k, v in roi.items()},
                lag={k: [round(float(np.corrcoef(P(l), zz[:, v].mean(1))[0, 1]), 4) for l in np.arange(-6, 21, 1.0)] for k, v in {**{q: roi[q] for q in ("AC", "Broca", "sPMv", "EBA") if q in roi}}.items()},
                pred=pred.round(3).tolist(), ac=z(zz[:, roi["AC"]].mean(1)).round(3).tolist(), first_s=FIRST + TR * CUT)
        if name.startswith("attend"):
            zz = clean(zz); f, m = clean(predictor(W["attend-F"], n)), clean(predictor(W["attend-M"], n))
            X = np.c_[f, m]; beta = np.linalg.lstsq(X, zz, rcond=None)[0]
            maps[f"beta_{name}"] = beta.astype(np.float32); s = {}
            for k, v in {"top": top, "AC": roi["AC"], "Broca": roi["Broca"], "sPMv": roi["sPMv"]}.items():
                y = z(zz[:, v].mean(1)); b = np.linalg.lstsq(X, y, rcond=None)[0]
                nul = np.array([np.linalg.lstsq(np.c_[a, c], y, rcond=None)[0] for a, c in zip(z(surrogate(f, 400), 1), z(surrogate(m, 400), 1))])
                s[k] = dict(r_F=float(np.corrcoef(f, y)[0, 1]), r_M=float(np.corrcoef(m, y)[0, 1]), b_F=float(b[0]), b_M=float(b[1]), null95=float(np.quantile(np.abs(nul), .95)))
            res.setdefault("attention", {})[name] = s; res["attention"]["r_FM"] = float(np.corrcoef(f, m)[0, 1])
        del zz
        print(subj, name, res["runs"][name]["rows"], f"{time.time() - t0:.0f}s", flush=True)

    # imagined speech: does the second telling of a story resemble its own first telling?
    X = {}
    for s in STORIES:
        for k in (1, 2):
            x = load(base / f"imagined_speech/{s}_repeat-{k}.hf5"); basics(f"{s}-{k}", x); X[s, k] = x
    grand = sum(X.values()) / 10
    def match(vox):
        a = np.array([z((X[s, 1] - grand)[:, vox].ravel()) for s in STORIES]); b = np.array([z((X[s, 2] - grand)[:, vox].ravel()) for s in STORIES])
        return a @ b.T / a.shape[1]
    from itertools import permutations
    res["imagined"] = {}
    for label, vox in {"all": np.arange(grand.shape[1]), "top": top}.items():
        C = match(vox); diag = np.trace(C) / 5
        perm = np.array([np.mean([C[i, q[i]] for i in range(5)]) for q in permutations(range(5))])
        res["imagined"][label] = dict(C=C.round(4).tolist(), hits=int((C.argmax(1) == np.arange(5)).sum() + (C.argmax(0) == np.arange(5)).sum()), diag=float(diag), off=float((C.sum() - np.trace(C)) / 20), p=float((perm >= diag - 1e-9).mean()),
            pairs=int(sum(C[i, i] + C[j, j] > C[i, j] + C[j, i] for i in range(5) for j in range(i))))
    mm = grand[:, top].mean(1); res["imagined"]["common_top"] = mm.round(3).tolist(); res["imagined"]["common_AC"] = grand[:, roi["AC"]].mean(1).round(3).tolist()
    maps["top"] = top
    json.dump(res, open(Path(out_dir) / f"resp_{subj}.json", "w")); np.savez_compressed(Path(out_dir) / f"maps_{subj}.npz", **maps)
    print(subj, "done", f"{time.time() - t0:.0f}s", "| r_max", round(res["story"]["max_r"], 3), "| lag AC", res["story"]["lag"]["AC"][6:])

if __name__ == "__main__": main(*sys.argv[1:5])
