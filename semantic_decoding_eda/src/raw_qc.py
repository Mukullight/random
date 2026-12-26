"""Quality checks on one raw scan: signal stability, head movement, volume-to-volume change.

usage: raw_qc.py <file.nii.gz> <out_dir>        or  raw_qc.py --selftest
"""
import json, sys, time
from pathlib import Path
import nibabel as nib, numpy as np
from scipy import ndimage as ndi

def shrink(v):
    x, y, z = (s // 2 * 2 for s in v.shape); v = v[:x, :y, :z].astype(np.float32)
    return v.reshape(x // 2, 2, y // 2, 2, z // 2, 2).mean((1, 3, 5))

def motion(small, vox):
    """Six small rigid movements per volume, by least squares against the mean volume.

    The image change caused by a small movement is (image slope) x (displacement), so the
    movement can be read off by regression. Good for movements below about one voxel."""
    sm = np.stack([ndi.gaussian_filter(v, 1.0) for v in small]); ref = sm.mean(0); m = ref > 0.35 * np.percentile(ref, 98)
    g = np.stack(np.gradient(ref, *vox)); grid = np.stack(np.meshgrid(*[np.arange(s) * d for s, d in zip(ref.shape, vox)], indexing="ij")); c = np.array([grid[i][m].mean() for i in range(3)])
    r = grid - c[:, None, None, None]
    rot = [g[2] * r[1] - g[1] * r[2], g[0] * r[2] - g[2] * r[0], g[1] * r[0] - g[0] * r[1]]
    A = np.stack([ref[m]] + [-a[m] for a in (*g, *rot)], 1).astype(np.float64); P = np.linalg.pinv(A)
    b = (P @ sm[:, m].T.astype(np.float64)).T
    return b[:, 1:4] / b[:, :1], b[:, 4:7] / b[:, :1]

def run(path, out):
    t0 = time.time(); img = nib.load(path); h = img.header; vox = [float(x) for x in h.get_zooms()[:3]]; tr = float(h.get_zooms()[3])
    d = np.asanyarray(img.dataobj); d = d if d.dtype == np.int16 else d.astype(np.float32); T = d.shape[3]
    mean = np.empty(d.shape[:3], np.float32); sd = np.empty_like(mean)
    t = np.linspace(-1, 1, T); Q = np.linalg.qr(np.stack([np.ones(T), t, t ** 2], 1))[0].astype(np.float32)
    for k in range(d.shape[2]):
        s = d[:, :, k].reshape(-1, T).astype(np.float32); mean[:, :, k] = s.mean(1).reshape(d.shape[:2]); e = s - (s @ Q) @ Q.T; sd[:, :, k] = e.std(1).reshape(d.shape[:2])
    lvl = np.percentile(mean, 98); m = ndi.binary_fill_holes(ndi.binary_opening(mean > 0.3 * lvl, iterations=2)); lab, n = ndi.label(m)
    if n > 1: m = lab == 1 + np.argmax(ndi.sum(m, lab, range(1, n + 1)))
    tsnr = np.where(m & (sd > 0), mean / np.maximum(sd, 1e-6), 0)
    gs = np.empty(T); dv = np.zeros(T); prev = None; small = np.empty((T, *(s // 2 for s in d.shape[:3])), np.float32); base = np.maximum(mean[m], 1)
    for i in range(T):
        v = d[..., i]; p = v[m].astype(np.float32) / base * 100; gs[i] = p.mean(); dv[i] = 0 if prev is None else np.sqrt(((p - prev) ** 2).mean()); prev = p; small[i] = shrink(v)
    tr_mm, rot = motion(small, [2 * x for x in vox]); step = np.abs(np.diff(tr_mm, axis=0)).sum(1) + 50 * np.abs(np.diff(rot, axis=0)).sum(1); fd = np.r_[0, step]
    name = Path(path).name.replace("_bold.nii.gz", ""); q = tsnr[m]
    res = dict(name=name, shape=list(d.shape), voxel_mm=[round(x, 3) for x in vox], tr=tr, dtype=str(img.get_data_dtype()), time_unit=h.get_xyzt_units()[1], minutes=round(T * tr / 60, 2), brain_voxels=int(m.sum()),
        tsnr_median=float(np.median(q)), tsnr_q=[float(np.quantile(q, a)) for a in (.1, .25, .75, .9)], fd=fd.round(4).tolist(), fd_mean=float(fd[1:].mean()), fd_max=float(fd.max()), fd_over_half=int((fd > .5).sum()),
        trans=tr_mm.round(3).tolist(), rot_deg=np.degrees(rot).round(3).tolist(), dvars=dv.round(3).tolist(), gs=gs.round(3).tolist(), first_vs_rest=float(gs[0] - np.median(gs)))
    json.dump(res, open(Path(out) / f"raw_{name}.json", "w")); np.savez_compressed(Path(out) / f"raw_{name}.npz", mean=mean, tsnr=tsnr.astype(np.float32), mask=m)
    print(name, d.shape, res["voxel_mm"], "TR", tr, res["time_unit"], f"tSNR {res['tsnr_median']:.0f} FD mean {res['fd_mean']:.3f} max {res['fd_max']:.2f} first {res['first_vs_rest']:.2f} | {time.time() - t0:.0f}s", flush=True)

def selftest():
    """Move a synthetic head by known amounts and see whether they are recovered."""
    rng = np.random.default_rng(1); g = np.stack(np.meshgrid(*[np.linspace(-1, 1, s) for s in (84, 84, 54)], indexing="ij"))
    head = ((g ** 2).sum(0) < .7) * (900 + 250 * ndi.gaussian_filter(rng.standard_normal((84, 84, 54)), 3) / .02 * .1); head = ndi.gaussian_filter(head, 1.2)
    true = np.zeros((8, 3)); true[1:] = rng.uniform(-.8, .8, (7, 3)); vols = [shrink(ndi.shift(head, s / 2.6, order=3) + rng.normal(0, 8, head.shape)) for s in true]
    got = motion(np.array(vols), [5.2] * 3)[0]; got -= got[0]; err = np.abs(got - true)
    print("true mm\n", true.round(2)[1:4], "\nrecovered mm\n", got.round(2)[1:4], "\nworst error", err.max().round(3), "mm")

if __name__ == "__main__": selftest() if sys.argv[1] == "--selftest" else run(*sys.argv[1:3])
