// Shared by the study page tests: serves the site from disk to a real browser, with an in-memory account server.
const fs = require('node:fs'), path = require('node:path'), assert = require('node:assert/strict');
const root = path.resolve(__dirname,'..'), file = name => path.join(root,name);
const url = 'https://mathfolio.test/', errors = [];
async function launch() {
  return require('playwright-core').chromium.launch({channel:'chrome',headless:true});
}
// scopes is {id:token} and storage is extra localStorage. time sets the browser clock.
async function open(browser,{account=null,marks={},viewport={width:390,height:844},hash='#/',storage={},time}={}) {
  const context = await browser.newContext({viewport,hasTouch:viewport.width<700});
  let revision = 1;
  if (time) await context.clock.install({time});
  await context.addInitScript(items=>{for (const [k,v] of Object.entries(items)) if (localStorage.getItem(k)===null) localStorage.setItem(k,v);},storage);
  await context.route('**/*',async route=>{
    const req = new URL(route.request().url());
    if (req.origin!==new URL(url).origin) return route.abort();
    if (req.pathname.startsWith('/api/')) {
      for (const e of JSON.parse(route.request().postData() || '{}').edits || []) marks[e.key] = e;
      return route.fulfill({json:account ? {account,label:'Test',revision:++revision,marks,now:Date.now()} : {account:null,now:Date.now()}});
    }
    const name = file(req.pathname==='/' ? 'index.html' : decodeURIComponent(req.pathname.slice(1)));
    return fs.existsSync(name) ? route.fulfill({path:name}) : route.fulfill({status:404,body:''});
  });
  const p = await context.newPage();
  p.setDefaultTimeout(8000);
  p.on('pageerror',e=>errors.push(String(e)));
  await p.goto(url+hash);
  return p;
}
const fits = async (p,name) => assert.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),name+' overflows');
module.exports = {launch,open,fits,url,errors,root,file};
