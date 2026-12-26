"""gram-chat: Databricks App that fronts the GRAM nuclear models.

The page talks to this server; the server starts a serverless GPU job (gpu_chat notebook)
and relays requests to it through files on the Unity Catalog volume:
  <vol>/chat/req/<id>.json   written here, picked up by the GPU worker
  <vol>/chat/resp/<id>.json  written by the worker, read and deleted here
  <vol>/chat/session.json    worker heartbeat
"""
import io
import json
import os
import time
import uuid

from databricks.sdk import WorkspaceClient
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

VOL = os.environ.get("GRAM_VOL", "/Volumes/workspace/default/myvolume/gram_nuclear")
NOTEBOOK = os.environ.get("GRAM_NOTEBOOK", "/Workspace/Shared/gram_chat/gpu_chat")
CHAT = f"{VOL}/chat"
HERE = os.path.dirname(os.path.abspath(__file__))

w = WorkspaceClient()
app = FastAPI()
STATE = {"run_id": None, "submitted": 0.0}


def read_json(path):
    try:
        return json.loads(w.files.download(path).contents.read())
    except Exception:
        return None


def write_json(path, obj):
    w.files.upload(path, io.BytesIO(json.dumps(obj).encode()), overwrite=True)


def run_state():
    if not STATE["run_id"]:
        return None
    try:
        r = w.api_client.do("GET", "/api/2.2/jobs/runs/get", query={"run_id": STATE["run_id"]})
        s = r.get("state", {})
        return {"life": s.get("life_cycle_state"), "result": s.get("result_state"),
                "message": (s.get("state_message") or "")[:300]}
    except Exception as e:
        return {"life": "UNKNOWN", "message": str(e)[:300]}


def session():
    s = read_json(f"{CHAT}/session.json") or {"state": "none"}
    if s.get("state") in ("ready", "loading") and time.time() - s.get("beat", 0) > 60:
        s["state"] = "stale"  # worker died without saying so
    return s


@app.get("/")
def index():
    return FileResponse(os.path.join(HERE, "static", "index.html"))


@app.get("/api/status")
def status():
    s = session()
    r = run_state()
    if s["state"] in ("none", "stopped", "stale") and r and r["life"] in ("PENDING", "QUEUED", "RUNNING", "BLOCKED"):
        s = dict(s, state="starting")  # job accepted, worker not up yet
    return {"session": s, "run": r, "since_submit": round(time.time() - STATE["submitted"]) if STATE["submitted"] else None}


@app.post("/api/start")
def start():
    s = status()
    if s["session"]["state"] in ("ready", "loading", "starting"):
        return {"started": False, "why": "already running", **s}
    try:
        w.files.delete(f"{CHAT}/stop")
    except Exception:
        pass
    spec = {"run_name": "gram-chat-gpu",
            "tasks": [{"task_key": "chat",
                       "notebook_task": {"notebook_path": NOTEBOOK, "source": "WORKSPACE",
                                         "base_parameters": {"vol": VOL, "idle_min": "20", "max_min": "120"}},
                       "environment_key": "gpu", "compute": {"hardware_accelerator": "GPU_1xA10"},
                       "timeout_seconds": 3 * 3600}],
            "environments": [{"environment_key": "gpu", "spec": {"base_environment": "databricks_ai_v6"}}]}
    try:
        r = w.api_client.do("POST", "/api/2.2/jobs/runs/submit", body=spec)
    except Exception as e:
        raise HTTPException(502, f"Databricks refused the GPU job: {str(e)[:400]}")
    STATE.update(run_id=r["run_id"], submitted=time.time())
    return {"started": True, "run_id": r["run_id"]}


@app.post("/api/stop")
def stop():
    write_json(f"{CHAT}/stop", {"t": time.time()})
    return {"ok": True}


class Ask(BaseModel):
    mode: str = "generate"          # generate | score
    prompt: str = ""
    text: str = ""
    models: list[str] = []
    tokens: int = 80
    temperature: float = 0.8
    top_k: int = 40
    seed: int = 0
    stops: list[str] = []


@app.post("/api/ask")
def ask(a: Ask):
    if session()["state"] != "ready":
        raise HTTPException(409, "The GPU worker is not ready. Start it first.")
    rid = uuid.uuid4().hex[:12]
    write_json(f"{CHAT}/req/{rid}.json", {"id": rid, **a.model_dump()})
    t0 = time.time()
    while time.time() - t0 < 150:
        r = read_json(f"{CHAT}/resp/{rid}.json")
        if r:
            try:
                w.files.delete(f"{CHAT}/resp/{rid}.json")
            except Exception:
                pass
            r["round_trip"] = round(time.time() - t0, 2)
            return r
        time.sleep(0.4)
    raise HTTPException(504, "No answer from the GPU worker within 150 s.")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=int(os.environ.get("DATABRICKS_APP_PORT", "8000")))
