// Run with Node, playwright-core and installed Chrome. No server or real browser profile needed.
// Checks the Mocks 2027 topic lists against the syllabus, then the setup page itself.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const root = path.resolve(__dirname,'..');
const file = name => path.join(root,name);

function checkPlans() {
  const w = {TextEncoder,TextDecoder,btoa,atob};
  w.window = w;
  vm.createContext(w);
  for (const name of ['subjects.js','scopes.js','data/mocks-2027.js']) vm.runInContext(fs.readFileSync(file(name),'utf8'),w);
  const {plans,id,exams} = w.IBFOLIO_MOCKS;
  for (const [date,start,subject,paper,hl,sl] of exams.rows) {
    assert.ok(w.IBfolioSubjects.get(subject),'Unknown exam subject '+subject);
    assert.match(date+'T'+start,/^2027-01-\d\dT\d\d:\d\d$/);
    assert.ok(paper && hl>0 && sl>=0);
  }
  const order = Array.from(exams.rows,r=>r[0]+r[1]);
  assert.deepEqual(order,[...order].sort(),'Keep exams in date order');
  const expected = Array.from(w.IBfolioSubjects.all()).flatMap(s=>[s.id+'/sl',s.id+'/hl']);
  assert.deepEqual(Object.keys(plans).sort(),expected.sort(),'Every subject needs an SL and an HL plan in data/mocks-2027.js');
  for (const [key,plan] of Object.entries(plans)) {
    const [subject,level] = key.split('/');
    const current = new Set(w.IBfolioSubjects.topicsFor(w.IBfolioSubjects.get(subject),level).flatMap(t=>t.subtopics.map(x=>x.code)));
    assert.ok(plan.topics.length,key+' has no topics');
    assert.equal(new Set(plan.topics).size,plan.topics.length,key+' repeats a topic');
    for (const code of plan.topics) assert.ok(current.has(code),`${key}: ${code} is not a current ${level.toUpperCase()} subtopic`);
    assert.ok(['class','level','guess'].includes(plan.source),key+' has an unknown source');
    const token = w.IBfolioScopes.encode({subject,level,name:'Mocks 2027',subtopics:plan.topics,sourceType:'past-paper'});
    assert.deepEqual([...w.IBfolioScopes.decode(token).subtopics].sort(),[...plan.topics].sort());
    assert.ok(w.IBfolioScopes.isValidId(id+'.auto.'+subject));
  }
  console.log('PASS mock topic lists match the syllabus for every subject and level');
}
checkPlans();
if (process.argv.includes('--plans')) return;

const {chromium} = require('playwright-core');
const url = 'https://mathfolio.test/';
const errors = [];
const act = (p,action) => p.locator('[data-action='+action+']').first().click();
const pick = (p,subject,value) => p.locator(`label:has([data-mock-level="${subject}"][value="${value}"])`).click();
const stored = p => p.evaluate(()=>Object.fromEntries(Object.entries(localStorage)
  .filter(([k,v])=>k.includes('.scope.') && v!=='0').map(([k,v])=>[k.split('.scope.')[1],IBfolioScopes.decode(v)])));
// An in-memory account server, enough for sync.js to sign in and exchange marks.
async function open(browser,{account=null,marks={},viewport={width:1280,height:900},hash='#/'}={}) {
  const context = await browser.newContext({viewport});
  const server = {marks,revision:1};
  await context.route('**/*',async route=>{
    const req = new URL(route.request().url());
    if (req.origin!==new URL(url).origin || req.pathname.endsWith('.png')) return route.abort();
    if (req.pathname.startsWith('/api/')) {
      const body = JSON.parse(route.request().postData() || '{}');
      for (const e of body.edits || []) server.marks[e.key] = e;
      return route.fulfill({json:account ? {account,label:'Test',revision:++server.revision,marks:server.marks,now:Date.now()} : {account:null,now:Date.now()}});
    }
    return route.fulfill({path:file(req.pathname==='/' ? 'index.html' : req.pathname.slice(1))});
  });
  const p = await context.newPage();
  p.on('pageerror',e=>errors.push(String(e)));
  p.on('dialog',d=>d.accept());
  await p.goto(url+hash);
  return p;
}

