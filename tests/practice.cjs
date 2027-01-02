// Practice page: choosing questions, answering, reviews, learning a method and naming the method.
// Run: node tests/practice.cjs (add --data to check only how questions are chosen)
const fs = require('node:fs'), assert = require('node:assert/strict');
const {launch,open,fits,url,errors,file} = require('./browser.cjs');
global.window = {};
for (const name of ['flash.js','study/review.js','study/practice.js']) require(file(name));
const review = window.IBfolioReview, flash = window.IBfolioFlash, logic = window.IBfolioPages.practice.logic;
const day = 86400000, prefix = 'mathfolio.progress.v1.review.';
function bank(id) {
  const name = [`data/${id}/all_problems.json`,'data/all_problems.json'].map(file).find(fs.existsSync);
  const raw = JSON.parse(fs.readFileSync(name));
  return (raw.problems || raw).filter(p=>p.sourceType==='past-paper' && p.syllabus2025Fit!=='retired');
}
const banks = Object.fromEntries(['math-aa','physics','chemistry','biology','economics'].map(id=>[id,bank(id)]));
const sl = id => banks[id].filter(p=>p.level!=='HL');
const packed = (rating,due,sure=true) => review.pack({s:3,d:5,last:Date.now()-5*day,due,rating,sure});

function choosing() {
  const fake = (id,subtopic,more={}) => ({id,subtopic,archetype:'M '+subtopic,topic:1,marks:5,difficulty:'Easy',statementLatex:'Question '+id,parts:[],options:[],steps:[{},{},{}],...more});
  const repeats = list => list.filter((p,i)=>i && p.subtopic===list[i-1].subtopic).length;
  for (let i=0;i<50;i++) {
    const two = logic.pick([1,2,3,4,5,6].map(n=>fake('a'+n,'A')).concat(fake('b1','B'),fake('b2','B')),5);
    assert.equal(two.length,5);
    assert.equal(repeats(two),0,'Two subtopics alternate');
  }
  assert.deepEqual(logic.spaced(['A','A','A','B','B'].map((c,i)=>fake(i,c))).map(p=>p.subtopic).join(''),'ABABA');
  for (const [id,name] of [['physics','phys-sl-2022-May-P1-TZ1-Q6'],['physics','phys-sl-2022-November-P1-TZ0-Q28'],['physics','phys-sl-2023-May-P1-TZ2-Q7'],
    ['physics','phys-sl-2024-May-P1-TZ1-Q29'],['biology','bio-sl-2023-May-P1-TZ1-Q23'],['biology','bio-hl-2023-May-P1-TZ1-Q15']]) {
    const p = banks[id].find(x=>x.id===name);
    assert.ok(p && !logic.usable(p) && !logic.pick([p],5).length && !logic.dueList([p],()=>({due:0})).length,name+' stays out of practice');
  }
  const list = ['A','B','C','D'].flatMap(c=>[1,2,3].map(n=>fake(c+n,c))), now = Date.now();
  // One question per subtopic was answered today, and subtopic A went badly.
  const result = p => p.id.endsWith('1') ? {rating:p.subtopic==='A' ? 1 : 3,last:now-3600000,due:now+day} : undefined;
  assert.deepEqual([...logic.weakTopics(list,result)],['A']);
  let weak = 0;
  for (let i=0;i<200;i++) {
    const set = logic.pick(list,2,{result,now});
    assert.ok(set.every(p=>!result(p)),'Questions answered today wait');
    weak += set.some(p=>p.subtopic==='A');
  }
  assert.ok(weak>130,'Weak subtopics come up more often');
  assert.ok(!logic.pick([fake('x','A',{msAvailable:false})],5).length,'No markscheme, no question');
  assert.equal(logic.distinct([fake('1','A',{statementLatex:'Same'}),fake('2','A',{statementLatex:'Same'})]).length,1);
  for (const [id,rate] of [['math-aa',1.1],['physics',1.6],['chemistry',1.6],['biology',1.6],['economics',2.6]]) {
    const minutes = p => p.marks*rate;
    for (let i=0;i<5;i++) {
      const set = logic.pick(sl(id),5,{minutes});
      assert.equal(repeats(set),0);
      assert.ok(set.length===1 || set.reduce((n,p)=>n+minutes(p),0)<=120,id+' stays under two hours');
      assert.equal(set.length,id==='economics' ? 2 : 5);
      if (!['math-aa','economics'].includes(id)) assert.ok(set.some(p=>p.options?.length) && set.some(p=>!p.options?.length),'Short and written questions');
    }
    const methods = logic.methods(sl(id));
    assert.ok(methods.size>=15,id);
    for (const all of methods.values()) {
      const steps = logic.stages(all);
      assert.equal(new Set(steps.map(x=>x.p.id)).size,steps.length);
      assert.equal(steps.at(-1).kind,'alone');
      assert.ok(steps.every(({p})=>p.steps.length>=3 && !p.options?.length));
    }
    for (const {p,names} of logic.namingSet(sl(id),sl(id),20)) {
      assert.equal(new Set(names).size,4);
      assert.ok(names.includes(p.archetype) && names.every(name=>banks[id].some(x=>x.archetype===name)));
      assert.ok(!(p.statementLatex+JSON.stringify(p.parts)).toLowerCase().includes(p.archetype.toLowerCase()));
    }
  }
  // Repeating a method ends on a question that has not been answered yet.
  const many = [1,2,3,4,5,6].map(n=>fake(String(n),'A',{marks:n}));
  assert.deepEqual(logic.stages(many).map(x=>x.p.id+x.kind),['1full','2last','3first','4alone']);
  assert.equal(logic.stages(many,p=>p.id==='4' && {rating:3})[3].p.id,'5');
  assert.deepEqual(logic.stages(many.slice(0,3)).map(x=>x.kind),['full','last','alone']);
  console.log('PASS choosing questions, stages and method names in all five subjects');
}

