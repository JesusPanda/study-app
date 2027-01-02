// Run with Node, playwright-core and installed Chrome. No server or real browser profile needed.
// Checks the daily plan as a pure function, then the Today page and its landing card.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const {launch,open,fits,url,errors,file} = require('./browser.cjs');
const shots = process.env.TODAY_SHOTS;

const w = {TextEncoder,TextDecoder,btoa,atob};
w.window = w;
vm.createContext(w);
for (const name of ['subjects.js','scopes.js','data/mocks-2027.js','flash.js','study/review.js','study/today.js']) vm.runInContext(fs.readFileSync(file(name),'utf8'),w);
const flash = w.IBfolioFlash, review = w.IBfolioReview, page = w.IBfolioPages.today, mocks = w.IBFOLIO_MOCKS;
page.init({flash});
const plan = x => JSON.parse(JSON.stringify(page.plan(x)));
const at = text => new Date(text).getTime(), day = 86400000;
const pace = {'math-aa':7,physics:5,chemistry:5,biology:5,economics:75};
const exams = (id,l) => mocks.exams.rows.filter(r=>r[2]===id && r[l==='hl' ? 4 : 5]).map(r=>({time:at(r[0]+'T'+r[1]),minutes:r[l==='hl' ? 4 : 5]}));
const fact = (id,more={}) => ({id,level:'hl',questions:true,flash:id!=='biology',exams:exams(id,'hl'),due:0,mistakes:0,flashDue:0,fresh:null,weak:null,idle:null,seen:false,...more});
const sum = tasks => tasks.reduce((n,t)=>n+t.minutes,0);
const ids = tasks => [...new Set(tasks.map(t=>t.subject))];

