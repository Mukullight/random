import socket, subprocess
import torch
print("GPUs:", torch.cuda.device_count(), [torch.cuda.get_device_name(i) for i in range(torch.cuda.device_count())], "torch", torch.__version__, flush=True)
for host in ("huggingface.co", "github.com", "pypi.org"):
    try:
        print("DNS", host, socket.gethostbyname(host), flush=True)
    except Exception as e:
        print("DNS", host, "FAILED", e, flush=True)
print(subprocess.run(["nvidia-smi", "-L"], capture_output=True, text=True).stdout or "no nvidia-smi output", flush=True)
