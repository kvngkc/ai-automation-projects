import sys; sys.argv=["x","DEV"]
from run import *
import subprocess
R=[]
def check(n,ok,info=""): R.append((n,bool(ok),str(info)));print("PASS" if ok else "FAIL",n,info)
M=lambda c=None:[r for r in rows("wa_messages") if c in(None,r["chat"])]
O=lambda c:[r for r in rows("wa_orders") if r["chat"]==c]
try: 
    urllib.request.build_opener(urllib.request.ProxyHandler({})).open(urllib.request.Request(B+"/webhook/whatsapp",data=b"com.whatsapp.w4b|||X|||hi"));check("wrong key refused",0)
except urllib.error.HTTPError as e: check("wrong key refused",e.code==403,e.code)
n=len(M())
send("Friend","hey","com.instagram.android"); send("Family @ Lagos","food is ready"); send("WhatsApp Business","Checking for new messages"); send("Ada","3 new messages")
check("other apps, groups and WhatsApp notices dropped",len(M())==n)
time.sleep(120-time.time()%120+1 if time.time()%120>95 else 0)
send("Repeat Test","I want one blue cap"); send("Repeat Test","I want one blue cap")
check("same notification twice kept once",len(M("Repeat Test"))==1,O("Repeat Test")[0]["items"])
# AI off
subprocess.run(["python3","push.py","http://127.0.0.1:9/none"]); 
s=send("Ai Down Test","I want 2 red caps"); o=O("Ai Down Test")
check("AI off: message kept and flagged",o and "could not read" in o[0]["check"] and "red caps" in o[0]["last_text"],o and o[0]["next_step"])
subprocess.run(["python3","push.py"])
# report run
w=call("GET",f"/rest/workflows/{ids_['2-report']}")["data"] if (ids_:=json.load(open("ids.json"))) else 0
def report():
    i=call("POST",f"/rest/workflows/{w['id']}/run",{"workflowData":w,"triggerToStartFrom":{"name":"Every day at 7:00"}})["data"]["executionId"]
    for _ in range(40):
        time.sleep(.5); e=call("GET",f"/rest/executions/{i}")["data"]
        if e["status"] in("success","error"): break
    f=json.loads(e["data"]); 
    def un(x,seen=0):
        if isinstance(x,str) and x.isdigit(): return un2(f[int(x)])
        return x
    def un2(v):
        if isinstance(v,dict): return {k:un(a) for k,a in v.items()}
        if isinstance(v,list): return [un(a) for a in v]
        return v
    d=un2(f[0]); return d["resultData"]["runData"]["Write the report"][0]["data"]["main"][0][0]["json"]
r=report(); print(r["subject"]); json.dump(r,open("report.json","w"),indent=1,ensure_ascii=False)
check("report lists waiting customers",any(x["chat"]=="Repeat Test" for g in r["groups"] for x in g["rows"]),r["subject"])
# close via form
import urllib.parse
bd="xxBOUNDxx"
def form(c,what):
    b="".join(f'--{bd}\r\nContent-Disposition: form-data; name="field-{i}"\r\n\r\n{v}\r\n' for i,v in enumerate((c,what)))+f"--{bd}--\r\n"
    return call("POST","/form/order-done",b,{"content-type":f"multipart/form-data; boundary={bd}"})
form("Repeat Test","I replied, still talking");time.sleep(2)
check("answered customer leaves the report",O("Repeat Test")[0]["status"]=="replied" and O("Repeat Test")[0]["open"])
send("Repeat Test","Abeg make it 3"); o=O("Repeat Test")[0]
check("new message brings them back",o["status"]=="waiting",o["items"])
form("Repeat Test","Finished, close it");time.sleep(2)
check("closed order and messages",not O("Repeat Test")[0]["open"] and not any(m["open"] for m in M("Repeat Test")))
send("Repeat Test","Do you have green bag?"); o=O("Repeat Test")
check("later message starts a fresh order",len(o)==2 and "cap" not in o[-1]["items"],[x["items"] for x in o])
json.dump(R,open("break.json","w"),indent=1)