const act = (p,name,value) => p.click(`[data-action=practice-${name}]${value===undefined ? '' : `[data-value="${value}"]`}`);
const results = p => p.evaluate(prefix=>Object.fromEntries(Object.entries(localStorage).filter(([k])=>k.startsWith(prefix)).map(([k,v])=>[k.slice(prefix.length),v])),prefix);
const question = p => p.locator('#practice-question').waitFor();
// The question on screen, found by its source line.
async function shown(p,id) {
  const source = await p.locator('.practice-meta span').first().innerText();
  const found = banks[id].filter(x=>x.source===source);
  const body = (await p.locator('.statement').innerText()).replace(/\W/g,'');
  const q = found.length<2 ? found[0] : found.find(x=>body.includes((x.statementLatex || x.parts[0].promptLatex).replace(/\W/g,'').slice(0,40)));
  assert.ok(q,'On screen: '+source);
  return q;
}
const focused = p => p.evaluate(()=>document.activeElement.id);

async function hub(browser) {
  const p = await open(browser,{hash:'#/practice',storage:{[prefix+'chem-sl-x']:packed(1,Date.now()-day),[prefix+'chem-sl-y']:packed(3,Date.now()+day)}});
  await p.locator('#practice h1').waitFor();
  assert.equal(await p.locator('.flash-subjects>section').count(),5,'Only subjects with questions');
  assert.match(await p.locator('[data-subject=chemistry]').innerText(),/1 to review[\s\S]*2 answered/);
  assert.match(await p.locator('[data-subject=physics]').innerText(),/Nothing to review yet/);
  for (const to of ['#/flash','#/mocks-2027','#/today']) assert.ok(await p.locator(`.practice-more a[href="${to}"]`).isVisible());
  await fits(p,'Hub');
  await p.locator('[data-subject=chemistry] label').nth(1).click();
  assert.equal(await p.locator('[data-subject=chemistry] a').first().getAttribute('href'),'#/practice/chemistry/hl');
  assert.equal(await p.evaluate(()=>document.activeElement.value),'hl','Focus stays on the level');
  assert.equal(await p.evaluate(()=>JSON.parse(localStorage.getItem('mathfolio.flash')).levels.chemistry),'hl');
  // Mock subjects come first.
  await p.goto(url+'#/mocks-2027');
  await p.locator('[data-mock-level=economics][value=sl]').click({force:true});
  await p.click('[data-action=mocks-topics]');
  await p.click('[data-action=mocks-save]');
  await p.goto(url+'#/practice');
  await p.locator('.flash-subjects').waitFor();
  assert.equal(await p.locator('.flash-subjects>section').first().getAttribute('data-subject'),'economics');
  await p.goto(url+'#/practice/latin/sl');
  await p.waitForFunction(()=>location.hash==='#/practice');

  // A subject that cannot load offers another try.
  await p.context().route(/data\/physics\/(bundle|all_problems)/,r=>r.abort());
  await p.goto(url+'#/practice/physics');
  await p.locator('[data-action=retry]').waitFor();
  await p.context().unroute(/data\/physics\/(bundle|all_problems)/);
  await p.click('[data-action=retry]');
  await p.locator('.practice-modes').waitFor();
  assert.equal(new URL(p.url()).hash,'#/practice/physics/sl');
  assert.equal(await p.locator('.practice-mode').count(),4);
  assert.ok(await p.locator('[data-practice-set=topics][value=mocks]').isChecked());
  await p.locator('label:has([data-practice-set=topics][value=all])').click();
  await p.locator('label:has([data-practice-set=n][value="3"])').click();
  assert.match(await p.locator('.practice-mode').nth(1).getAttribute('href'),/topics=all&n=3/);
  assert.match(await p.locator('.practice-mode').nth(1).innerText(),/3 questions, about \d+ min/);
  await fits(p,'Subject');
  // A result from another tab updates the page.
  const tab = await p.context().newPage();
  await tab.goto(url+'#/practice');
  await tab.evaluate(([k,v])=>localStorage.setItem(k,v),[prefix+sl('physics')[0].id,packed(1,Date.now()-day)]);
  await p.locator('.practice-mode').first().filter({hasText:'1 due now'}).waitFor();
  console.log('PASS hub, levels, mock subjects first, failed loading and topic choice');
}

