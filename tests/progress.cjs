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
const filterButton = (p,key) => p.locator('#filters button[data-filter="'+key+'"]');
const choice = (p,key,value) => p.locator('#choices-'+key+' input[value="'+value+'"]');
async function checkFilters(browser) {
  const context = await profile(browser);
  const p = await tab(context);
  const resultCount = () => p.locator('.results-bar strong').innerText();
  const past = bank.problems.filter(q=>q.sourceType==='past-paper' && q.level!=='HL');
  assert.equal(await resultCount(),past.length+' questions');
  assert.equal(await p.locator('#filters .source-label').innerText(),'Past papers');
  assert.equal(await p.locator('[data-filter=sourceType], #choices-year input[value=QB]').count(),0);
  await act(p,'create-scope');
  assert.equal(await p.locator('#include-earlier').count(),0);
  assert.equal(await p.locator('#scope-count').innerText(),past.length+' questions');
  assert.equal(await p.locator('#scope-filters .source-label').innerText(),'Past papers');
  await p.keyboard.press('Escape');
  const legacy = await p.evaluate(()=>IBfolioScopes.encode({subject:'math-aa',level:'sl',sourceType:'questionbank'}));
  await p.goto(url+'#/math-aa/sl?scope='+legacy);
  await p.locator('#scope-banner strong').waitFor();
  assert.equal(await resultCount(),'0 questions');
  assert.match(await p.locator('#results .empty').innerText(),/only includes Questionbank items/);
  await p.goto(url+'#/physics/sl');
  await filterButton(p,'questionType').waitFor();
  const physics = JSON.parse(fs.readFileSync(file('data/physics/all_problems.json'))).problems;
  const sl = physics.filter(q=>q.level==='SL' && q.sourceType==='past-paper');
  let matches = sl;
  for (const [key,values] of Object.entries({
    year:['2026','2025','2024'],paper:['P1A','P2'],section:['A','B'],
    questionType:['mcq','short'],difficulty:['Medium','Hard']
  })) {
    await filterButton(p,key).click();
    assert.equal(await p.locator('.filter-options:visible').count(),1);
    for (const value of values) await choice(p,key,value).check();
    matches = matches.filter(q=>values.includes(String(q[key])));
    assert.equal(await resultCount(),matches.length+' questions');
    assert.equal(await choice(p,key,'').isChecked(),false);
  }
  await p.keyboard.press('Escape');
  assert.ok(await filterButton(p,'difficulty').evaluate(b=>document.activeElement===b));
  assert.equal(await p.locator('.filter-options:visible').count(),0);
  await filterButton(p,'year').click();
  await choice(p,'year','2026').uncheck();
  assert.equal(await resultCount(),matches.filter(q=>q.year!==2026).length+' questions');
  await choice(p,'year','').check();
  assert.equal(await p.locator('#choices-year input:checked').count(),1);
  await p.locator('#query').click();
  assert.equal(await p.locator('.filter-options:visible').count(),0);
  await act(p,'reset');
  assert.equal(await resultCount(),sl.length+' questions');
  await p.setViewportSize({width:360,height:720});
  await filterButton(p,'paper').click();
  const box = await p.locator('#choices-paper').boundingBox();
  assert.ok(box.x>=0 && box.x+box.width<=360);
  await choice(p,'paper','P1A').check();
  await choice(p,'paper','P2').check();
  assert.equal(await resultCount(),sl.filter(q=>['P1A','P2'].includes(q.paper)).length+' questions');
  await p.goto(url+'#/physics/hl');
  await filterButton(p,'levelFilter').click();
  await choice(p,'levelFilter','hl').check();
  assert.equal(await resultCount(),physics.filter(q=>q.level==='HL' && q.sourceType==='past-paper').length+' questions');
  await choice(p,'levelFilter','sl').check();
  assert.equal(await resultCount(),physics.filter(q=>q.sourceType==='past-paper').length+' questions');
  await context.close();
  console.log('PASS past papers, combined filters, reset, keyboard dismissal and mobile selection');
}
async function checkPhysicsScopes(browser) {
  const context = await profile(browser);
  const p = await context.newPage();
  p.on('pageerror',e=>errors.push(String(e)));
  await p.goto(url+'#/physics/hl');
  await act(p,'create-scope');
  const questions = JSON.parse(fs.readFileSync(file('data/physics/all_problems.json'))).problems;
  const old = questions.filter(q=>q.syllabus==='2016');
  const rules = await p.evaluate(()=>window.IBfolioPhysicsMatches);
  const codes = await p.evaluate(()=>IBfolioScopes.getAllSubtopics(IBfolioSubjects.get('physics'),'hl'));
  assert.deepEqual(Object.keys(rules),codes.filter(c=>/^[A-E]\./.test(c)));
  for (const rule of Object.values(rules)) {
    for (const [field,key] of [['subtopics','subtopic'],['archetypes','archetype'],['questions','id']]) {
      for (const value of rule[field]||[]) assert.ok(old.some(q=>q[key]===value),value);
    }
  }
  const scopeCount = () => p.locator('#scope-count').innerText();
  const earlier = p.locator('#include-earlier');
  const sub = code=>p.locator('.picker-subs input[value="'+code+'"]');
  const topic = name=>p.locator('.picker-topic').filter({hasText:name}).locator('button');
  assert.ok(await earlier.isChecked());
  assert.match(await p.locator('.picker-topic button').first().innerText(),/Theme A/);
  await act(p,'clear-all');
  await topic('Theme A').click();
  await sub('A.1').check();
  const motion = questions.filter(q=>['A.1','2.1'].includes(q.subtopic) || q.secondarySubtopics?.includes('2.1'));
  const exact = questions.filter(q=>q.subtopic==='A.1').length;
  assert.equal(await scopeCount(),motion.length+' questions');
  assert.match(await p.locator('#earlier-count').innerText(),new RegExp('^'+(motion.length-exact)+' questions'));
  await earlier.uncheck();
  assert.equal(await scopeCount(),exact+' questions');
  await earlier.check();
  await topic('2. Mechanics').click();
  await sub('2.1').check();
  assert.equal(await scopeCount(),motion.length+' questions');
  await sub('2.1').uncheck();
  await sub('A.4').check();
  const rigid = questions.filter(q=>q.subtopic==='A.4'||q.archetype==='Rigid Body Mechanics & Rotational Dynamics');
  assert.equal(await scopeCount(),motion.length+rigid.length+' questions');
  await sub('A.4').uncheck();
  await p.selectOption('#scope-filters [data-filter=paper]','P1');
  assert.equal(await scopeCount(),motion.filter(q=>q.paper==='P1').length+' questions');
  await p.selectOption('#scope-filters [data-filter=paper]','');
  await p.fill('#scope-name','Kinematics');
  await p.click('#scope-form [value=study]');
  await p.waitForURL('**/#/physics/hl?scope=*');
  await p.reload();
  await p.locator('#scope-banner strong').waitFor();
  assert.equal(await p.locator('.results-bar strong').innerText(),motion.length+' questions');
  await act(p,'edit-scope');
  assert.ok(await earlier.isChecked());
  assert.deepEqual(await p.locator('.picker-subs input:checked').evaluateAll(nodes=>nodes.map(n=>n.value)),['A.1']);
  await p.selectOption('[data-filter=scopeLevel]','sl');
  assert.equal(await scopeCount(),motion.filter(q=>q.level==='SL').length+' questions');
  await p.keyboard.press('Escape');
  const legacy = await p.evaluate(()=>IBfolioScopes.encode({subject:'physics',level:'hl',subtopics:['A.1'],name:'Exact'}));
  await p.goto(url+'#/physics/hl?scope='+legacy);
  await p.locator('#scope-banner strong').filter({hasText:'Exact'}).waitFor();
  assert.equal(await p.locator('.results-bar strong').innerText(),exact+' questions');
  await context.close();
  console.log('PASS Physics syllabus matching, mixed options, deduplication, filters, saved and legacy scopes');
}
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
    await checkFilters(browser);
    await checkPhysicsScopes(browser);
    const ess = await (await profile(browser)).newPage();
    ess.on('pageerror',e=>errors.push(String(e)));
    await ess.goto(url);
    await ess.fill('#subject-search','ESS');
    assert.equal(await ess.locator('.subject-card').count(),1);
    const card = ess.locator('[data-subject=ess]');
    await card.locator('[href="#/ess/sl"]').click();
    await ess.locator('#heading .course-art').waitFor();
    assert.equal(await ess.locator('#syllabus .topic').count(),8);
    assert.match(await ess.locator('.syllabus-empty').innerText(),/35 marks · 60 min[\s\S]*60 marks · 120 min/);
    await filterButton(ess,'paper').click();
    await choice(ess,'paper','P1').check();
    assert.ok(await ess.isDisabled('#filters [data-filter=section]'));
    await choice(ess,'paper','P2').check();
    assert.ok(await ess.isEnabled('#filters [data-filter=section]'));
    await ess.locator('aside .wordmark').click();
    await card.locator('[href="#/ess/hl"]').click();
    await ess.locator('.topic').filter({hasText:'HL lenses'}).click();
    assert.equal(await ess.locator('#syllabus .subs button').count(),3);
    assert.match(await ess.locator('.syllabus-empty').innerText(),/70 marks · 120 min[\s\S]*80 marks · 150 min/);
    await act(ess,'create-scope');
    await act(ess,'clear-all');
    await ess.locator('.picker-topic').filter({hasText:'HL lenses'}).locator('button').click();
    await ess.check('.picker-subs input[value="HL.b"]');
    await ess.fill('#scope-name','Environmental economics');
    await ess.click('#scope-form [value=study]');
    await ess.waitForURL('**/#/ess/hl?scope=*');
    await ess.reload();
    await ess.locator('#scope-banner strong').waitFor();
    assert.deepEqual(await ess.evaluate(()=>IBfolioScopes.decode(location.hash.split('scope=')[1]).subtopics),['HL.b']);
    assert.equal(await ess.evaluate(()=>IBfolioScopes.decode(location.hash.split('scope=')[1]).sourceType),'past-paper');
    await ess.locator('aside .wordmark').click();
    await ess.locator('.home-hero [href="#/ess/hl"]').waitFor();
    await ess.locator('#my-scopes [href^="#/ess/hl?scope="]').waitFor();
    console.log('PASS ESS launch, paper filters, HL lenses, saved scope and last course');
    assert.deepEqual(errors,[]);
  } finally { await browser.close(); }
})().catch(err=>{console.error(err,errors);process.exitCode=1;});
