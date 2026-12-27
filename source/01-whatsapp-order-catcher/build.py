import json,uuid,sys
R=lambda f:open(f).read()
def node(name,t,v,pos,p,**k):
    return dict(id=str(uuid.uuid5(uuid.NAMESPACE_DNS,name)),name=name,type="n8n-nodes-base."+t,typeVersion=v,position=pos,parameters=p,**k)
def tbl(n): return {"__rl":True,"mode":"name","value":n}
def cols(c): return {"mappingMode":"defineBelow","value":c,"matchingColumns":[],"schema":[{"id":k,"displayName":k,"required":False,"defaultMatch":False,"display":True,"type":("boolean" if k in("media","open") else "string"),"canBeUsedToMatch":True} for k in c]}
def filt(*c,all=True): return {"matchType":"allConditions","filters":{"conditions":[{"keyName":k,"condition":op,**({"keyValue":v} if v is not None else {})} for k,op,v in c]}}
def wf(name,nodes,chain):
    con={}
    for a,b in chain: con.setdefault(a,{"main":[[]]})["main"][0].append({"node":b,"type":"main","index":0})
    return dict(name=name,nodes=nodes,connections=con,settings={"executionOrder":"v1","timezone":"Africa/Lagos"},active=False)
def line(ns): return [(a["name"],b["name"]) for a,b in zip(ns,ns[1:])]
P=lambda i:[i*220,0]
AI_URL,AI_MODEL=sys.argv[1:3]
J=lambda k:"={{ $json.%s }}"%k
MC=["msg_id","chat","text","media","at","open"]; OC=["chat","kind","items","deliver_to","next_step","check","last_text","first_at","last_at","status","open"]
typ=lambda k:"boolean" if k in("media","open") else "string"
mk=lambda i,name,t,c:node(name,"dataTable",1.1,P(i),{"resource":"table","operation":"create","tableName":t,"columns":{"column":[{"name":k,"type":typ(k)} for k in c]},"options":{"createIfNotExists":True}})
s=[node("Press this once","manualTrigger",1,P(0),{}),mk(1,"Make the messages table","wa_messages",MC),mk(2,"Make the orders table","wa_orders",OC)]
s[2]["executeOnce"]=True
c=[
 node("WhatsApp message arrives","webhook",2,P(0),{"httpMethod":"POST","path":"whatsapp","authentication":"headerAuth","responseMode":"onReceived","options":{}},webhookId="whatsapp-in"),
 node("Settings","set",3.4,P(1),{"assignments":{"assignments":[{"id":k,"name":k,"type":"string","value":v} for k,v in(("ai_url",AI_URL),("ai_model",AI_MODEL),("instructions",R("prompt.txt")))]},"options":{}}),
 node("Tidy the message","code",2,P(2),{"jsCode":R("clean.js")}),
 node("Only if it is new","dataTable",1.1,P(3),{"resource":"row","operation":"rowNotExists","dataTableId":tbl("wa_messages"),**filt(("msg_id","eq",J("msg_id")))}),
 node("Save the message","dataTable",1.1,P(4),{"resource":"row","operation":"insert","dataTableId":tbl("wa_messages"),"columns":cols({k:J(k) for k in MC}),"options":{}}),
 node("Get this customer's messages","dataTable",1.1,P(5),{"resource":"row","operation":"get","dataTableId":tbl("wa_messages"),**filt(("chat","eq",J("chat")),("open","isTrue",None)),"returnAll":True}),
 node("Put the chat together","code",2,P(6),{"jsCode":R("ask.js")}),
 node("Ask the AI","httpRequest",4.2,P(7),{"method":"POST","url":"={{ $('Settings').first().json.ai_url }}","authentication":"genericCredentialType","genericAuthType":"httpHeaderAuth","sendBody":True,"specifyBody":"json","jsonBody":"={{ JSON.stringify($json.request) }}","options":{"timeout":90000}},retryOnFail=True,maxTries=3,waitBetweenTries=5000,onError="continueRegularOutput"),
 node("Check the AI's answer","code",2,P(8),{"jsCode":R("check.js")}),
 node("Update the order list","dataTable",1.1,P(9),{"resource":"row","operation":"upsert","dataTableId":tbl("wa_orders"),**filt(("chat","eq",J("chat")),("open","isTrue",None)),"columns":cols({k:J(k) for k in OC}),"options":{}}),
]
r=[
 node("Every day at 7:00","scheduleTrigger",1.2,P(0),{"rule":{"interval":[{"field":"cronExpression","expression":"0 7 * * *"}]}}),
 node("Get the open orders","dataTable",1.1,P(1),{"resource":"row","operation":"get","dataTableId":tbl("wa_orders"),**filt(("open","isTrue",None)),"returnAll":True},alwaysOutputData=True),
 node("Write the report","code",2,P(2),{"jsCode":R("report.js")}),
 node("Email it to me","gmail",2.1,P(3),{"sendTo":"PUT-YOUR-EMAIL-HERE","subject":J("subject"),"message":J("html"),"options":{"appendAttribution":False}},disabled=True),
]
def setrow(i,name,t,f,v):return node(name,"dataTable",1.1,P(i),{"resource":"row","operation":"update","dataTableId":tbl(t),**filt(*f),"columns":cols(v),"options":{}},alwaysOutputData=True)
F="={{ $('I dealt with a customer').first().json.Customer }}"
d=[
 node("I dealt with a customer","formTrigger",2.2,P(0),{"formTitle":"I dealt with a customer","formDescription":"Type the name as it shows in the report.","formFields":{"values":[{"fieldLabel":"Customer","requiredField":True},{"fieldLabel":"What happened","fieldType":"dropdown","fieldOptions":{"values":[{"option":"I replied, still talking"},{"option":"Finished, close it"}]},"requiredField":True}]},"options":{}},webhookId="order-done"),
 setrow(1,"Take them off the report","wa_orders",[("chat","eq",J("Customer")),("open","isTrue",None)],{"status":"replied"}),
 node("Is it finished?","if",2.2,P(2),{"conditions":{"options":{"caseSensitive":True,"leftValue":"","typeValidation":"loose","version":2},"conditions":[{"id":"1","leftValue":"={{ $('I dealt with a customer').first().json['What happened'] }}","rightValue":"Finished","operator":{"type":"string","operation":"startsWith"}}],"combinator":"and"},"options":{}}),
 setrow(3,"Close the order","wa_orders",[("chat","eq",F),("open","isTrue",None)],{"open":False}),
 setrow(4,"Close its messages","wa_messages",[("chat","eq",F),("open","isTrue",None)],{"open":False}),
]
for f,n,ns in(("0-set-up","0. Set up (run once)",s),("1-catch","1. Catch WhatsApp messages",c),("2-report","2. Morning report",r),("3-done","3. I dealt with a customer",d)):
    json.dump(wf(n,ns,line(ns)),open(f"{sys.argv[3]}/{f}.json","w"),indent=1,ensure_ascii=False)