async function choice(browser) {
  const p = await open(browser,{hash:'#/practice/physics/sl?mode=mixed&n=5&topics=all'});
  await question(p);
  assert.match(await p.locator('.flash-head').innerText(),/1 of 5/);
  assert.ok(await p.locator('header').isHidden());
  const seen = [];
  let wrong = false;
  for (let i=1;i<=5;i++) {
    const q = await shown(p,'physics');
    seen.push(q);
    assert.equal(await p.locator('.practice-reveal').count(),0,'The topic stays hidden');
    assert.ok(!(await p.locator('#practice').innerText()).includes(q.archetype) || logic.givesAway(q));
    assert.equal(await focused(p),'practice-question');
    await fits(p,'Question');
    if (i===2) {
      // Another tab changes progress: the question stays.
      const tab = await p.context().newPage();
      await tab.goto(url+'#/practice');
      await tab.evaluate(()=>localStorage.setItem('mathfolio.progress.v1.saved.2025-May-P2-1-Q4','1'));
      await p.waitForTimeout(150);
      await tab.close();
      assert.equal(await shown(p,'physics'),q);
      assert.match(await p.locator('.flash-head').innerText(),/2 of 5/);
    }
    if (q.options?.length) {
      assert.ok(await p.isDisabled('[data-action=practice-sure][data-value="1"]'));
      const other = q.options.find(o=>o.label!==q.correctOption).label;
      await act(p,'pick',q.correctOption);
      await act(p,'pick',other);
      assert.equal(Object.keys(await results(p)).length,i-1,'Choosing does not save');
      await act(p,'sure',1);
      const saved = review.unpack((await results(p))[q.id]);
      assert.deepEqual([saved.rating,saved.sure],[1,true]);
      assert.equal(flash.daysBetween(Date.now(),saved.due),1,'A confident mistake comes back tomorrow');
      assert.match(await p.locator('#practice-feedback').innerText(),/Not quite[\s\S]*second look[\s\S]*tomorrow/);
      assert.equal(await p.locator('.options .correct').getAttribute('data-value'),q.correctOption);
      assert.equal(await p.locator('.result-row').count(),0);
      wrong = true;
    } else {
      await act(p,'sure',0);
      await act(p,'rate',2);
    }
    assert.ok((await p.locator('.practice-reveal').innerText()).includes(q.archetype.slice(0,12)));
    await fits(p,'Answer');
    await act(p,'next');
  }
  assert.ok(wrong,'The set had a multiple choice question');
  assert.ok(seen.every((q,i)=>!i || q.subtopic!==seen[i-1].subtopic));
  assert.deepEqual(Object.keys(await results(p)).sort(),seen.map(q=>q.id).sort());
  assert.equal(await p.locator('ol.practice-results li').count(),5);
  assert.match(await p.locator('.practice-end').innerText(),/0 of 5 right[\s\S]*Topics to go over again/);
  await fits(p,'End');
  await act(p,'again');
  await p.locator('.practice-meta').waitFor();
  assert.ok(!seen.includes(await shown(p,'physics')),'A new set starts with another question');
  await p.click('.flash-head a');
  await p.locator('.practice-modes').waitFor();
  assert.ok(await p.locator('header').isVisible());
  console.log('PASS mixed set from a cold link, confident mistake, hidden topics and another set');
}