function checkPlan() {
  const all = ['math-aa','physics','chemistry','economics','biology'], start = at('2027-01-04T10:00');
  // Many made-up students. A small generator keeps the run repeatable.
  let seed = 7;
  const random = n => (seed = (seed*1103515245+12345)%2147483648)%n;
  for (let i=0;i<3000;i++) {
    const subjects = all.filter(()=>random(3)).map(id=>fact(id,{due:random(3) ? 0 : random(30),flashDue:id==='biology' || random(2) ? 0 : random(60),
      fresh:id==='biology' ? null : random(4) ? null : random(20),weak:random(3) ? random(100)/100 : null,idle:random(3) ? random(9) : null,seen:random(2)>0}));
    const minutes = [15,30,60,90][random(4)], now = start+random(15)*day+random(10)*3600000;
    const input = {subjects,minutes,now}, tasks = plan(input), note = JSON.stringify({input,tasks});
    assert.ok(sum(tasks)<=minutes,'Over the time: '+note);
    assert.deepEqual(plan(input),tasks,'The same day gives the same plan');
    assert.deepEqual(plan({...input,subjects:[...subjects].reverse()}),tasks,'The order of subjects does not matter');
    const open = subjects.filter(s=>s.exams.some(e=>e.time+e.minutes*60000>now)), usable = open.length ? open : subjects;
    assert.ok(tasks.length || !usable.length,note);
    assert.ok(tasks.every(t=>usable.some(s=>s.id===t.subject)),'Finished subjects are dropped: '+note);
    assert.equal(new Set(tasks.map(t=>t.subject+t.kind)).size,tasks.length,'No repeated task');
    const rank = tasks.map(t=>({review:0,flash:1,recall:1,mixed:2,new:3})[t.kind]);
    assert.deepEqual(rank,[...rank].sort(),'Reviews come first: '+note);
    for (const t of tasks) {
      const s = subjects.find(s=>s.id===t.subject);
      assert.ok(Number.isInteger(t.n) && t.n>0 && t.why,note);
      assert.equal(t.minutes,['flash','recall','new'].includes(t.kind) ? Math.ceil(t.n/3) : t.n*pace[t.subject]);
      if (t.kind==='review') assert.ok(t.n<=s.due);
    }
    const near = s => Math.min(...s.exams.filter(e=>e.time+e.minutes*60000>now).map(e=>flash.daysBetween(now,e.time)))<=1;
    for (const s of usable.filter(near)) assert.ok(!tasks.some(t=>t.subject===s.id && (t.kind==='new' || (t.kind==='mixed' && (t.n>2 || s.fresh!==0 && s.flash)))),'No new material before an exam: '+note);
    if (minutes>=30 && usable.length>1) assert.ok(ids(tasks).length>1,'At least two subjects: '+note);
    if (usable.some(s=>s.questions && !near(s))) assert.ok(sum(tasks)>=minutes-9,'Too much time left over: '+note);
  }
  console.log('PASS plans fit the time, put reviews first and drop finished subjects');

  const mine = ['math-aa','physics','chemistry','economics'];
  // Nothing practised: every subject still gets a turn.
  for (const [minutes,gap] of [[15,4],[30,2],[60,1]]) {
    const last = Object.fromEntries(mine.map(id=>[id,-1]));
    for (let d=0;d<8;d++) {
      for (const id of ids(plan({subjects:mine.map(id=>fact(id)),minutes,now:at('2027-01-02T10:00')+d*day}))) {
        assert.ok(d-last[id]<=gap,`${id} waited ${d-last[id]} days at ${minutes} minutes`);
        last[id] = d;
      }
    }
    assert.ok(Object.values(last).every(d=>7-d<gap));
  }
  // The student follows the plan each day.
  const idle = {};
  for (let d=0;d<8;d++) {
    const tasks = plan({subjects:mine.map(id=>fact(id,{idle:idle[id] ?? null,seen:id in idle})),minutes:15,now:at('2027-01-02T10:00')+d*day});
    for (const id of mine) if (id in idle) idle[id]++;
    for (const id of ids(tasks)) idle[id] = 1;
    if (d>=3) assert.ok(mine.every(id=>idle[id]<=4),JSON.stringify(idle));
  }
  console.log('PASS every subject comes round within a few days');

  const mistakes = plan({subjects:[fact('physics',{due:3,mistakes:3,seen:true,idle:2}),fact('chemistry',{flashDue:8,seen:true,idle:2})],minutes:30,now:start});
  assert.deepEqual([mistakes[0].kind,mistakes[0].subject,mistakes[0].why],['review','physics','3 mistakes are due']);
  assert.deepEqual([mistakes[1].kind,mistakes[1].why],['flash','8 are due']);
  // Economics Paper 2 is on 11 January.
  const eve = plan({subjects:mine.map(id=>fact(id,{due:id==='economics' ? 2 : 0,flashDue:10,seen:true,idle:1})),minutes:30,now:at('2027-01-10T10:00')});
  assert.deepEqual(eve.slice(0,1).map(t=>[t.subject,t.kind]),[['economics','flash']],'A whole essay does not fit in 30 minutes');
  const physicsEve = plan({subjects:mine.map(id=>fact(id,{due:id==='physics' ? 2 : 0,flashDue:10,seen:true,idle:1})),minutes:30,now:at('2027-01-12T17:00')});
  assert.ok(physicsEve.some(t=>t.subject==='physics' && t.kind==='review'));
  const long = plan({subjects:mine.map(id=>fact(id,{seen:true,idle:1})),minutes:90,now:at('2027-01-08T10:00')});
  assert.ok(long.some(t=>t.subject==='economics' && t.kind==='mixed' && t.n===1),'A long session has room for one essay');
  assert.match(eve[0].why,/^Exam tomorrow/);
  assert.ok(!eve.some(t=>t.subject==='economics' && t.kind==='mixed'));
  const share = now => sum(plan({subjects:[fact('economics',{seen:true,idle:1}),fact('math-aa',{seen:true,idle:1,exams:[]})],minutes:60,now}).filter(t=>t.subject==='economics'));
  assert.ok(share(at('2027-01-08T10:00'))>=share(at('2026-12-10T10:00')),'A close exam gets more time');
  const weak = plan({subjects:[fact('physics',{weak:0.9,idle:1}),fact('biology',{weak:0,idle:1,flash:true})],minutes:60,now:start});
  assert.ok(sum(weak.filter(t=>t.subject==='physics'))>sum(weak.filter(t=>t.subject==='biology')),'A weak subject gets more time');
  const after = plan({subjects:mine.map(id=>fact(id)),minutes:30,now:at('2027-02-10T10:00')});
  assert.ok(ids(after).length>1 && after.every(t=>!/Exam/.test(t.why)),'Practice goes on after the last exam');
  const fifteenth = plan({subjects:mine.map(id=>fact(id)),minutes:60,now:at('2027-01-15T08:00')});
  assert.deepEqual(ids(fifteenth).sort(),['chemistry','economics']);
  assert.deepEqual(plan({subjects:[],minutes:30,now:start}),[]);
  console.log('PASS mistakes, exam eve, weak subjects and the days after the exams');
}

