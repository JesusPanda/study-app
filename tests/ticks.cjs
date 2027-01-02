// The tick on a question counts how many times it was done. Run with NODE_PATH=server/node_modules.
const fs = require('node:fs'), assert = require('node:assert/strict');
const {launch,open,fits,url,errors} = require('./browser.cjs');
const prefix = 'mathfolio.progress.v1.';
const at = (p,i=0) => p.locator('article[data-id]').nth(i);
const count = async (p,i=0) => +(await at(p,i).locator('.times').textContent()) || 0;
const press = (p,action,i=0) => at(p,i).locator(`[data-action=${action}]`).click();
const ready = p => at(p).waitFor();
const stored = (p,id) => p.evaluate(([a,b])=>[localStorage.getItem(a),localStorage.getItem(b)],[prefix+'done.'+id,prefix+'times.'+id]);

async function counting(browser) {
  for (const width of [320,390,1280]) {
    const p = await open(browser,{hash:'#/math-aa/sl',viewport:{width,height:844}});
    await ready(p);
    const id = await at(p).getAttribute('data-id'), less = at(p).locator('[data-action=done-less]'), reset = at(p).locator('[data-action=done-reset]');
    assert.ok(!await less.isVisible() && !await reset.isVisible(),'Nothing to undo yet');
    for (const n of [1,2,3]) {await press(p,'done');assert.equal(await count(p),n);}
    assert.equal(await at(p).locator('.done').getAttribute('aria-label'),'Done 3 times. Add one more');
    assert.deepEqual(await stored(p,id),['1','3']);
    assert.equal(await p.locator('.scope[data-value=done] .num').textContent(),'1','Three ticks are one completed question');
    await fits(p,'Ticks at '+width);
    await p.reload();await ready(p);
    assert.equal(await count(p),3,'Kept after a reload');

    // A double click by mistake is one tap to undo.
    await press(p,'done-less');
    assert.equal(await count(p),2);
    p.once('dialog',d=>d.dismiss());
    await press(p,'done-reset');
    assert.equal(await count(p),2,'Cancelling keeps the count');
    p.once('dialog',d=>{assert.match(d.message(),/2 times/);d.accept();});
    await press(p,'done-reset');
    assert.equal(await count(p),0);
    assert.equal(await at(p).locator('.done').getAttribute('aria-pressed'),'false');
    assert.equal(await p.evaluate(()=>document.activeElement.dataset.action),'done','Focus moves to the tick');
    await press(p,'done');
    assert.equal(await count(p),1,'Starts again from one');
    assert.ok(!await reset.isVisible(),'One tick only needs the minus');
    await press(p,'done-less');
    await p.reload();await ready(p);
    assert.equal(await count(p),0);
    await p.context().close();
  }
  console.log('PASS counting, taking one off, reset and reload at three widths');
}

async function older(browser) {
  const p = await open(browser,{hash:'#/math-aa/sl'});
  await ready(p);
  const id = await at(p).getAttribute('data-id');
  await p.evaluate(key=>localStorage.setItem(key,'1'),prefix+'done.'+id);
  await p.reload();await ready(p);
  assert.equal(await count(p),1,'An older tick counts once');
  await press(p,'done');
  assert.equal(await count(p),2);
  const tab = await p.context().newPage();
  await tab.goto(url+'#/math-aa/sl');await ready(tab);
  await press(tab,'done');
  await p.waitForFunction(()=>document.querySelector('article .times').textContent==='3');
  await p.context().close();
  console.log('PASS older ticks and a second tab');
}

