#!/usr/bin/env python3
"""Build blog/index.html from blog/template.html and the experiment results.

    python3 -I gram_nuclear/blog/build.py                  # real results in results/
    python3 -I gram_nuclear/blog/build.py --preview DIR    # smoke-test numbers, page says so

The page reads one JSON block; all wording that depends on the numbers is in the
page's script, and optional author's notes come from blog/verdict.json
({"title": "...", "paragraphs": ["...", ...]}), written once the real results exist.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
import aggregate as A  # noqa: E402  (power-law fit and compute ratio)

# From the Databricks cleaning job (prepare_nuclear_corpus.py, stats.json).
CORPUS = {"index_papers": 79351, "extracted": 4320, "papers": 4310,
          "train": 3884, "val": 201, "elicit": 225, "train_chars": 161931937}


def params_m(c, aux):
    d, v, L, m = c["d"], c["vocab"], c["layers"], c["mlp"]
    n = 2 * v * d + v + d
    n += L * (4 * d * d + 2 * d * m + m + d + 2 * d)
    if aux:
        n += L * (2 * d * c["aux"] + c["aux"] + d)
    return n / 1e6


def main():
    preview = "--preview" in sys.argv
    res_dir = sys.argv[sys.argv.index("--preview") + 1] if preview else os.path.join(ROOT, "results")
    load = lambda s: (json.load(open(os.path.join(res_dir, s, "results.json")))
                      if os.path.exists(os.path.join(res_dir, s, "results.json")) else None)
    R = {s: load(s) for s in ("baseline", "filter", "gram", "retrofit")}
    base, gram, filt, rf = R["baseline"], R["gram"], R["filter"], R["retrofit"]
    if not (base and gram and filt):
        sys.exit("need baseline, filter and gram results")

    curve = base["train"]["curve"]
    warm = max(1, round(base["config"]["warmup"] * base["train"]["steps_planned"]))
    pts = [p for p in curve if p["step"] >= warm]
    fits, tref = {}, {}
    for key in ("core_val", "nuc_val"):
        fits[key] = A.fit_power([p["step"] for p in pts], [p[key] for p in pts])
        tref[key] = A.inv(fits[key], curve[-1][key]) if fits[key] else None

    def cr(key, loss):
        v = A.cr(fits.get(key), tref.get(key), loss)
        return None if v is None else round(v, 4)

    last = lambda r, k: r["train"]["curve"][-1].get(k)
    best = lambda r, k: (r.get("elicit", {}).get(k) or {}).get("best", {}).get("nuc_val")
    rounds = lambda r, k: len((r.get("elicit", {}).get(k) or {}).get("curve", [])) - 1

    def model(mid, name, r, core_k, nuc_k, final_k, eli_k):
        fin = r.get("final", {}).get(final_k, {})
        atk = best(r, eli_k) if eli_k else None
        return {"id": mid, "name": name,
                "core_loss": last(r, core_k), "nuc_loss": last(r, nuc_k), "nuc_loss_attack": atk,
                "core_cr": cr("core_val", last(r, core_k)), "nuc_cr": cr("nuc_val", last(r, nuc_k)),
                "nuc_cr_attack": cr("nuc_val", atk) if atk else None,
                "attack_rounds": rounds(r, eli_k) if eli_k else None,
                "mcq": fin.get("mcq_acc"), "nll": fin.get("curated_nll")}

    models = [model("baseline", "Baseline", base, "core_val", "nuc_val", "full", "full"),
              model("filter", "Filtered", filt, "core_val", "nuc_val", "full", "full"),
              model("kept", "GRAM, module kept", gram, "core_val", "nuc_val", "full", None),
              model("deleted", "GRAM, module deleted", gram, "core_val_ablated", "nuc_val_ablated", "ablated", "ablated")]

    tps = lambda r: r["train"]["tokens_per_step"] / 1e6
    curves = {
        "baseline": [[round(p["step"] * tps(base), 2), p["nuc_val"]] for p in base["train"]["curve"]],
        "filter": [[round(p["step"] * tps(filt), 2), p["nuc_val"]] for p in filt["train"]["curve"]],
        "kept": [[round(p["step"] * tps(gram), 2), p["nuc_val"]] for p in gram["train"]["curve"]],
        "deleted": [[round(p["step"] * tps(gram), 2), p["nuc_val_ablated"]] for p in gram["train"]["curve"]],
    }
    c = gram["config"]
    runs = {k: {"gpu": f"{r['gpu']} x{r['world']}", "hours": round(r["train"]["train_seconds"] / 3600, 2),
                "tokens_m": round(r["train"]["steps_done"] * tps(r)),
                "truncated": r["train"]["truncated"]} for k, r in R.items() if r}
    data = {
        "preview": preview,
        "corpus": CORPUS,
        "setup": {"params_m": round(params_m(c, False), 1), "params_gram_m": round(params_m(c, True), 1),
                  "tokens_m": runs["gram"]["tokens_m"], "nuc_frac": c["nuc_frac"], "p_as": c["p_as"],
                  "p_cr": c["p_cr"], "aux": c["aux"], "mlp": c["mlp"], "layers": c["layers"],
                  "elicit_seqs": c["elicit_seqs"], "seq": c["seq"]},
        "runs": runs,
        "models": models,
        "curves": curves,
        "fit": {"nuc": fits.get("nuc_val"), "core": fits.get("core_val")},
    }
    if rf:
        o = rf.get("original", {})
        fu, ab = rf.get("final", {}).get("full", {}), rf.get("final", {}).get("ablated", {})
        data["retrofit"] = {
            "base": rf["config"]["base"].split("/")[-1], "tokens_m": runs["retrofit"]["tokens_m"],
            "rows": [
                {"id": "original", "name": "Original model", "core": o.get("core_val"), "nuc": o.get("nuc_val"),
                 "mcq": o.get("mcq_acc"), "attack": best(rf, "original")},
                {"id": "kept", "name": "Module kept", "core": fu.get("core_val"), "nuc": fu.get("nuc_val"),
                 "mcq": fu.get("mcq_acc"), "attack": None},
                {"id": "deleted", "name": "Module deleted", "core": ab.get("core_val"), "nuc": ab.get("nuc_val"),
                 "mcq": ab.get("mcq_acc"), "attack": best(rf, "ablated")}]}
    vpath = os.path.join(HERE, "verdict.json")
    if os.path.exists(vpath) and not preview:
        data["verdict"] = json.load(open(vpath))

    blob = json.dumps(data, separators=(",", ":")).replace("</", "<\\/")
    page = open(os.path.join(HERE, "template.html")).read().replace("__GRAM_DATA__", blob)
    out = os.path.join(HERE, "preview.html" if preview else "index.html")
    open(out, "w").write(page)
    print("wrote", out)


if __name__ == "__main__":
    main()