async function written(browser) {
  const p = await open(browser,{hash:'#/practice/math-aa/sl?mode=mixed&n=2',viewport:{width:1280,height:900}});
  await question(p);
  const q = await shown(p,'math-aa');
  assert.match(await p.locator('#practice-note').innerText(),/on paper/);
  assert.equal(await p.locator('.step').count(),0);
  await p.keyboard.press('Enter');
  assert.equal(await p.locator('#practice-solution .step').count(),q.steps.length);
  assert.equal(Object.keys(await results(p)).length,0,'Nothing is saved before the rating');
  assert.equal(await p.locator('[data-action=practice-next]').count(),0);
  await p.keyboard.press('Enter');
  assert.equal(Object.keys(await results(p)).length,0,'Enter does not guess a rating');
  await p.keyboard.press('3');
  let saved = review.unpack((await results(p))[q.id]);
  assert.deepEqual([saved.rating,saved.sure],[3,true]);
  // A corrected rating replaces the first one and does not count as a second review.
  await act(p,'rate',1);
  saved = review.unpack((await results(p))[q.id]);
  const once = review.unpack(review.pack(review.rate(undefined,{rating:1,sure:true},q.id,Date.now())));
  assert.deepEqual([saved.rating,saved.s,saved.d],[1,once.s,once.d]);
  assert.match(await p.locator('#practice-note').innerText(),/second look[\s\S]*tomorrow/);
  assert.ok(await p.evaluate(id=>localStorage.getItem('mathfolio.progress.v1.done.'+id)==='1',q.id));
  await p.evaluate(()=>document.querySelector('#practice-question').focus());
  await p.keyboard.press('Enter');
  assert.match(await p.locator('.flash-head').innerText(),/2 of 2/);
  const second = await shown(p,'math-aa');
  await act(p,'sure',0);
  await act(p,'rate',3);
  saved = review.unpack((await results(p))[second.id]);
  assert.deepEqual([saved.rating,saved.sure],[3,false]);
  await act(p,'next');
  assert.match(await p.locator('ol.practice-results').innerText(),/No idea\.[\s\S]*Got it, not sure/);
  // Long essays do not fill a set of five.
  await p.goto(url+'#/practice/economics/hl?mode=mixed&n=5');
  await p.locator('.practice-meta').filter({hasText:/\d+ marks/}).waitFor();
  await p.waitForFunction(()=>/Economics/.test(document.querySelector('.flash-head').innerText));
  assert.match(await p.locator('.flash-head').innerText(),/1 of [12], about (1 h|2 h|\d+ min)/);
  assert.ok(!(await p.locator('.statement').innerText()).includes('###'));
  console.log('PASS written questions, keyboard, corrected rating and economics essays');
}