async function setup(browser) {
  const p = await open(browser);
  assert.match(await p.locator('#mocks-card').innerText(),/Choose my subjects/);
  await p.click('#mocks-card a');
  await p.locator('#mocks h1').waitFor();
  assert.ok(await p.isDisabled('[data-action=mocks-topics]'));
  await pick(p,'math-ai','hl');
  await pick(p,'math-aa','sl');
  assert.equal(await p.locator('#mock-count').innerText(),'1 subject selected');
  assert.ok(await p.isChecked('[data-mock-level="math-ai"][value=""]'));
  await pick(p,'physics','hl');
  await pick(p,'ess','sl');
  await act(p,'mocks-topics');
  assert.equal(await p.locator('.mock-topics').count(),3);
  await p.locator('[data-subject=physics] .mock-mode').nth(1).click();
  const physics = p.locator('[data-subject=physics]');
  assert.equal(await physics.locator('[data-mock-topic]:checked').count(),7);
  await physics.locator('[value="B.2"]').uncheck();
  await physics.locator('.picker-topic').first().locator('.parent-check').check();
  assert.ok(await physics.locator('[value="A.5"]').isChecked());
  await act(p,'mocks-save');
  await p.locator('.mock-actions').first().waitFor();
  let scopes = await stored(p);
  assert.deepEqual(Object.keys(scopes).sort(),['mocks2027.auto.ess','mocks2027.auto.math-aa','mocks2027.own.physics']);
  assert.deepEqual(scopes['mocks2027.own.physics'].subtopics,['A.1','A.2','A.3','A.4','A.5','B.1','B.3']);
  assert.match(await p.locator('.mock-guest').innerText(),/not signed in/);
  assert.equal(await p.locator('[data-subject=ess] a').count(),0);
  assert.match(await p.locator('[data-subject=ess]').innerText(),/checklist/);
  console.log('PASS subject choice, one maths course, auto and own topics, guest notice');

  await p.reload();
  await p.locator('[data-subject=physics] a').click();
  await p.locator('#scope-banner strong').waitFor();
  assert.ok(await p.locator('article').count()>0);
  assert.equal(await p.locator('#syllabus .custom-scope').count(),1);
  await p.locator('.mocks-tab[href="#/mocks-2027"]').click();
  await p.locator('[data-subject=physics] progress').waitFor();
  await p.goto(url+'#/');
  await p.locator('#mocks-card .mock-links a').first().waitFor();
  assert.equal(await p.locator('#mocks-card .mock-links a').count(),4);
  assert.equal((await p.locator('#my-scopes').innerText()).trim(),'');
  console.log('PASS reload, practice, sidebar link, progress and landing card');

  // The sidebar editor turns an automatic list into the student's own.
  await p.goto(url+'#/mocks-2027');
  await p.locator('[data-subject=math-aa] a').click();
  await p.locator('#scope-banner strong').waitFor();
  await act(p,'edit-scope');
  await p.locator('#scope-tree .parent-check').first().uncheck();
  await p.click('#scope-form [value=study]');
  await p.waitForTimeout(100);
  scopes = await stored(p);
  assert.deepEqual(Object.keys(scopes).sort(),['mocks2027.auto.ess','mocks2027.own.math-aa','mocks2027.own.physics']);
  await p.goto(url+'#/mocks-2027');
  await p.locator('[data-subject=math-aa] [data-action=mocks-edit]').click();
  await p.locator('[data-subject=math-aa] .mock-mode').nth(0).click();
  await p.locator('[data-subject=physics] .mock-mode').nth(1).click();
  for (const box of await p.locator('[data-subject=physics] .parent-check').all()) {await box.check();await box.uncheck();}
  assert.ok(await p.isDisabled('[data-action=mocks-save]'));
  assert.match(await p.locator('[data-subject=physics] .mock-error').innerText(),/at least one/);
  for (const box of await p.locator('[data-subject=physics] .parent-check').all()) await box.check();
  await act(p,'mocks-save');
  scopes = await stored(p);
  assert.deepEqual(Object.keys(scopes).sort(),['mocks2027.auto.ess','mocks2027.auto.math-aa','mocks2027.own.physics']);
  assert.deepEqual(scopes['mocks2027.own.physics'].subtopics,[],'Every topic is saved as the whole syllabus');
  await act(p,'mocks-subjects');
  await pick(p,'ess','');
  await pick(p,'physics','sl');
  await act(p,'mocks-topics'); await act(p,'mocks-save');
  scopes = await stored(p);
  assert.deepEqual(Object.keys(scopes).sort(),['mocks2027.auto.math-aa','mocks2027.own.physics']);
  assert.equal(scopes['mocks2027.own.physics'].level,'sl');
  await act(p,'mocks-subjects');
  await pick(p,'math-aa',''); await pick(p,'physics','');
  await act(p,'mocks-topics');
  await p.locator('[data-action=mocks-topics]:disabled').waitFor();
  assert.deepEqual(await stored(p),{});
  console.log('PASS editing, switching modes, changing level, empty selection and removal');
}
async function updates(browser) {
  // A list saved from an older plan picks up corrections. The student's own list does not.
  const p = await open(browser);
  await p.evaluate(()=>{
    const token = subject => IBfolioScopes.encode({subject,level:'hl',name:'Mocks 2027',subtopics:['A.1','S1.1'],sourceType:'past-paper'});
    localStorage.setItem('mathfolio.progress.v1.scope.mocks2027.auto.physics',token('physics'));
    localStorage.setItem('mathfolio.progress.v1.scope.mocks2027.own.chemistry',token('chemistry'));
  });
  await p.reload();
  await p.locator('#mocks-card .mock-links').waitFor();
  const scopes = await stored(p);
  const plan = await p.evaluate(()=>IBFOLIO_MOCKS.plans['physics/hl'].topics);
  assert.deepEqual(scopes['mocks2027.auto.physics'].subtopics,plan);
  assert.deepEqual(scopes['mocks2027.own.chemistry'].subtopics,['S1.1']);
  console.log('PASS corrected topic lists reach automatic mocks only');
}
async function signedIn(browser) {
  const marks = {};
  const p = await open(browser,{account:'a1',marks,hash:'#/mocks-2027'});
  await pick(p,'economics','hl'); await pick(p,'chemistry','sl');
  await act(p,'mocks-topics'); await act(p,'mocks-save');
  await p.locator('.mock-actions').first().waitFor();
  assert.equal(await p.locator('.mock-guest').count(),0);
  assert.deepEqual((await p.locator('.mock-exams li').allInnerTexts()).map(t=>t.replace(/\s+/g,' ')),[
    '14:00–15:45 Economics HL Paper 2 · 105 min','09:00–10:30 Chemistry SL Paper 1 · 90 min','11:50–13:05 Economics HL Paper 1 · 75 min',
    '09:00–10:30 Chemistry SL Paper 2 · 90 min','11:50–12:50 Economics HL Paper 3 · 60 min']);
  assert.match(await p.locator('.mock-exams h3').first().innerText(),/^Monday,? 11 January$/);
  await p.waitForFunction(()=>/Up to date/.test(document.body.textContent));
  assert.deepEqual(Object.keys(marks).filter(k=>k.startsWith('scope.')).sort(),['scope.mocks2027.auto.chemistry','scope.mocks2027.auto.economics']);
  // The same account on another device, opened straight on the setup page.
  const other = await open(browser,{account:'a1',marks,hash:'#/mocks-2027'});
  await other.locator('[data-subject=economics] .mock-actions').waitFor();
  assert.equal(await other.locator('.mock-topics').count(),2);
  assert.deepEqual(await stored(other),{},'Account mocks stay out of the guest store');
  await other.goto(url+'#/');
  assert.equal(await other.locator('#mocks-card .mock-links a').count(),3);
  console.log('PASS signed-in mocks sync to a second device');
}
async function phone(browser) {
  const p = await open(browser,{viewport:{width:360,height:740},hash:'#/mocks-2027'});
  const fits = async step => assert.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),step+' overflows on a phone');
  await p.locator('#mocks h1').waitFor();
  await fits('Subjects');
  await pick(p,'business-management','hl'); await pick(p,'biology','hl');
  await act(p,'mocks-topics');
  await p.locator('[data-subject=biology] .mock-mode').nth(1).click();
  await fits('Topics');
  await act(p,'mocks-save');
  await fits('Overview');
  console.log('PASS phone layout');
}
(async()=>{
  const browser = await chromium.launch({channel:'chrome',headless:true});
  try {
    await Promise.all([setup(browser),updates(browser),signedIn(browser),phone(browser)]);
    assert.deepEqual(errors,[]);
  } finally { await browser.close(); }
})().catch(err=>{console.error(err,errors);process.exitCode=1;});
