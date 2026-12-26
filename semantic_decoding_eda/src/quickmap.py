"""Preview: paint one voxel map on the flat cortex, to check orientation and region outlines."""
import json, sys, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
S, u = sys.argv[1:3]; a = np.load(f"{S}/atlas_{u}.npz"); j = json.load(open(f"{S}/atlas_{u}.json")); m = np.load(f"{S}/maps_{u}.npz")["word_rate_r"]
pix = a["pix"]; img = np.where(pix >= 0, m[np.maximum(pix, 0)], np.nan)
f, ax = plt.subplots(2, 1, figsize=(14, 12)); c = a["curv"]
ax[0].imshow(np.where(np.isnan(c), np.nan, np.where(c > 0, .45, .7)), cmap="gray", vmin=0, vmax=1); ax[1].imshow(img, cmap="RdBu_r", vmin=-.35, vmax=.35)
for x in ax:
    x.axis("off")
    for k, ls in j["outlines"].items():
        for l in ls: l = np.array(l); x.plot(*l.T, "k", lw=1); x.text(*l.mean(0), k, ha="center", fontsize=9, color="k")
plt.tight_layout(); plt.savefig(f"{S}/quick_{u}.png", dpi=70)