async function reviews(browser) {
  const [a,b,c,d] = [sl('physics').find(x=>x.options?.length),...sl('physics').filter(x=>!x.options?.length).slice(0,3)];
  const now = Date.now();
  const storage = {[prefix+a.id]:packed(1,now-3*day),[prefix+b.id]:packed(2,now-9*day),[prefix+c.id]:packed(3,now+4*day),[prefix+d.id]:packed(1,now-day),
    [prefix+'phys-gone-Q1']:packed(1,now-20*day)};
  const p = await open(browser,{hash:'#/practice/physics/sl?mode=review&n=2',storage});
  await question(p);
  assert.match(await p.locator('.flash-head').innerText(),/1 of 2/);
  assert.equal((await shown(p,'physics')).id,b.id,'Oldest first');
  assert.equal(await p.locator('.practice-reveal').count(),0);
  await act(p,'sure',1);
  await act(p,'rate',3);
  assert.ok(review.unpack((await results(p))[b.id]).due>now+day);
  await act(p,'next');
  assert.equal((await shown(p,'physics')).id,a.id);
  await act(p,'pick',a.correctOption);
  // Enter on the chosen option moves on.
  await p.keyboard.press('Enter');
  assert.match(await p.locator('#practice-feedback').innerText(),/Correct/);
  assert.equal(review.unpack((await results(p))[a.id]).rating,3);
  await act(p,'next');
  assert.match(await p.locator('[data-action=practice-again]').innerText(),/Review 1 more/);
  await act(p,'again');
  await p.locator('.practice-meta').waitFor();
  assert.equal((await shown(p,'physics')).id,d.id);
  await act(p,'sure',0);
  await act(p,'rate',1);
  assert.equal(flash.daysBetween(now,review.unpack((await results(p))[d.id]).due),2,'An expected mistake waits two days');
  await act(p,'next');
  await p.reload();
  await p.locator('.flash-finished').waitFor();
  assert.match(await p.locator('.flash-finished').innerText(),/Nothing to review[\s\S]*next question is due in \d days/);
  await fits(p,'Nothing due');
  await p.click('.flash-actions .primary');
  await p.locator('.practice-meta').waitFor();
  assert.match(new URL(p.url()).hash,/mode=mixed/);
  console.log('PASS reviews: oldest first, rescheduling, what is left and nothing due');
}

async function learn(browser) {
  const p = await open(browser,{hash:'#/practice/math-aa/sl?mode=learn&topics=all'});
  await p.locator('.practice-methods').first().waitFor();
  assert.equal(await p.locator('.practice-methods a').count(),logic.methods(sl('math-aa')).size);
  await fits(p,'Methods');
  await p.fill('[data-practice-search]','kinematics');
  assert.equal(await p.locator('.practice-methods a:visible').count(),1);
  await p.locator('.practice-methods a:visible').click();
  await p.locator('.practice-stage').waitFor();
  const ids = new Set();
  // Stage 1: one step at a time.
  let q = await shown(p,'math-aa');
  ids.add(q.id);
  assert.equal(await p.locator('.step').count(),0);
  for (let i=1;i<=q.steps.length;i++) {
    await act(p,'step');
    assert.equal(await p.locator('.step').count(),i);
    assert.match(await p.locator('#practice-note').innerText(),/Why does this step work/);
  }
  assert.equal(await p.locator('[data-action=practice-sure]').count(),0);
  await act(p,'next');
  // Stage 2: everything but the last step. Stage 3: only the first one.
  for (const hidden of ['last','rest']) {
    q = await shown(p,'math-aa');
    ids.add(q.id);
    assert.equal(await p.locator('.step').count(),hidden==='last' ? q.steps.length-1 : 1);
    assert.equal(await p.locator('.final').count(),0);
    await fits(p,'Stage');
    await act(p,'rest');
    assert.equal(await p.locator('.step').count(),q.steps.length);
    await act(p,'next');
  }
  assert.deepEqual(await results(p),{},'Guided stages are not saved');
  assert.equal(await p.evaluate(()=>Object.keys(localStorage).filter(k=>k.includes('.done.')).length),0);
  q = await shown(p,'math-aa');
  ids.add(q.id);
  assert.equal(ids.size,4);
  assert.equal(await p.locator('.step').count(),0);
  await act(p,'sure',1);
  await act(p,'rate',2);
  assert.deepEqual(Object.keys(await results(p)),[q.id]);
  await act(p,'next');
  assert.match(await p.locator('.practice-end').innerText(),/Method finished/);
  await p.goto(url+'#/practice/math-aa/sl?mode=learn&method=Nothing');
  await p.locator('.notice').filter({hasText:'Choose another'}).waitFor();
  console.log('PASS learning a method in four stages, with only the last one saved');
}

