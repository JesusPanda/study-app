// Run with Node, playwright-core and installed Chrome. No server or real browser profile needed.
// Pass a previous app.js as argument 1 to exercise its actual save buttons before upgrading.
const {chromium} = require('playwright-core');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const root = path.resolve(__dirname,'..');
const file = name => path.join(root,name);
const bank = JSON.parse(fs.readFileSync(file('data/all_problems.json')));
const url = 'https://mathfolio.test/';
const errors = [];
let previous = process.argv[2];
let problems = bank.problems;
const btn = (p,kind,i=0) => p.locator('article').nth(i).locator('[data-action='+kind+']');
const act = (p,action) => p.locator('[data-action='+action+']').first().click();
const scope = (p,kind) => p.locator('.scope[data-value='+kind+']');
async function totals(p,saved,done) {
  await p.waitForFunction(([s,d])=>['saved','done'].every((k,i)=>
    document.querySelector('.scope[data-value='+k+'] .num')?.textContent === String([s,d][i])),[saved,done]);
}
async function tab(context) {
  const page = await context.newPage();
  page.on('pageerror',e=>errors.push(String(e)));
  await page.goto(url + '#/math-aa/sl');
  await page.waitForSelector('article');
  return page;
}
async function profile(browser) {
  const context = await browser.newContext();
  context.setDefaultTimeout(4500);
  await context.route('**/*',route=>{
    const req = new URL(route.request().url());
    if(req.origin !== new URL(url).origin || req.pathname.endsWith('.png')) return route.abort();
    if(req.pathname.startsWith('/api/')) return route.fulfill({json:{account:null,now:Date.now()}});
    if(req.pathname === '/data/bundle.js' || req.pathname === '/data/math-aa/bundle.js') return route.fulfill({contentType:'text/javascript',
      body:'window.IBFOLIO_BUNDLES=window.IBFOLIO_BUNDLES||{};window.IBFOLIO_BUNDLES["math-aa"]=window.IB_MATH_PLATFORM_DATA='+JSON.stringify({...bank,problems})+';'});
    const name = req.pathname === '/' ? 'index.html' : req.pathname.slice(1);
    return route.fulfill({path:name==='app.js' && previous ? previous : file(name)});
  });
  return context;
}
async function download(p) {
  await act(p,'backups');
  const waiting = p.waitForEvent('download');
  await act(p,'download');
  const data = fs.readFileSync(await (await waiting).path());
  await p.locator('#backups form button').click();
  return data;
}
async function restore(p,buffer,expected) {
  await act(p,'backups');
  await p.locator('#backups input').setInputFiles({name:'progress.json',mimeType:'application/json',buffer});
  await p.locator('#backups [role=status]').filter({hasText:expected}).waitFor();
  await p.locator('#backups form button').click();
}
(async()=>{
  const browser = await chromium.launch({channel:'chrome',headless:true});
  try {
    const context = await profile(browser);
    const a = await tab(context);
    const [first,second] = await a.locator('article').evaluateAll(nodes=>nodes.map(n=>n.dataset.id));
    if (previous) {
      await act(a,'saved'); await act(a,'done');
      previous = null;
    } else await a.evaluate(id=>{
      for(const kind of ['saved','done']) localStorage.setItem('mathfolio.'+kind,JSON.stringify([id]));
    },first);
    await a.reload();
    await totals(a,1,1);
    assert.equal(await btn(a,'done').getAttribute('aria-pressed'),'true');
    assert.equal(await btn(a,'saved').getAttribute('aria-pressed'),'true');
    console.log('PASS upgrade from legacy arrays');
    problems = bank.problems.filter(p=>p.id!==first).reverse();
    await a.reload();
    await totals(a,0,0);
    await act(a,'saved'); await act(a,'done');
    const copy = await download(a);
    assert.deepEqual(JSON.parse(copy).saved.sort(),[first,second].sort());
    problems = bank.problems.map(p=>p.id===first ? {...p,id:'renamed',progressId:first} : p);
    await a.reload();
    await totals(a,2,2);
    assert.equal(await a.locator('[data-id=renamed] .done').getAttribute('aria-pressed'),'true');
    problems = bank.problems;
    await a.reload();
    await act(a,'saved'); await act(a,'done');
    await a.reload();
    await totals(a,1,1);
    assert.equal(await btn(a,'done').getAttribute('aria-pressed'),'false');
    console.log('PASS question removal, reorder, rename, recovery and explicit unmark');
    const b = await tab(context);
    await Promise.all([btn(a,'saved',2).click(),btn(b,'saved',3).click()]);
    await totals(a,3,1); await totals(b,3,1);
    await scope(a,'saved').click();
    await btn(b,'saved',3).click();
    await totals(a,2,1);
    assert.equal(await a.locator('article').count(),2);
    await act(a,'focus');
    await btn(b,'done',2).click();
    await totals(a,2,2);
    assert.equal(await a.locator('.focus-bar').count(),1);
    await a.reload(); await totals(a,2,2);
    console.log('PASS two tabs, simultaneous writes, filtered list, Focus mode and reload');
    const fresh = await profile(browser);
    const c = await tab(fresh);
    await totals(c,0,0);
    await btn(c,'done',3).click();
    await c.setViewportSize({width:375,height:720});
    await c.locator('header .reopen').click();
    await restore(c,Buffer.from('{"format":"mathfolio-progress","version":1,"saved":["abc"],"done":[42]}'),/valid/);
    await totals(c,0,1);
    await restore(c,copy,/Added 4/);
    await totals(c,2,3);
    await restore(c,copy,/already/);
    await c.reload(); await totals(c,2,3);
    await totals(a,2,2);
    console.log('PASS profile isolation, mobile export/import merge, invalid and repeated backups');
    const blocked = await profile(browser);
    await blocked.addInitScript(()=>Object.defineProperty(window,'localStorage',{get(){throw Error('disabled')}}));
    const d = await tab(blocked);
    await act(d,'saved');
    await totals(d,1,0);
    assert.match(await d.locator('#progress-warning').textContent(),/only in this tab/);
    assert.deepEqual(JSON.parse(await download(d)).saved,[first]);
    await c.evaluate(()=>{
      localStorage.setItem('mathfolio.done','broken');
      localStorage.setItem('mathfolio.saved',JSON.stringify(['old-id']));
    });
    await c.reload();
    await totals(c,2,3);
    assert.match(await c.locator('#progress-warning').textContent(),/could not be read/);
    assert.equal(await c.evaluate(()=>localStorage.getItem('mathfolio.done')),'broken');
    console.log('PASS disabled storage, memory backup, corrupt legacy data');
    assert.deepEqual(errors,[]);
  } finally { await browser.close(); }
})().catch(err=>{console.error(err,errors);process.exitCode=1;});
