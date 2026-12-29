// Run with Node, playwright-core and installed Chrome. No server or real browser profile needed.
// Checks the flash questions and the schedule, then the page itself. --data runs only the first part.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const {pathToFileURL} = require('node:url');
const {checkCards} = require('../tools/check_flash.cjs');
const root = path.resolve(__dirname,'..');
const file = name => path.join(root,name);
const day = 86400000;

const w = {TextEncoder,TextDecoder,btoa,atob};
w.window = w;
vm.createContext(w);
for (const name of ['subjects.js','scopes.js','data/mocks-2027.js','flash.js']) vm.runInContext(fs.readFileSync(file(name),'utf8'),w);
const flash = w.IBfolioFlash, banks = {};

function checkQuestions() {
  assert.deepEqual(fs.readdirSync(file('data/flash')).map(x=>x.replace('.json','')).sort(),[...flash.subjects].sort(),
    'List every data/flash file in flash.js');
  for (const id of flash.subjects) {
    const {subject,topics} = JSON.parse(fs.readFileSync(file(`data/flash/${id}.json`),'utf8'));
    assert.equal(subject,id);
    const levels = {};
    for (const l of ['sl','hl']) levels[l] = new Set(w.IBfolioSubjects.topicsFor(w.IBfolioSubjects.get(id),l).flatMap(t=>t.subtopics.map(x=>x.code)));
    for (const [code,cards] of Object.entries(topics)) {
      assert.ok(levels.hl.has(code),`${id}: ${code} is not a current subtopic`);
      assert.deepEqual(checkCards(code,cards),[]);
      if (!levels.sl.has(code)) assert.ok(cards.every(c=>c.l==='HL'),`${id}: ${code} is HL only`);
      assert.ok(flash.isKey(flash.key(id,code)));
    }
    banks[id] = topics;
  }
  // The lists marked as real class work must be covered in full.
  for (const [name,plan] of Object.entries(w.IBFOLIO_MOCKS.plans)) {
    if (plan.source!=='class') continue;
    for (const code of plan.topics) assert.ok(banks[name.split('/')[0]]?.[code],`${name}: ${code} has no flash questions`);
  }
  console.log('PASS '+Object.values(banks).flatMap(Object.values).flat().length+' flash questions are valid and cover the class mock topics');
}