async function naming(browser) {
  const p = await open(browser,{hash:'#/practice/chemistry/hl?mode=method&topics=all'});
  await question(p);
  const methods = logic.methods(banks.chemistry);
  let good = 0, linked = false;
  for (let i=0;i<10;i++) {
    const q = await shown(p,'chemistry');
    const names = await p.locator('[data-action=practice-name]').evaluateAll(all=>all.map(b=>b.dataset.value));
    assert.equal(new Set(names).size,4);
    assert.ok(names.includes(q.archetype));
    assert.ok(!(await p.locator('.statement').innerText()).includes(q.archetype));
    if (!i) await fits(p,'Name the method');
    const right = i%2===0, at = names.findIndex(name=>(name===q.archetype)===right);
    await p.keyboard.press(String(at+1));
    assert.match(await p.locator('#practice-feedback').innerText(),right ? /Correct/ : /Not quite/);
    assert.equal(await p.locator('.options .correct').getAttribute('data-value'),q.archetype);
    assert.equal(await p.locator('#practice-feedback .practice-learn').count(),methods.has(q.archetype) ? 1 : 0);
    good += right;
    linked ||= methods.has(q.archetype);
    await p.keyboard.press('Enter');
  }
  assert.match(await p.locator('.practice-end').innerText(),new RegExp(`named ${good} of 10`));
  assert.ok(linked);
  assert.deepEqual(await results(p),{},'Naming is not saved');
  await fits(p,'Naming end');
  const to = p.locator('.practice-end .practice-learn').first();
  if (await to.count()) {
    await to.click();
    await p.locator('.practice-stage').waitFor();
  }
  console.log('PASS naming the method with the keyboard, without saving');
}

async function account(browser) {
  const marks = {};
  const p = await open(browser,{account:'a1',marks,hash:'#/practice/biology/sl?mode=mixed&n=1&topics=all'});
  await question(p);
  const q = await shown(p,'biology');
  if (q.options?.length) await act(p,'pick',q.options.find(o=>o.label!==q.correctOption).label);
  await act(p,'sure',1);
  if (!q.options?.length) await act(p,'rate',1);
  assert.deepEqual(await results(p),{},'Account results stay out of the guest store');
  await p.waitForFunction(()=>!Object.keys(localStorage).some(k=>k.startsWith('mathfolio.outbox.')),null,{timeout:15000});
  assert.equal(review.unpack(marks['review.'+q.id].value).rating,1);
  // Two days later on another device, a cold link opens the same question for review.
  const other = await open(browser,{account:'a1',marks,hash:'#/practice/biology/sl?mode=review',time:Date.now()+2*day});
  await other.locator('.practice-meta').waitFor();
  assert.equal((await shown(other,'biology')).id,q.id);
  console.log('PASS signed-in results reach a review on a second device');
}

(async()=>{
  choosing();
  if (process.argv.includes('--data')) return;
  const browser = await launch();
  try {
    await Promise.all([hub,choice,written,reviews,learn,naming,account].map(run=>run(browser)));
    assert.deepEqual(errors,[]);
  } finally { await browser.close(); }
})().catch(err=>{console.error(err,errors);process.exitCode=1;});
