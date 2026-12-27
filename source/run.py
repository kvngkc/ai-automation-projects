"""Loads the workflows into a local n8n and sends test cases to them.
Needs n8n on :5678 with two header credentials called "Phone key" and "AI key".
Set N8N_EMAIL, N8N_PASSWORD and WEBHOOK_KEY (the value of "Phone key") first."""
from lib import *
import os, subprocess, tempfile
AI = "http://127.0.0.1:8088/v1/chat/completions"
def load(url=AI, only=None):
    login(); d = tempfile.mkdtemp(); subprocess.run([sys.executable, "build.py", d, url, "qwen"], check=True, stdout=subprocess.DEVNULL)
    C = {c["name"]: c["id"] for c in call("GET", "/rest/credentials")["data"]}
    ids = json.load(open("ids.json")) if os.path.exists("ids.json") else {}
    for s in sorted(os.listdir(d)):
        if only and not s.startswith(only): continue
        w = json.load(open(f"{d}/{s}/workflow.json"))
        for n in w["nodes"]:
            k = "Phone key" if n["type"].endswith(".webhook") else "AI key" if "genericAuthType" in n["parameters"] else None
            if k: n["credentials"] = {"httpHeaderAuth": {"id": C[k], "name": k}}
        if s in ids:
            v = call("GET", f"/rest/workflows/{ids[s]}")["data"]["versionId"]
            x = call("PATCH", f"/rest/workflows/{ids[s]}", {"nodes": w["nodes"], "connections": w["connections"], "settings": w["settings"], "versionId": v})["data"]
        else:
            x = call("POST", "/rest/workflows", w)["data"]; ids[s] = x["id"]
            call("POST", f"/rest/workflows/{ids[s]}/run", {"workflowData": x, "triggerToStartFrom": {"name": "Press this once"}}); time.sleep(1.5)
        call("POST", f"/rest/workflows/{ids[s]}/activate", {"versionId": x["versionId"]})
        json.dump(ids, open("ids.json", "w"))
KEY = {"Authorization": os.environ["WEBHOOK_KEY"]}
def send(slug, body): return call("POST", f"/webhook/{slug}", body, KEY)
def tables(): return {t["name"]: t for t in call("GET", "/rest/data-tables-global")["data"]["data"]}
def rows(n): t = tables()[n]; return call("GET", f"/rest/projects/{t['projectId']}/data-tables/{t['id']}/rows?take=250")["data"]["data"]
