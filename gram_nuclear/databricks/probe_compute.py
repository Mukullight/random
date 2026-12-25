"""Measure what Databricks Free Edition serverless compute can do for GRAM training.

Prints (and writes to the volume) CPU / memory / disk, which hosts are
reachable, whether PyTorch is available or installable, and training
throughput of the GRAM model at a few sizes. Arguments: the folder holding
gram.py, and the volume folder for the JSON report.
"""
import json
import os
import platform
import shutil
import socket
import subprocess
import sys
import time
import urllib.request

code_dir, out_dir = sys.argv[1], sys.argv[2]
R = {"t0": time.time()}


def say(k, v):
    R[k] = v
    print(f"{k}: {v}", flush=True)


say("python", sys.version.split()[0])
say("platform", platform.platform())
say("cpu_count", os.cpu_count())
say("affinity", len(os.sched_getaffinity(0)))
try:
    say("cpu_model", next(l.split(":", 1)[1].strip() for l in open("/proc/cpuinfo") if l.startswith("model name")))
except Exception as e:
    say("cpu_model", repr(e))
mem = {l.split(":")[0]: l.split(":")[1].strip() for l in open("/proc/meminfo")}
say("mem_total", mem.get("MemTotal"))
say("mem_available", mem.get("MemAvailable"))
for p in ["/tmp", "/local_disk0", os.getcwd(), out_dir]:
    try:
        u = shutil.disk_usage(p)
        say(f"disk {p}", f"{u.free / 2**30:.1f} GiB free of {u.total / 2**30:.1f}")
    except Exception as e:
        say(f"disk {p}", repr(e))

net = {}
for host, url in [("pypi.org", "https://pypi.org/simple/torch/"),
                  ("download.pytorch.org", "https://download.pytorch.org/whl/cpu/torch/"),
                  ("huggingface.co", "https://huggingface.co/api/models/EleutherAI/gpt-neo-125M"),
                  ("github.com", "https://github.com"),
                  ("raw.githubusercontent.com", "https://raw.githubusercontent.com/python/cpython/main/README.rst")]:
    try:
        socket.getaddrinfo(host, 443)
        with urllib.request.urlopen(url, timeout=15) as r:
            net[host] = f"ok {r.status}"
    except Exception as e:
        net[host] = f"FAILED {type(e).__name__}: {str(e)[:80]}"
say("net", net)

try:
    import torch
    say("torch", f"preinstalled {torch.__version__}")
except ImportError:
    target = "/local_disk0/pydeps" if os.path.isdir("/local_disk0") else "/tmp/pydeps"
    t = time.time()
    rc = subprocess.run([sys.executable, "-m", "pip", "install", "-q", "--target", target, "torch",
                         "--index-url", "https://download.pytorch.org/whl/cpu"], capture_output=True, text=True)
    if rc.returncode:
        rc = subprocess.run([sys.executable, "-m", "pip", "install", "-q", "--target", target, "torch"],
                            capture_output=True, text=True)
    say("pip_torch", f"rc={rc.returncode} in {time.time() - t:.0f}s {rc.stderr[-300:]}")
    sys.path.insert(0, target)
    import torch
    say("torch", f"installed {torch.__version__}")
for mod in ["transformers", "tokenizers", "datasets", "pyarrow"]:
    try:
        m = __import__(mod)
        R.setdefault("libs", {})[mod] = getattr(m, "__version__", "?")
    except ImportError:
        R.setdefault("libs", {})[mod] = None
say("libs", R["libs"])

torch.set_num_threads(os.cpu_count())
say("torch_threads", torch.get_num_threads())
a = torch.randn(2048, 2048)
b = torch.randn(2048, 2048)
a @ b
t = time.time()
for _ in range(10):
    a @ b
say("matmul_gflops_fp32", round(10 * 2 * 2048 ** 3 / (time.time() - t) / 1e9, 1))
try:
    ab, bb = a.bfloat16(), b.bfloat16()
    ab @ bb
    t = time.time()
    for _ in range(10):
        ab @ bb
    say("matmul_gflops_bf16", round(10 * 2 * 2048 ** 3 / (time.time() - t) / 1e9, 1))
except Exception as e:
    say("matmul_gflops_bf16", repr(e))

sys.path.insert(0, code_dir)
import gram  # noqa: E402

sizes = {
    "orig_d512_L8_v50k_s1024": dict(vocab=50304, d=512, layers=8, heads=8, mlp=2048, aux=192, seq=1024, micro=2),
    "mid_d384_L6_v8k_s512": dict(vocab=8192, d=384, layers=6, heads=6, mlp=1536, aux=128, seq=512, micro=8),
    "small_d256_L4_v8k_s256": dict(vocab=8192, d=256, layers=4, heads=4, mlp=1024, aux=96, seq=256, micro=16),
}
bench = {}
for name, c in sizes.items():
    try:
        m = gram.GPT(c, with_aux=True)
        n = sum(p.numel() for p in m.parameters())
        opt = torch.optim.AdamW(m.parameters(), lr=1e-3)
        x = torch.randint(0, c["vocab"], (c["micro"], c["seq"] + 1))
        times = []
        for i in range(4):
            t = time.time()
            loss = gram.lm_loss(m, x)
            loss.backward()
            opt.step()
            opt.zero_grad(set_to_none=True)
            times.append(time.time() - t)
        dt = sum(times[1:]) / 3
        bench[name] = {"params_m": round(n / 1e6, 1), "tok_per_s": round(c["micro"] * c["seq"] / dt),
                       "step_s": round(dt, 2)}
    except Exception as e:
        bench[name] = repr(e)[:200]
    print(name, bench[name], flush=True)
say("bench", bench)
say("elapsed_s", round(time.time() - R["t0"]))
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "probe.json"), "w") as f:
    json.dump(R, f, indent=1)
print("PROBE DONE", flush=True)
