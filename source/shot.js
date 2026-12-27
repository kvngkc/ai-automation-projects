// Takes a picture of each workflow in the local n8n
const {chromium}=require('playwright');const fs=require('fs');(async()=>{
const ids=JSON.parse(fs.readFileSync(__dirname+'/ids.json'));
const b=await chromium.launch();const c=await b.newContext({viewport:{width:1700,height:620},deviceScaleFactor:2});const p=await c.newPage();
await c.addInitScript(()=>localStorage.setItem('n8n-browserId','t'));
const r=await c.request.post('http://localhost:5678/rest/login',{headers:{'browser-id':'t'},data:{emailOrLdapLoginId:process.env.N8N_EMAIL,password:process.env.N8N_PASSWORD}});
await c.addCookies([{name:'n8n-auth',value:r.headers()['set-cookie'].match(/n8n-auth=([^;]+)/)[1],domain:'localhost',path:'/'}]);
for(const [s,id] of Object.entries(ids)){await p.goto('http://localhost:5678/workflow/'+id);await p.waitForSelector('.vue-flow__node');await p.waitForTimeout(2500);await p.keyboard.press('Escape');await p.keyboard.press('1');await p.waitForTimeout(1200);await p.screenshot({path:`${process.argv[2]}/${s}.jpg`,type:'jpeg',quality:80});console.log(s)}
await b.close()})()
