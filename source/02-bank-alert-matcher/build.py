import json,uuid,sys
R=lambda f:open(f).read()
def node(name,t,v,pos,p,**k): return dict(id=str(uuid.uuid5(uuid.NAMESPACE_DNS,"pay"+name)),name=name,type="n8n-nodes-base."+t,typeVersion=v,position=pos,parameters=p,**k)
tbl=lambda n:{"__rl":True,"mode":"name","value":n}
T={"amount":"number","paid":"number","order_no":"number"}
typ=lambda k:T.get(k,"string")
cols=lambda c:{"mappingMode":"defineBelow","value":c,"matchingColumns":[],"schema":[{"id":k,"displayName":k,"required":False,"defaultMatch":False,"display":True,"type":typ(k),"canBeUsedToMatch":True} for k in c]}
filt=lambda *c:{"matchType":"allConditions","filters":{"conditions":[{"keyName":k,"condition":op,"keyValue":v} for k,op,v in c]}}
def wf(name,nodes):
    con={a["name"]:{"main":[[{"node":b["name"],"type":"main","index":0}]]} for a,b in zip(nodes,nodes[1:])}
    return dict(name=name,nodes=nodes,connections=con,settings={"executionOrder":"v1","timezone":"Africa/Lagos"},active=False)
P=lambda i:[i*220,0]; J=lambda k:"={{ $json.%s }}"%k
url,model,out=sys.argv[1:4]; apps=sys.argv[4] if len(sys.argv)>4 else "PUT-YOUR-BANK-APP-PACKAGE-HERE"
AC=["alert_id","at","app","text","amount","payer","verdict","why","order_no","customer"]; OC=["order_no","customer","amount","paid","status"]
mk=lambda i,name,t,c:node(name,"dataTable",1.1,P(i),{"resource":"table","operation":"create","tableName":t,"columns":{"column":[{"name":k,"type":typ(k)} for k in c]},"options":{"createIfNotExists":True}},executeOnce=True)
get=lambda i,name,t,**k:node(name,"dataTable",1.1,P(i),{"resource":"row","operation":"get","dataTableId":tbl(t),"filters":{"conditions":[]},"returnAll":True},alwaysOutputData=True,executeOnce=True,**k)
row=lambda i,name,op,t,c,f=None:node(name,"dataTable",1.1,P(i),{"resource":"row","operation":op,"dataTableId":tbl(t),**(f or {}),"columns":cols(c),"options":{}})
s=[node("Press this once","manualTrigger",1,P(0),{}),mk(1,"Make the alerts table","bank_alerts",AC),mk(2,"Make the orders table","pay_orders",OC)]
o=[node("Add an order","formTrigger",2.2,P(0),{"formTitle":"Add an order","formDescription":"Someone has agreed to pay. Add them here.","formFields":{"values":[{"fieldLabel":"Customer","requiredField":True},{"fieldLabel":"Amount","fieldType":"number","requiredField":True}]},"options":{}},webhookId="pay-order"),
 get(1,"Get the orders","pay_orders"),
 node("Give it a number","code",2,P(2),{"jsCode":"const f = $('Add an order').first().json;\nconst last = Math.max(0, ...$input.all().map(i => i.json.order_no || 0));\nreturn [{ json: { order_no: last + 1, customer: f.Customer.trim(), amount: Number(f.Amount), paid: 0, status: 'waiting' } }];"}),
 row(3,"Save the order","insert","pay_orders",{k:J(k) for k in OC})]
m=[node("Bank alert arrives","webhook",2,P(0),{"httpMethod":"POST","path":"bank-alert","authentication":"headerAuth","responseMode":"onReceived","options":{}},webhookId="bank-alert"),
 node("Settings","set",3.4,P(1),{"assignments":{"assignments":[{"id":k,"name":k,"type":"string","value":v} for k,v in(("bank_apps",apps),("ai_url",url),("ai_model",model),("instructions",R("prompt.txt")))]},"options":{}}),
 node("Hide private details","code",2,P(2),{"jsCode":R("hide.js")}),
 node("Only if it is new","dataTable",1.1,P(3),{"resource":"row","operation":"rowNotExists","dataTableId":tbl("bank_alerts"),**filt(("alert_id","eq",J("alert_id")))}),
 node("Ask the AI to read it","httpRequest",4.2,P(4),{"method":"POST","url":"={{ $('Settings').first().json.ai_url }}","authentication":"genericCredentialType","genericAuthType":"httpHeaderAuth","sendBody":True,"specifyBody":"json","jsonBody":"={{ JSON.stringify($json.request) }}","options":{"timeout":90000}},retryOnFail=True,maxTries=3,waitBetweenTries=5000,onError="continueRegularOutput"),
 node("Check the AI's reading","code",2,P(5),{"jsCode":R("check.js")}),
 get(6,"Get the unpaid orders","pay_orders"),
 node("Find whose money it is","code",2,P(7),{"jsCode":R("match.js")}),
 row(8,"Save the alert","insert","bank_alerts",{k:J(k) for k in AC}),
 node("Is it a match?","if",2.2,P(9),{"conditions":{"options":{"caseSensitive":True,"leftValue":"","typeValidation":"loose","version":2},"conditions":[{"id":"1","leftValue":"={{ $('Find whose money it is').first().json.update }}","rightValue":"","operator":{"type":"boolean","operation":"true","singleValue":True}}],"combinator":"and"},"options":{}}),
 row(10,"Update the order","update","pay_orders",{"paid":"={{ $('Find whose money it is').first().json.new_paid }}","status":"={{ $('Find whose money it is').first().json.new_status }}"},filt(("order_no","eq","={{ $('Find whose money it is').first().json.order_no }}")))]
r=[node("Every day at 6 pm","scheduleTrigger",1.2,P(0),{"rule":{"interval":[{"field":"cronExpression","expression":"0 18 * * *"}]}}),get(1,"Get the alerts","bank_alerts"),get(2,"Get the orders","pay_orders"),
 node("Write the summary","code",2,P(3),{"jsCode":R("sum.js")}),
 node("Email it to me","gmail",2.1,P(4),{"sendTo":"PUT-YOUR-EMAIL-HERE","subject":J("subject"),"message":J("html"),"options":{"appendAttribution":False}},disabled=True)]
for f,n,ns in(("0-set-up","Payments 0. Set up (run once)",s),("1-add-order","Payments 1. Add an order",o),("2-match","Payments 2. Match bank alerts",m),("3-summary","Payments 3. Evening summary",r)): json.dump(wf(n,ns),open(f"{out}/{f}.json","w"),indent=1,ensure_ascii=False)