const prefix = 'mathfolio.progress.v1.';
const token = (subject,level) => w.IBfolioScopes.encode({subject,level,name:mocks.name,subtopics:mocks.plans[subject+'/'+level].topics,sourceType:'past-paper'});
const scopes = (list,lead=prefix+'scope.') => Object.fromEntries(list.map(x=>x.split('/')).map(([s,l])=>[lead+'mocks2027.auto.'+s,token(s,l)]));
const four = ['math-aa/sl','physics/hl','chemistry/sl','economics/hl'];
// One saved exam result, answered some days ago and due by now unless it was right.
const result = (id,rating,time) => ({[prefix+'review.'+id]:review.pack(review.rate(undefined,{rating,sure:true},id,time))});
const cards = (subject,code,ns,rating,time) => ({[prefix+'flash.'+flash.key(subject,code)]:ns.map(n=>flash.pack(n,flash.review(undefined,rating,n,time,0))).join(';')});
const numbers = n => Array.from({length:n},(_,i)=>i+1);
// Save results as another tab would, then let the page notice.
const answer = (p,items) => p.evaluate(items=>{
  for (const [k,v] of Object.entries(items)) localStorage.setItem(k,v);
  document.dispatchEvent(new Event('visibilitychange'));
},items);
const titles = p => p.$$eval('#today-tasks a.btn',list=>list.map(x=>x.getAttribute('aria-label')).filter(Boolean));
const next = p => p.locator('.today-next a');
const ready = p => p.waitForFunction(()=>{
  const facts = JSON.parse(localStorage.getItem('mathfolio.today'))?.day?.facts;
  return document.querySelector('#today-tasks')?.textContent && facts?.every(f=>f.fresh!==null || ['biology','ess'].includes(f.id));
});
const pick = async (p,n) => {await p.locator(`.today-time label:has([value="${n}"])`).click();};
// Pictures for a person to look at: both sizes and both themes.
async function shoot(p,name) {
  if (!shots) return;
  const size = p.viewportSize();
  for (const width of [390,1280]) for (const theme of ['light','dark']) {
    await p.setViewportSize({width,height:width<700 ? 844 : 900});
    await p.evaluate(theme=>{document.documentElement.dataset.theme=theme;},theme);
    await p.waitForTimeout(250);
    await fits(p,name+' at '+width);
    await p.screenshot({path:`${shots}/${name}-${width}-${theme}.png`,fullPage:true});
  }
  await p.setViewportSize(size);
}