async function checkSchedule() {
  const start = new Date(2026,11,29,18,0).getTime();
  // Days until the next review when every answer is right.
  let state, now = start;
  const gaps = [];
  for (let i=0;i<5;i++) {
    state = flash.review(state,3,1,now,0);
    gaps.push(flash.daysBetween(now,state.due));
    now = state.due+3600000;
  }
  assert.equal(gaps[0],1);
  assert.ok(gaps[1]>=2 && gaps[1]<=4,'Second gap '+gaps);
  assert.ok(gaps.every((g,i)=>!i || g>gaps[i-1]),'Gaps grow: '+gaps);
  assert.ok(gaps[4]>25);
  const missed = flash.review(state,1,1,now,0);
  assert.equal(missed.due-now,600000,'A missed question returns in ten minutes');
  assert.ok(missed.s<state.s/2 && missed.d>state.d);
  assert.ok(flash.review(undefined,2,1,start,0).s<flash.review(undefined,3,1,start,0).s,'A guess counts for less');
  // Everything comes back before the exam, spread out over more than one day.
  const exam = new Date(2027,0,11,14,0).getTime(), days = new Set();
  for (let n=1;n<=40;n++) {
    const due = flash.review({s:60,d:3,last:start-20*day,due:start},3,n,start,exam).due;
    assert.ok(due<exam-10*3600000);
    days.add(due);
  }
  assert.ok(days.size>4);
  assert.ok(flash.review({s:60,d:3,last:start-20*day,due:start},3,1,exam+day,exam).due>exam+20*day,'Long gaps return after the exam');

  const a = flash.review(undefined,3,5,start,0), b = flash.review(a,1,5,start+3*day,0);
  const back = flash.unpack(flash.pack(5,a)).get(5);
  for (const k of ['last','due']) assert.ok(Math.abs(back[k]-a[k])<=60000);
  assert.ok(Math.abs(back.s-a.s)<0.01 && Math.abs(back.d-a.d)<0.01);
  const phone = flash.merge(flash.pack(5,b),flash.pack(1,a)), laptop = flash.merge(flash.pack(5,a),flash.pack(36,a));
  const {mergeFlash} = await import(pathToFileURL(file('server/worker.mjs')));
  for (const [x,y] of [[phone,laptop],[laptop,phone],['',phone],[phone,undefined],[phone,phone]])
    assert.equal(flash.merge(x,y),mergeFlash(x,y),'The browser and server must merge in the same way');
  assert.equal(flash.merge(phone,laptop),flash.merge(laptop,phone));
  assert.deepEqual([...flash.unpack(flash.merge(phone,laptop)).keys()],[1,5,36]);
  assert.ok(flash.unpack(flash.merge(laptop,phone)).get(5).s<a.s,'The newer answer wins');
  for (const bad of ['','x','1.2.3',';',null,5,'1.1.1.1.1;']) assert.equal(flash.isPacked(bad),false);

  // Two weeks of thirty answers a day: topics stay mixed and nothing repeats too soon.
  const cards = Object.entries(banks.physics).flatMap(([code,list])=>list.map(c=>({...c,code,id:code+'#'+c.n})));
  const states = new Map(), seenTopics = new Set();
  let time = start, repeats = 0;
  for (let d=0;d<14;d++) {
    let recent = [], sinceNew = 0;
    for (let i=0;i<30;i++) {
      const c = flash.pick(cards,states,{now:time,recent,sinceNew});
      assert.ok(c);
      if (recent.some(r=>r.id===c.id)) repeats++;
      if (d===0) seenTopics.add(c.code);
      const before = states.get(c.id);
      sinceNew = before ? sinceNew+1 : 0;
      states.set(c.id,flash.review(before,(i*7+d)%6 ? 3 : 1,c.n,time,0));
      recent = [...recent,c].slice(-5);
      time += 15000;
    }
    time = start+(d+1)*day;
  }
  assert.equal(repeats,0);
  assert.equal(seenTopics.size,7,'The first day touches every subtopic');
  assert.ok(states.size>120,'New questions keep coming: '+states.size);
  const done = new Map(cards.map(c=>[c.id,flash.review(undefined,3,c.n,start,0)]));
  assert.equal(flash.pick(cards,done,{now:start}),null);
  assert.ok(flash.pick(cards,done,{now:start,extra:true}));
  assert.equal(flash.pick([],new Map(),{now:start,extra:true}),null);
  console.log('PASS spacing, exam deadline, merging and question order');
}

