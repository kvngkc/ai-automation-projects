from lib import *
import subprocess,os
url=sys.argv[1] if len(sys.argv)>1 else "http://127.0.0.1:8088/v1/chat/completions"
subprocess.run(["python3","build.py",url,"qwen","test","com.demobank.app"],check=True)
subprocess.run(["python3","build.py","https://generativelanguage.googleapis.com/v1beta/openai/chat/completions","gemini-3.8-flash","real"],check=True)
login(); C={c["name"]:c["id"] for c in call("GET","/rest/credentials")["data"]}
ids=json.load(open("ids.json")) if os.path.exists("ids.json") else {}
for f in("0-set-up","1-add-order","2-match","3-summary"):
    w=json.load(open(f"test/{f}.json"))
    for n in w["nodes"]:
        k="Phone key" if n["type"].endswith(".webhook") else "AI key" if n["type"].endswith(".httpRequest") else None
        if k: n["credentials"]={"httpHeaderAuth":{"id":C[k],"name":k}}
    if f in ids:
        cur=call("GET",f"/rest/workflows/{ids[f]}")["data"]; x=call("PATCH",f"/rest/workflows/{ids[f]}",{"nodes":w["nodes"],"connections":w["connections"],"settings":w["settings"],"versionId":cur["versionId"]})["data"]
    else: x=call("POST","/rest/workflows",w)["data"]; ids[f]=x["id"]
    if f[0] in "12": call("POST",f"/rest/workflows/{ids[f]}/activate",{"versionId":x["versionId"]})
json.dump(ids,open("ids.json","w"))
