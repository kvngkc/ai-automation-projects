import json,os,urllib.request,http.cookiejar,time,sys
cj=http.cookiejar.MozillaCookieJar()
op=urllib.request.build_opener(urllib.request.ProxyHandler({}),urllib.request.HTTPCookieProcessor(cj))
B="http://localhost:5678"
def call(m,p,d=None,h={}):
    r=urllib.request.Request(B+p,method=m,data=json.dumps(d).encode() if isinstance(d,(dict,list)) else (d.encode() if d else None),headers={"content-type":"application/json","browser-id":"t",**h})
    try: b=op.open(r,timeout=400).read().decode()
    except urllib.error.HTTPError as e: b=e.read().decode(); print("ERR",m,p,e.code,b[:400])
    try: return json.loads(b)
    except: return b
def login(): return call("POST","/rest/login",{"emailOrLdapLoginId":os.environ["N8N_EMAIL"],"password":os.environ["N8N_PASSWORD"]})
_l=login
def login():
    r=_l()
    for c in cj: c.secure=False
    return r