const url = 'https://mathfolio.test/', errors = [];
async function open(browser,{account=null,marks={},viewport={width:390,height:844},hash='#/flash'}={}) {
  const context = await browser.newContext({viewport,hasTouch:true});
  const server = {marks,revision:1,posts:0};
  await context.route('**/*',async route=>{
    const req = new URL(route.request().url());
    if (req.origin!==new URL(url).origin || req.pathname.endsWith('.png')) return route.abort();
    if (req.pathname.startsWith('/api/')) {
      const body = JSON.parse(route.request().postData() || '{}');
      for (const e of body.edits || []) server.marks[e.key] = e.key.startsWith('flash.') ? {...e,value:flash.merge(server.marks[e.key]?.value,e.value)} : e;
      return route.fulfill({json:account ? {account,label:'Test',revision:++server.revision,marks:server.marks,now:Date.now()} : {account:null,now:Date.now()}});
    }
    return route.fulfill({path:file(req.pathname==='/' ? 'index.html' : req.pathname.slice(1))});
  });
  const p = await context.newPage();
  p.on('pageerror',e=>errors.push(String(e)));
  await p.goto(url+hash);
  return p;
}
const find = async (p,id) => {
  const q = await p.locator('#flash-question').evaluate(el=>el.textContent);
  return Object.values(banks[id]).flat().find(c=>c.q.replace(/\W/g,'')===q.replace(/\W/g,''));
};
const states = (p,id) => p.evaluate(id=>Object.entries(localStorage).filter(([k])=>k.includes('.flash.'+id)).reduce((n,[,v])=>n+IBfolioFlash.unpack(v).size,0),id);
const fits = async (p,name) => assert.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),name+' overflows on a phone');
async function answer(p,id,right=true) {
  const card = await find(p,id);
  assert.ok(card,'Question on screen is in the bank');
  if (card.t==='choice') {
    const value = right ? card.o[0] : card.o[1];
    await p.locator('.options button').evaluateAll((all,v)=>all.find(b=>b.dataset.value===v).click(),value);
    assert.equal(await p.locator('.options .correct').getAttribute('data-value'),card.o[0]);
    assert.match(await p.locator('.flash-answer').innerText(),right ? /Correct/ : /Not quite/);
    await p.click('[data-action=flash-next]');
  } else {
    await p.click('[data-action=flash-show]');
    await p.locator(`[data-action=flash-rate][data-value="${right?3:1}"]`).click();
  }
  return card;
}

