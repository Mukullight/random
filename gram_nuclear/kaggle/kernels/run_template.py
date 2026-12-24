"""Kaggle GPU kernel entry point for one GRAM experiment (generated per method)."""
import glob
import os
import subprocess
import sys

import torch

METHOD = "__METHOD__"


def find(name):
    hits = sorted(glob.glob(f"/kaggle/input/**/{name}", recursive=True))
    if not hits:
        sys.exit(f"{name} not found; /kaggle/input has {os.listdir('/kaggle/input')}")
    return os.path.dirname(hits[0])


code, data = find("gram.py"), find("meta.json")
n = torch.cuda.device_count()
print("GPUs:", n, [torch.cuda.get_device_name(i) for i in range(n)], "| code", code, "| data", data, flush=True)
cmd = [sys.executable, "-m", "torch.distributed.run", "--standalone", f"--nproc_per_node={max(n, 1)}",
       os.path.join(code, "gram.py"), "--method", METHOD, "--data", data, "--out", "/kaggle/working"]
env = dict(os.environ, OMP_NUM_THREADS="4", TOKENIZERS_PARALLELISM="false")
sys.exit(subprocess.run(cmd, env=env).returncode)