async function work(browser) {
  const now = at('2027-01-04T10:00'), old = now-6*day;
  const wrong = ['phys-a','phys-b','phys-c'].map(id=>result(id,1,old));
  const p = await open(browser,{hash:'#/today',time:'2027-01-04T10:00',storage:Object.assign({},scopes(four),...wrong,cards('chemistry','S1.1',numbers(10),1,old),
    cards('physics','A.1',[1,2,3,4],1,old),cards('economics','1.1',[1,2,3,4],3,now-day))});
  await ready(p);
  assert.equal(await p.locator('#today h1').innerText(),'Today');
  assert.match(await p.locator('#today-date').innerText(),/Monday,? 4 January/);
  assert.ok(await p.locator('[name=today-minutes][value="30"]').isChecked());
  assert.equal(await p.locator('#today-tasks .btn.primary').count(),1);
  const first = await titles(p);
  assert.match(first[0],/^Start Physics HL: \d exam questions? to try again$/);
  assert.match(await p.locator('.today-next').innerText(),/3 mistakes are due/);
  assert.match(await next(p).getAttribute('href'),/^#\/practice\/physics\/hl\?mode=review&n=\d$/);
  const mixed = await p.$$eval('#today-tasks a[href*="mode=mixed"]',list=>list.map(x=>x.getAttribute('href')));
  assert.ok(mixed.length && mixed.every(x=>/^#\/practice\/[a-z-]+\/[sh]l\?mode=mixed&n=\d+&topics=mocks$/.test(x)));
  assert.match(await p.locator('#today-exams').innerText(),/Next exam in 7 days/);
  assert.match(await p.locator('#today-weak').innerText(),/Weakest topics/);
  const weak = await p.$$eval('#today-weak a',list=>list.map(x=>IBfolioScopes.decode(new URLSearchParams(x.hash.split('?')[1]).get('scope'))));
  assert.deepEqual(weak.map(x=>[x.subject,x.level,...x.subtopics].join()).sort(),['chemistry,sl,S1.1','physics,hl,A.1']);
  await shoot(p,'plan');

  // The same plan after a reload, and after trying another length.
  await p.reload(); await ready(p);
  assert.deepEqual(await titles(p),first);
  await p.locator('[name=today-minutes][value="30"]').focus();
  await p.keyboard.press('ArrowRight');
  assert.ok((await titles(p)).length>first.length);
  assert.equal(await p.evaluate(()=>document.activeElement.value),'60','Focus stays on the time');
  await p.reload(); await ready(p);
  assert.ok(await p.locator('[name=today-minutes][value="60"]').isChecked());
  await pick(p,30);
  assert.deepEqual(await titles(p),first);
  assert.equal((await p.evaluate(()=>document.querySelector('#today-status').textContent)).split(',')[0],first.length+' tasks');

  // Two of three mistakes answered, one in another tab: progress shows and nothing else moves.
  await p.evaluate(()=>{document.querySelector('.today-task a').focus();scrollTo(0,150);});
  const focused = await p.evaluate(()=>document.activeElement.dataset.key);
  const total = +first[0].match(/: (\d)/)[1];
  assert.ok(total>1,'This case needs a review task of two or more');
  await answer(p,result('phys-a',3,now));
  await p.locator('.today-next progress').waitFor();
  assert.match(await p.locator('.today-next').innerText(),new RegExp(`1 of ${total} done`));
  assert.match(await next(p).getAttribute('href'),new RegExp(`n=${total-1}$`));
  assert.equal(await p.evaluate(()=>document.activeElement.dataset.key),focused,'Focus stays on the same task');
  assert.equal(await p.evaluate(()=>scrollY),150);
  assert.deepEqual((await titles(p)).slice(1),first.slice(1));
  await shoot(p,'progress');
  await answer(p,Object.assign({},result('phys-b',1,now),result('phys-c',2,now)));
  await p.waitForFunction(()=>/^1 of/.test(document.querySelector('#today-status').textContent));
  assert.match((await titles(p))[0],/flash questions/);
  await p.reload(); await ready(p);
  assert.match(await p.locator('#today-status').innerText(),/^1 of \d done, about \d+ minutes left\.$/);

  // A real flash session, then back.
  const task = (await titles(p))[0];
  await next(p).click();
  await p.locator('#flash-question').waitFor();
  for (let i=0;i<2;i++) {
    const choice = p.locator('[data-action=flash-answer]').first();
    if (await choice.count()) {await choice.click();await p.click('[data-action=flash-next]');}
    else {await p.click('[data-action=flash-show]');await p.locator('[data-action=flash-rate]').nth(2).click();}
  }
  await p.goBack(); await ready(p);
  assert.equal((await titles(p))[0],task.replace('Start','Continue'));
  assert.match(await p.locator('.today-next').innerText(),/2 of \d+ done/);
  console.log('PASS the plan stays put, counts saved answers and moves on');

  // Finish everything.
  const extra = {};
  for (const [id,pre] of [['math-aa','2024-'],['physics','phys-'],['chemistry','chem-'],['economics','econ-']]) {
    for (let i=0;i<8;i++) Object.assign(extra,result(pre+'done'+i,3,now));
    for (const [code,ns] of [[{'math-aa':'SL 1.2',physics:'A.2',chemistry:'S1.2',economics:'1.2'}[id],numbers(30)]]) Object.assign(extra,cards(id,code,ns,3,now));
  }
  await answer(p,extra);
  await p.locator('.today-finished').waitFor();
  assert.equal(await p.locator('#today-tasks .btn.primary').count(),0);
  assert.equal(await p.locator('#today-status').innerText(),'');
  await shoot(p,'finished');
  await p.goto(url+'#/'); await p.locator('#today-card .panel').waitFor();
  assert.match(await p.locator('#today-card').innerText(),/plan is done/);
  await p.goBack(); await ready(p);
  await p.click('[data-action=today-more]');
  const more = await titles(p);
  assert.ok(more.length && more.every(x=>x.startsWith('Start')));
  assert.ok(await p.evaluate(()=>document.activeElement.matches('.today-next a')),'Focus moves to the new task');
  await p.reload(); await ready(p);
  assert.deepEqual(await titles(p),more);
  await pick(p,90);
  assert.ok(await p.locator('.today-task').count()>0);
  console.log('PASS finished day and a bit more');
}
async function days(browser) {
  const dates = ['2027-01-04','2027-01-05','2027-01-06'], seen = new Set();
  await Promise.all(dates.map(async date=>{
    const p = await open(browser,{hash:'#/today',time:date+'T10:00',storage:scopes(four)});
    await ready(p);
    for (const t of await titles(p)) seen.add(t.match(/Start (.+?) [SH]L/)[1]);
    await p.context().close();
  }));
  assert.equal(seen.size,4,[...seen].join());

  // A task that cannot be done today gets out of the way and stays away.
  const stuck = await open(browser,{hash:'#/today',time:'2027-01-04T10:00',storage:Object.assign({},scopes(four),result('phys-gone',1,at('2026-12-30T10:00')))});
  await ready(stuck);
  const before = await titles(stuck);
  await stuck.click('[data-action=today-skip]');
  const later = await titles(stuck);
  assert.equal(later.length,before.length-1);
  assert.equal(later[0],before[1]);
  assert.ok(await stuck.evaluate(()=>document.activeElement.matches('.today-next a')));
  await stuck.reload(); await ready(stuck);
  assert.deepEqual(await titles(stuck),later);
  for (let n=later.length;n;n--) await stuck.click('[data-action=today-skip]');
  assert.match(await stuck.locator('.today-finished').innerText(),/Nothing left for today/);
  await stuck.click('[data-action=today-more]');
  assert.ok((await titles(stuck)).length);

  // A saved plan from yesterday is replaced while the page stays open.
  const night = await open(browser,{hash:'#/today',time:'2027-01-05T03:30',storage:scopes(four)});
  await ready(night);
  assert.match(await night.locator('#today-date').innerText(),/4 January/,'Before four in the morning it is still the same day');
  await night.clock.setFixedTime(new Date('2027-01-05T09:00'));
  await answer(night,{});
  await night.waitForFunction(()=>/5 January/.test(document.querySelector('#today-date').textContent));
  console.log('PASS several days in the browser');
}
async function examWeek(browser) {
  const show = async (time,name) => {
    const p = await open(browser,{hash:'#/today',time,storage:Object.assign({},scopes(four),cards('economics','1.1',numbers(12),3,at('2027-01-08T10:00')))});
    await ready(p);
    await shoot(p,name);
    return p;
  };
  const [eve,middle,after] = await Promise.all([show('2027-01-10T10:00','eve'),show('2027-01-13T12:00','exam-week'),show('2027-02-10T10:00','after')]);
  assert.match((await titles(eve))[0],/Economics HL: \d+ flash/);
  assert.match(await eve.locator('.today-next').innerText(),/Exam tomorrow/);
  assert.match(await eve.locator('#today-exams').innerText(),/Next exam tomorrow/);
  // Physics Paper 2 ended at 11:00. Maths is at 14:00 today.
  const text = await middle.locator('#today-exams').innerText();
  assert.match(text,/Next exam today/);
  assert.doesNotMatch(text,/Physics HL\s+Paper 2/);
  assert.match(text,/Physics HL\s+Paper 1/);
  assert.equal(await middle.locator('#today-tasks a[href*="mode=mixed"]').count(),0,'Every subject has an exam today or tomorrow');
  assert.equal((await after.locator('#today-exams').innerText()).trim(),'');
  assert.ok((await titles(after)).length>1);
  console.log('PASS exam eve, exam week and after the exams');
}
async function newStudent(browser) {
  const p = await open(browser,{hash:'#/today',time:'2027-01-04T10:00'});
  await p.locator('#today a[href="#/mocks-2027"]').waitFor();
  assert.equal(await p.locator('#today-tasks').count(),0);
  assert.equal(await p.locator('#today .btn.primary').count(),1);
  await shoot(p,'no-subjects');
  await p.goto(url+'#/');
  await p.locator('#mocks-card .btn').waitFor();
  assert.equal((await p.locator('#today-card').innerHTML()).trim(),'');

  // Subjects already opened are enough for a first plan, without exam dates.
  const used = await open(browser,{hash:'#/today',time:'2027-01-04T10:00',storage:Object.assign({[prefix+'lastCourse']:'physics/hl'},result('bio-x',1,at('2026-12-30T10:00')))});
  await ready(used);
  assert.match((await titles(used))[0],/Biology SL: 1 exam question to try again/);
  assert.ok((await titles(used)).some(x=>/Physics HL/.test(x)));
  assert.equal((await used.locator('#today-exams').innerText()).trim(),'');
  assert.ok((await used.$$eval('#today-tasks a[href*="mode=mixed"]',list=>list.map(x=>x.href))).every(x=>!x.includes('topics=')));
  assert.match(await used.locator('#today-note').innerText(),/Choose your subjects/);
  await shoot(used,'opened-subjects');

  const none = await open(browser,{hash:'#/today',time:'2027-01-04T10:00',storage:scopes(['ess/sl','business-management/hl'])});
  await none.locator('#today-exams h2').waitFor();
  assert.match(await none.locator('#today').innerText(),/no questions for your subjects yet/);
  await shoot(none,'no-questions');

  // Damaged or blocked storage must not stop the page.
  const broken = await open(browser,{hash:'#/today',time:'2027-01-04T10:00',storage:{...scopes(four),'mathfolio.today':'{"minutes":"x","day":{"facts":5}}'}});
  await ready(broken);
  assert.ok((await titles(broken)).length>1);
  console.log('PASS no subjects, opened subjects, subjects without questions and damaged storage');
}
async function landing(browser) {
  const p = await open(browser,{time:'2027-01-04T10:00',storage:scopes(four)});
  await p.locator('#today-card .btn.primary').waitFor();
  const start = await p.locator('#today-card .btn.primary').getAttribute('href');
  await fits(p,'Landing card');
  await shoot(p,'landing');
  await p.click('#today-card a[href="#/today"]');
  await ready(p);
  assert.equal(await next(p).getAttribute('href'),start,'The card and the page agree');
  const task = await p.locator('.today-next a').getAttribute('data-key');
  await p.goto(url+'#/');
  await answer(p,Object.assign({},...['math-aa','physics','chemistry','economics'].flatMap(id=>numbers(12).map(i=>
    result(({'math-aa':'2024-',physics:'phys-',chemistry:'chem-',economics:'econ-'})[id]+'n'+i,3,at('2027-01-04T10:00')))))) ;
  await p.waitForFunction(start=>document.querySelector('#today-card .btn.primary')?.getAttribute('href')!==start,start);
  await p.goto(url+'#/today'); await ready(p);
  assert.notEqual(await next(p).count() && await next(p).getAttribute('data-key'),task);
  const small = await open(browser,{hash:'#/today',viewport:{width:320,height:640},time:'2027-01-12T10:00',storage:scopes(four)});
  await ready(small);
  await fits(small,'Today at 320');
  console.log('PASS landing card and small phones');
}
async function account(browser) {
  const marks = Object.fromEntries(Object.entries(scopes(four,'scope.')).map(([key,value])=>[key,{key,value,time:1,id:key}]));
  const p = await open(browser,{account:'a1',marks,hash:'#/today',time:'2027-01-04T10:00'});
  await ready(p);
  assert.ok((await titles(p)).length>1);
  assert.match(await p.evaluate(()=>JSON.parse(localStorage.getItem('mathfolio.today')).day.key),/^a1 /);
  assert.equal(await p.locator('[data-action=today-schedule]').count(),0);
  // sync.js adds its button after sign-in, for some accounts only.
  await p.evaluate(()=>{
    const b = document.createElement('button');
    b.id = 'schedule-button';
    b.onclick = ()=>{window.opened = true;};
    document.querySelector('#account-button').before(b);
  });
  await p.click('[data-action=today-schedule]');
  assert.ok(await p.evaluate(()=>window.opened));
  await shoot(p,'schedule');
  await p.evaluate(()=>document.querySelector('#schedule-button').remove());
  await p.locator('[data-action=today-schedule]').waitFor({state:'detached'});
  console.log('PASS signed-in plan and My Schedule');
}
checkPlan();
if (process.argv.includes('--plan')) return;
(async()=>{
  const browser = await launch();
  try {
    const results = await Promise.allSettled([work,days,examWeek,newStudent,landing,account].map(test=>test(browser)));
    const failed = results.filter(r=>r.status==='rejected');
    for (const f of failed) console.error(f.reason);
    assert.deepEqual(errors,[]);
    assert.equal(failed.length,0);
  } finally { await browser.close(); }
})().catch(err=>{console.error(err,errors);process.exitCode=1;});