async function backups(browser) {
  const p = await open(browser,{hash:'#/math-aa/sl',viewport:{width:1280,height:900}});
  await ready(p);
  const id = await at(p).getAttribute('data-id');
  for (let i=0;i<4;i++) await press(p,'done');
  await press(p,'done',1);
  await p.locator('[data-action=backups]').first().click();
  const waiting = p.waitForEvent('download');
  await p.click('#backups [data-action=download]');
  const buffer = fs.readFileSync(await (await waiting).path()), copy = JSON.parse(buffer);
  assert.deepEqual(copy.times,{[id]:4});
  await p.context().close();

  for (const account of [null,'a'.repeat(64)]) {
    const marks = {}, q = await open(browser,{account,marks,hash:'#/math-aa/sl',viewport:{width:1280,height:900}});
    await ready(q);
    if (account) await q.waitForFunction(()=>document.querySelector('#account-button').title.endsWith('Up to date'));
    await press(q,'done');
    const restore = async (text,expected) => {
      await q.locator('[data-action=backups]').first().click();
      await q.locator('#backups input').setInputFiles({name:'p.json',mimeType:'application/json',buffer:Buffer.from(text)});
      await q.locator('#backups [role=status]').filter({hasText:expected}).waitFor();
      await q.locator('#backups form button').click();
    };
    await restore(buffer,/Added 2/);
    assert.deepEqual([await count(q),await count(q,1)],[4,1]);
    await restore(buffer,/already/);
    await press(q,'done');
    await restore(buffer,/already/);
    assert.equal(await count(q),5,'The larger number stays');
    await restore(JSON.stringify({...copy,times:{[id]:'9',other:7}}),/already/);
    assert.equal(await count(q),5,'Bad numbers are ignored');
    if (account) {
      await q.waitForFunction(()=>document.querySelector('#account-button').title.endsWith('Up to date'));
      assert.equal(marks['times.'+id].value,5);
      const other = await open(browser,{account,marks,hash:'#/math-aa/sl'});
      await other.waitForFunction(()=>document.querySelector('article .times')?.textContent==='5');
      await other.context().close();
    }
    await q.context().close();
  }
  console.log('PASS backup and restore for guests and accounts, and a second device');
}

async function results(browser) {
  const p = await open(browser,{hash:'#/physics/sl'});
  await ready(p);
  const i = await p.locator('article[data-id]').evaluateAll(nodes=>nodes.findIndex(n=>n.querySelector('.options')));
  assert.ok(i>=0);
  const id = await at(p,i).getAttribute('data-id');
  await at(p,i).locator('.options button').first().click();
  assert.equal(await count(p,i),1,'Answering counts once');
  await at(p,i).locator('.options button').nth(1).click();
  assert.equal(await count(p,i),1,'Changing the answer does not count again');
  await p.reload();await ready(p);
  await at(p,i).locator('.options button').first().click();
  assert.equal(await count(p,i),2,'A new attempt counts again');

  // Written questions: the rating adds one tick, and a tick by hand just before it is not counted twice.
  await p.goto(url+'#/math-aa/sl');await p.waitForFunction(old=>{const a=document.querySelector('article[data-id]');return a && a.dataset.id!==old && !a.dataset.id.startsWith('phys');},id);
  const rate = async (n,v) => {
    if (!await at(p,n).locator('.result-row').count()) await at(p,n).locator('[data-action=next],[data-action=answer]').first().click();
    await at(p,n).locator(`[data-action=result][data-value="${v}"]`).click();
  };
  await rate(0,2);
  assert.equal(await count(p),1);
  await rate(0,3);
  assert.equal(await count(p),1,'Correcting the rating does not count again');
  await press(p,'done',1);await rate(1,3);
  assert.equal(await count(p,1),1,'Ticked by hand, then rated');
  await press(p,'done',2);await press(p,'done-less',2);await rate(2,3);
  assert.equal(await count(p,2),1,'Undone, then rated');
  await p.context().close();
  console.log('PASS results add one tick per attempt');
}

(async()=>{
  const browser = await launch();
  try {
    await Promise.all([counting(browser),older(browser),backups(browser),results(browser)]);
    assert.deepEqual(errors,[]);
  } finally {await browser.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
