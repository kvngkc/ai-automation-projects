from lib import *
import chats,re,itertools
which=sys.argv[1]; S=getattr(chats,which); login()
ids=json.load(open("ids.json"))
tabs={t["name"]:t for t in call("GET","/rest/data-tables-global")["data"]["data"]}
def rows(n):
    t=tabs[n]; r=call("GET",f"/rest/projects/{t['projectId']}/data-tables/{t['id']}/rows?take=250"); return r["data"]["data"]
def send(chat,text,app="com.whatsapp.w4b"):
    n=lambda:call("GET",'/rest/executions?limit=1&filter='+urllib.request.quote(json.dumps({"workflowId":ids["1-catch"]})))["data"]["results"]
    old=n(); old=int(old[0]["id"]) if old else 0
    call("POST","/webhook/whatsapp",f"{app}|||{chat}|||{text}",{"Authorization":os.environ["WEBHOOK_KEY"],"content-type":"text/plain"})
    while True:
        time.sleep(.3); x=n()
        if x and int(x[0]["id"])>old and x[0]["status"] not in("running","new","waiting"): return x[0]["status"]
if __name__=="__main__":
    log=[];t0=time.time()
    for chat,ms,*_ in S:
        for m in ms: t=time.time(); st=send(chat,m); log.append((chat,m,st,round(time.time()-t,1)))
    got={r["chat"]:r for r in rows("wa_orders")}; ok=[0,0,0]; out=[]
    for chat,ms,kind,items,to in S:
        g=got.get(chat,{}); parts=[p.split(" x ",1) for p in (g.get("items")or"").split(", ") if " x " in p]
        k=g.get("kind")==kind
        it=(not parts) if not items else all(any(re.search(w,n.lower()) for _,n in parts) and (q is None or sum(int(c) for c,n in parts if re.search(w,n.lower()))==q) for w,q in items.items())
        p=(not g.get("deliver_to")) if not to else bool(re.search(to,(g.get("deliver_to")or"").lower()))
        ok=[a+b for a,b in zip(ok,(k,it,p))]
        print("OK " if k and it and p else "MISS",chat,"|",g.get("kind"),"|",g.get("items"),"|",g.get("deliver_to"),"|",g.get("next_step"),"|",g.get("check"), "" if k and it and p else f"<< want {kind} {items} {to}")
        out.append(dict(chat=chat,messages=ms,expected=[kind,items,to],got=g,kind_ok=k,items_ok=it,place_ok=p))
    print("kind,items,place",ok,"of",len(S),"messages",len(log),"secs",round(time.time()-t0)); print([l for l in log if l[2]!="success"])
    json.dump(dict(log=log,results=out),open(f"result-{which}.json","w"),indent=1,ensure_ascii=False)
