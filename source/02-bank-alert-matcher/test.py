from run import *
from cases import *
reset()
for c,a in ORDERS: order(c,a)
O=rows("pay_orders"); print(len(O),O[0]); t0=time.time(); ok=0; R=[]
for app,t,x,v,n in CASES:
    i,st=alert(app,t,x); A=rows("bank_alerts"); a=A[-1] if A else {}
    good=a.get("verdict")==v and a.get("order_no")==n and a["_"] if False else (a.get("verdict")==v and a.get("order_no")==n)
    ok+=good; R.append(dict(exec=i,app=app,title=t,sent=x,want=[v,n],got=a,ok=good)); print("OK  " if good else "MISS",st,x[:46],"|",a.get("verdict"),a.get("order_no"),a.get("amount"),a.get("payer"),"|",a.get("why"),"" if good else f"<<{v},{n}",flush=True)
print(ok,"of",len(CASES),round(time.time()-t0),"s"); print([(o["customer"],o["paid"],o["status"]) for o in rows("pay_orders")])
json.dump(dict(cases=R,orders=rows("pay_orders")),open("result.json","w"),indent=1,ensure_ascii=False)
