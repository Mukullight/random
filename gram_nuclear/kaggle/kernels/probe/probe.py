"""Kaggle GPU probe: real model sizes for ~30 steps on synthetic tokens (memory + speed check)."""
import glob, json, os, shutil, subprocess, sys
import numpy as np, torch

code = os.path.dirname(sorted(glob.glob("/kaggle/input/**/gram.py", recursive=True))[0])
n = torch.cuda.device_count()
print("GPUs:", n, [torch.cuda.get_device_name(i) for i in range(n)], "torch", torch.__version__, flush=True)
D = "/kaggle/tmp_probe"
r = np.random.default_rng(0)
for tok in ("neo", "smol"):
    os.makedirs(f"{D}/{tok}", exist_ok=True)
    for name, k in [("core_train", 3_000_000), ("core_val", 300_000), ("nuc_train", 1_000_000),
                    ("nuc_val", 300_000), ("nuc_elicit", 300_000)]:
        r.integers(1, 49000, size=k).astype(np.uint16).tofile(f"{D}/{tok}/{name}.bin")
rc = {}
for m in ("gram", "retrofit"):
    out = f"/kaggle/working/probe_{m}"
    cmd = [sys.executable, "-m", "torch.distributed.run", "--standalone", f"--nproc_per_node={max(n,1)}",
           f"{code}/gram.py", "--method", m, "--data", D, "--out", out, "--probe"]
    rc[m] = subprocess.run(cmd, env=dict(os.environ, OMP_NUM_THREADS="4", TOKENIZERS_PARALLELISM="false")).returncode
    for f in glob.glob(f"{out}/*.pt"):
        os.remove(f)
    print(f"PROBE {m}: exit code {rc[m]}", flush=True)
shutil.rmtree(D, ignore_errors=True)
print("PROBE SUMMARY", json.dumps(rc), flush=True)
sys.exit(max(rc.values()))