async function study(browser) {
  const p = await open(browser);
  await p.locator('[data-subject=physics] small').filter({hasText:'seen'}).waitFor();
  assert.equal(await p.locator('.flash-subjects>section').count(),4);
  await fits(p,'Subjects');
  await p.locator('label:has([data-flash-level=physics][value=hl])').click();
  await p.locator('[data-subject=physics] a.primary').click();
  await p.locator('#flash-question').waitFor();
  assert.ok(await p.locator('header').isHidden());
  const first = await answer(p,'physics',false);
  for (let i=0;i<4;i++) assert.notEqual((await answer(p,'physics')).q,first.q,'A missed question waits for others');
  let again = false;
  for (let i=0;i<4 && !again;i++) again = (await answer(p,'physics')).q===first.q;
  assert.ok(again,'A missed question comes back in the same session');
  await fits(p,'Question');
  const before = await states(p,'physics');
  assert.ok(before>=5);
  await p.reload();
  await p.locator('#flash-question').waitFor();
  assert.equal(await states(p,'physics'),before,'Progress survives a reload');

  // Difficulty and topics.
  await p.click('.flash-head [data-action=flash-options]');
  await p.click('[data-action=flash-none]');
  assert.ok(await p.isDisabled('#flash-form [value=save]'));
  await p.locator('#flash-form [value="B.3"]').check();
  await p.locator('#flash-form [name=difficulty][value="1"]').uncheck();
  await p.locator('#flash-form [name=difficulty][value="2"]').uncheck();
  await fits(p,'Options');
  const hard = banks.physics['B.3'].filter(c=>c.d===3).length;
  assert.equal(await p.locator('#flash-count').innerText(),hard+' questions');
  await p.click('#flash-form [value=save]');
  for (let i=0;i<hard;i++) {
    if (await p.locator('.flash-finished').count()) break;
    const card = await answer(p,'physics');
    assert.ok(card.d===3 && banks.physics['B.3'].includes(card));
  }
  await p.locator('.flash-finished').waitFor();
  assert.match(await p.locator('.flash-finished').innerText(),/up to date[\s\S]*tomorrow/);
  await p.click('[data-action=flash-more]');
  await p.locator('.flash-body .tags').waitFor();
  await p.click('.flash-head a');
  assert.match(await p.locator('[data-subject=physics]').innerText(),/1 topic, hard/);
  console.log('PASS answering, repeats, reload, topics, difficulty and extra practice');
}
async function levels(browser) {
  const p = await open(browser,{hash:'#/flash/economics/sl',viewport:{width:1280,height:900}});
  await p.locator('#flash-question').waitFor();
  await p.click('.flash-head [data-action=flash-options]');
  assert.equal(await p.locator('#flash-form [value="2.4"]').count(),0,'HL topics stay out of SL');
  const sl = Object.values(banks.economics).flat().filter(c=>c.l==='SL').length;
  assert.equal(await p.locator('#flash-count').innerText(),sl+' questions');
  await p.click('#flash-form [value=cancel]');
  // Closing the options goes back to the question, so Enter does not open them again.
  await p.waitForFunction(()=>document.activeElement?.id==='flash-question');
  // The keyboard works too.
  for (let i=0;i<3;i++) {
    const card = await find(p,'economics');
    if (card.t==='recall') {await p.keyboard.press('Enter');await p.keyboard.press('3');}
    else {await p.keyboard.press('1');await p.keyboard.press('Enter');}
    assert.notEqual((await find(p,'economics')).q,card.q);
  }
  // "I guessed" brings a right answer back sooner.
  for (;;) {
    const card = await find(p,'economics');
    if (card.t!=='choice') {await answer(p,'economics');continue;}
    await p.locator('.options button').evaluateAll((all,v)=>all.find(b=>b.dataset.value===v).click(),card.o[0]);
    const code = Object.entries(banks.economics).find(([,list])=>list.includes(card))[0];
    const stability = () => p.evaluate(([code,n])=>IBfolioFlash.unpack(localStorage.getItem('mathfolio.progress.v1.flash.economics.'+code)).get(n).s,[code,card.n]);
    const sure = await stability();
    await p.click('[data-action=flash-guess]');
    assert.ok(await stability()<sure);
    break;
  }
  await p.goto(url+'#/');
  await p.locator('#flash-card a').waitFor();
  await p.goto(url+'#/flash/biology/sl');
  await p.locator('.flash-subjects').waitFor();
  assert.equal(new URL(p.url()).hash,'#/flash');
  await p.goto(url+'#/physics/hl');
  await p.locator('#syllabus a[href="#/flash/physics/hl"]').waitFor();
  console.log('PASS SL and HL, keyboard, guesses, links and unknown subjects');
}
async function account(browser) {
  const marks = {};
  const p = await open(browser,{account:'a1',marks,hash:'#/flash/chemistry/sl'});
  await p.waitForFunction(()=>document.querySelector('#account-button')?.innerText.includes('Test') || document.querySelector('#account-button span')?.textContent==='Test');
  await p.locator('#flash-question').waitFor();
  for (let i=0;i<6;i++) await answer(p,'chemistry');
  assert.equal(await states(p,'chemistry'),0,'Account answers stay out of the guest store');
  await p.waitForFunction(()=>!Object.keys(localStorage).some(k=>k.startsWith('mathfolio.outbox.')),null,{timeout:15000});
  const saved = Object.entries(marks).filter(([k])=>k.startsWith('flash.chemistry.'));
  assert.equal(saved.reduce((n,[,e])=>n+flash.unpack(e.value).size,0),6);
  const other = await open(browser,{account:'a1',marks});
  await other.locator('[data-subject=chemistry] small').filter({hasText:/^6 of/}).waitFor();
  const backup = await other.evaluate(()=>{
    localStorage.setItem('mathfolio.progress.v1.flash.physics.A.1','1.1.1.1.1');
    return Object.keys(localStorage).length;
  });
  assert.ok(backup);
  console.log('PASS signed-in progress reaches a second device');
}

(async()=>{
  checkQuestions();
  await checkSchedule();
  if (process.argv.includes('--data')) return;
  const {chromium} = require('playwright-core');
  const browser = await chromium.launch({channel:'chrome',headless:true});
  try {
    await Promise.all([study(browser),levels(browser),account(browser)]);
    assert.deepEqual(errors,[]);
  } finally { await browser.close(); }
})().catch(err=>{console.error(err,errors);process.exitCode=1;});
