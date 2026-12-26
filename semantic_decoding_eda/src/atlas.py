"""Link every column of the response files to a place on the flattened cortex, and to named regions.

Uses the surfaces, voxel masks and hand-drawn regions published in the companion dataset ds003020.
usage: atlas.py <ds003020_maps> <out_dir> <subject>
"""
import json, sys
import xml.etree.ElementTree as ET
from pathlib import Path
import nibabel as nib, numpy as np
from matplotlib.path import Path as MPath
from scipy.spatial import cKDTree
from svgelements import SVG, Path as SPath

INK = "{http://www.inkscape.org/namespaces/inkscape}label"
SVGN = "{http://www.w3.org/2000/svg}"
WANT = ["AC", "Broca", "sPMv", "M1M", "S1M", "M1H", "S1H", "FEF", "IPS", "EBA", "FFA", "OFA", "PPA", "RSC", "TOS", "OPA", "hMT", "MT+", "LO", "V1", "V2", "V3", "V4", "pSTS"]
W = 1100  # pixels across the flat map

def surface(d, name, hemi):
    p = d / "surfaces" / f"{name}_{hemi}"
    if p.with_suffix(".gii").exists():
        g = nib.load(p.with_suffix(".gii")); return g.darrays[0].data.astype(float), g.darrays[1].data.astype(int)
    z = np.load(p.with_suffix(".npz")); return z["pts"].astype(float), z["polys"].astype(int)

def roi_paths(svg_file):
    root = ET.parse(svg_file).getroot()
    shapes = next(g for g in root.iter(SVGN + "g") if g.get("id") == "rois_shapes")
    out = {}
    for g in shapes:
        name = g.get(INK)
        if name not in WANT: continue
        polys = []
        doc = ET.Element(SVGN + "svg", {"width": root.get("width"), "height": root.get("height")}); doc.append(g)
        import io
        for el in SVG.parse(io.BytesIO(ET.tostring(doc))).elements():
            if isinstance(el, SPath) and len(el) > 2:
                el.reify()
                for sub in el.as_subpaths():
                    sp = SPath(sub); pts = [sp.point(t) for t in np.linspace(0, 1, 160)] if len(sp) > 1 else []
                    if len(pts) > 10: polys.append(np.array([[p.x, p.y] for p in pts]))
        if polys: out[name] = polys
    return out, float(root.get("width")), float(root.get("height"))

def main(maps, out, subj):
    d = Path(maps) / subj; tdir = d / "transforms" / f"{subj}_auto"
    mask = np.asarray(nib.load(tdir / "mask_thick.nii.gz").dataobj).T > 0          # (z, y, x), the order pycortex uses
    column = np.full(mask.shape, -1); column[mask] = np.arange(mask.sum())
    coord = np.array(json.load(open(tdir / "matrices.xfm"))["coord"])
    flat, vox, polys, off = [], [], [], 0
    for h in ("lh", "rh"):
        f, tri = surface(d, "flat", h); mid = (surface(d, "pia", h)[0] + surface(d, "wm", h)[0]) / 2
        f = f[:, :2].copy(); used = np.unique(tri)
        f[:, 0] -= f[used, 0].max() if h == "lh" else f[used, 0].min()
        v = np.rint(mid @ coord[:3, :3].T + coord[:3, 3]).astype(int)
        ok = ((v >= 0) & (v < np.array(mask.shape)[::-1])).all(1)
        c = np.full(len(v), -1); c[ok] = column[v[ok, 2], v[ok, 1], v[ok, 0]]
        inflat = np.zeros(len(v), bool); inflat[used] = True
        flat.append(f); vox.append(np.where(inflat, c, -2)); polys.append(tri + off); off += len(f)
    curv = np.load(d / "surface-info/curvature.npz"); curv = np.concatenate([curv["left"], curv["right"]])
    F, V, T = np.concatenate(flat), np.concatenate(vox), np.concatenate(polys)
    keep = V > -2
    lo, hi = F[keep].min(0), F[keep].max(0); N = (F - lo) / (hi - lo); N[:, 1] = 1 - N[:, 1]          # y runs downward, as in the SVG
    H = round(W * (hi[1] - lo[1]) / (hi[0] - lo[0]))
    # paint: nearest flat vertex for each pixel, blank where the pixel is far from any vertex
    yy, xx = np.mgrid[:H, :W]; px = np.c_[(xx.ravel() + .5), (yy.ravel() + .5)]
    idx = np.flatnonzero(keep); tree = cKDTree(N[idx] * [W, H]); dist, near = tree.query(px, workers=4)
    vert = np.where(dist < 2.5, idx[near], -1).reshape(H, W)
    pix = np.where(vert >= 0, V[np.maximum(vert, 0)], -2)
    curvpix = np.where(vert >= 0, curv[np.maximum(vert, 0)], np.nan)
    rois, sw, sh = roi_paths(d / "overlays.svg")
    members, outlines = {}, {}
    for name, ps in rois.items():
        name = {"MT+": "hMT", "OPA": "TOS"}.get(name, name)
        inside = np.zeros(len(N), bool); lines = []
        for p in ps:
            q = p / [sw, sh]; inside |= MPath(q).contains_points(N); lines.append((q * [W, H]).round(1).tolist())
        m = np.unique(V[inside & keep]); members[name] = m[m >= 0].tolist(); outlines[name] = lines
    onmap = np.unique(V[V >= 0])
    print(subj, "mask voxels", mask.sum(), "| vertices landing outside the mask", f"{(V[keep] == -1).mean():.2%}", "| map", W, "x", H, "| svg aspect", round(sw / sh, 3), "map aspect", round(W / H, 3))
    print("  voxels per region:", {k: len(v) for k, v in members.items()}, "| voxels on the map:", len(onmap))
    np.savez_compressed(Path(out) / f"atlas_{subj}.npz", pix=pix, curv=curvpix, mask=mask, onmap=onmap)
    json.dump(dict(members=members, outlines=outlines, W=W, H=H), open(Path(out) / f"atlas_{subj}.json", "w"))

if __name__ == "__main__": main(*sys.argv[1:4])
