"""Compare the three participants region by region. usage: compare.py <dir with resp_*.json>

Brains differ in shape and voxel count, so voxels cannot be matched one to one. Each region's
average time course can: if two people's regions rise and fall together, the shared stimulus is driving both."""
import json, sys
from itertools import combinations, permutations
from pathlib import Path
import numpy as np

S = Path(sys.argv[1]); U = ["UTS01", "UTS02", "UTS03"]; R = {u: json.load(open(S / f"resp_{u}.json")) for u in U}; rng = np.random.default_rng(0)
GROUPS = {"Story (heard)": ["smoke"], "Two voices (heard)": ["attend-F", "attend-M"], "Silent films (watched)": ["laluna", "partlycloudy", "presto", "sintel"]}
rois = sorted(set.intersection(*[set(R[u]["roi_size"]) for u in U]))
z = lambda x: (x - x.mean(-1, keepdims=True)) / x.std(-1, keepdims=True)
tc = lambda u, run, k: z(np.array(R[u]["roi_tc"][run][k]))

def surro(x, n):
    f = np.fft.rfft(x); ph = rng.uniform(0, 2 * np.pi, (n, len(f))); ph[:, 0] = 0
    if len(x) % 2 == 0: ph[:, -1] = 0
    return z(np.fft.irfft(np.abs(f) * np.exp(1j * ph), len(x)))

out = dict(rois=rois, isc={}, attention={}, imagined={})
for g, runs in GROUPS.items():
    n = sum(len(tc("UTS01", r, "AC")) for r in runs); out["isc"][g] = {}
    for k in rois:
        pair = []; null = np.zeros(2000)
        for a, b in combinations(U, 2):
            pair.append(sum(tc(a, r, k) @ tc(b, r, k) for r in runs) / n)
        for r in runs:
            sx = [surro(tc(u, r, k), 2000) for u in U]
            for i, j in combinations(range(3), 2): null += (sx[i] * sx[j]).sum(1) / n / 3
        m = float(np.mean(pair)); out["isc"][g][k] = dict(mean=round(m, 3), pairs=[round(float(p), 3) for p in pair], p=float((1 + (null >= m).sum()) / 2001), null95=round(float(np.quantile(null, .95)), 3))

for k in rois:                                             # same sound, different listening goal
    same, diff, own = [], [], []
    for a, b in combinations(U, 2):
        same += [float(tc(a, c, k) @ tc(b, c, k) / 167) for c in ("attend-F", "attend-M")]
        diff += [float(tc(a, c, k) @ tc(b, d, k) / 167) for c, d in (("attend-F", "attend-M"), ("attend-M", "attend-F"))]
    own = [float(tc(u, "attend-F", k) @ tc(u, "attend-M", k) / 167) for u in U]
    out["attention"][k] = dict(same=round(np.mean(same), 3), diff=round(np.mean(diff), 3), own=[round(o, 3) for o in own], own_mean=round(np.mean(own), 3))

for lab in ("all", "top"):
    C = [np.array(R[u]["imagined"][lab]["C"]) for u in U]; mean = sum(C) / 3; P = list(permutations(range(5)))
    per = [np.array([np.mean([c[i, q[i]] for i in range(5)]) for q in P]) for c in C]; obs = np.mean([p[0] for p in per])
    null = np.mean([rng.choice(p, 20000) for p in per], 0)
    out["imagined"][lab] = dict(C=mean.round(4).tolist(), diag=float(obs), off=float((mean.sum() - np.trace(mean)) / 20), p=float((1 + (null >= obs - 1e-9).sum()) / 20001), hits=[R[u]["imagined"][lab]["hits"] for u in U], pairs=[R[u]["imagined"][lab]["pairs"] for u in U], subj_p=[R[u]["imagined"][lab]["p"] for u in U])
json.dump(out, open(S / "compare.json", "w"))
print(f"{'region':8}" + "".join(f"{g[:18]:>30}" for g in GROUPS) + "   same-goal  other-goal  own F~M")
for k in rois: print(f"{k:8}" + "".join(f"{out['isc'][g][k]['mean']:>14.2f} (p={out['isc'][g][k]['p']:.4f})" for g in GROUPS) + f"  {out['attention'][k]['same']:8.2f} {out['attention'][k]['diff']:8.2f}   {out['attention'][k]['own']}")
print({k: {a: b for a, b in v.items() if a != 'C'} for k, v in out["imagined"].items()})
