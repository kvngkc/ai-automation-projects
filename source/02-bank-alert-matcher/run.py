from lib import *
login(); ids=json.load(open("ids.json"))
T=lambda:{t["name"]:t for t in call("GET","/rest/data-tables-global")["data"]["data"]}
def rows(n): t=T()[n]; return call("GET",f"/rest/projects/{t['projectId']}/data-tables/{t['id']}/rows?take=250")["data"]["data"]
def runwf(f,trig):
    w=call("GET",f"/rest/workflows/{ids[f]}")["data"]; return call("POST",f"/rest/workflows/{ids[f]}/run",{"workflowData":w,"triggerToStartFrom":{"name":trig}})["data"]["executionId"]
def wait(f,fn):
    n=lambda:call("GET",'/rest/executions?limit=1&filter='+urllib.request.quote(json.dumps({"workflowId":ids[f]})))["data"]["results"]
    old=n(); old=int(old[0]["id"]) if old else 0; fn()
    while True:
        time.sleep(.25); x=n()
        if x and int(x[0]["id"])>old and x[0]["status"] not in("running","new","waiting"): return x[0]["id"],x[0]["status"]
def reset():
    for n in("bank_alerts","pay_orders"):
        t=T().get(n)
        if t: call("DELETE",f"/rest/projects/{t['projectId']}/data-tables/{t['id']}")
    runwf("0-set-up","Press this once"); time.sleep(2)
def order(c,a):
    bd="xxBOUNDxx"; b="".join(f'--{bd}\r\nContent-Disposition: form-data; name="field-{i}"\r\n\r\n{v}\r\n' for i,v in enumerate((c,a)))+f"--{bd}--\r\n"
    return wait("1-add-order",lambda:call("POST","/form/pay-order",b,{"content-type":f"multipart/form-data; boundary={bd}"}))
def alert(app,title,text): return wait("2-match",lambda:call("POST","/webhook/bank-alert",f"{app}|||{title}|||{text}",{"Authorization":os.environ["WEBHOOK_KEY"],"content-type":"text/plain"}))
