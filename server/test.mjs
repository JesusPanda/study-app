import {DatabaseSync} from 'node:sqlite';
import {readFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import assert from 'node:assert/strict';
import {chromium} from 'playwright-core';
import {generateKeyPair,SignJWT} from 'jose';
import {makeHandler} from './worker.mjs';

const root=fileURLToPath(new URL('../',import.meta.url));
const sql=new DatabaseSync(':memory:');
sql.exec(readFileSync(root+'server/schema.sql','utf8'));
const env={GOOGLE_CLIENT_ID:'test-client',DB:{
  prepare(query){ return {bind(...args) {
    const statement=sql.prepare(query);
    return {first:()=>statement.get(...args),run:()=>({meta:statement.run(...args)})};
  }}; },
  batch(statements){ return statements.map(s=>s.run()); }
}};
const {privateKey,publicKey}=await generateKeyPair('RS256');
const handle=makeHandler(publicKey);
const origin='https://mathfolio.test';
const token=(sub,nonce,aud='test-client',expires='5m',claims={})=>new SignJWT({nonce,given_name:sub,...claims})
  .setIssuedAt().setExpirationTime(expires).setProtectedHeader({alg:'RS256'})
  .setSubject(sub).setIssuer('https://accounts.google.com').setAudience(aud).sign(privateKey);
async function request(path,data,cookie='',site=origin) {
  return handle(new Request(origin+'/api/'+path,{method:'POST',headers:{Origin:site,Cookie:cookie,
    'Content-Type':'application/json'},body:JSON.stringify(data)}),env);
}
const cookie=r=>r.headers.getSetCookie()[0].split(';')[0];
async function signIn(sub,claims) {
  const challenge=await request('google',{});
  const {nonce}=await challenge.json();
  return request('login',{credential:await token(sub,nonce,undefined,undefined,claims)},cookie(challenge));
}
const challenge=await request('google',{});
const {nonce}=await challenge.json();
for (const credential of ['bad',await token('U','wrong'),await token('U',nonce,'wrong'),await token('U',nonce,'test-client','-1s')]) {
  assert.equal((await request('login',{credential},cookie(challenge))).status,401);
}
assert.equal((await request('session',{},'','https://other.test')).status,403);
const a=await signIn('UserA'),b=await signIn('UserB');
assert.match(a.headers.get('Set-Cookie'),/Secure; HttpOnly; SameSite=Strict/);
const {account}=await a.json();
assert.ok(account);
const edit=(key,value=true,time=Date.now())=>({key,value,time,id:crypto.randomUUID()});
const write=edits=>request('progress',{account,edits},cookie(a));
const legacy=await (await write([edit('theme')])).json();
assert.equal(legacy.revision,0);
assert.deepEqual(legacy.marks,{});
assert.equal((await request('progress',{account,edits:[]},cookie(b))).status,401);
assert.equal((await write([edit('__proto__')])).status,400);
const responses=await Promise.all([write([edit('theme'),edit('saved.a')]),write([edit('done.a')])]);
assert.deepEqual(responses.map(r=>r.status),[200,200]);
const removed=edit('saved.a',false,Date.now()+100);
await write([removed]);
const state=await (await write([edit('saved.a',true,1),edit('saved.a',true,0)])).json();
assert.equal(state.marks['saved.a'].value,false);
assert.ok(state.marks['done.a'].value);
assert.equal(state.marks.theme,undefined);
// Verify compact custom study scope token sync, deletion tombstone, and size validation
const scopeToken='s1.eyJ2IjoxLCJzIjoibWF0aC1hYSIsImwiOiJzbCIsIm4iOiJUZXN0In0';
assert.equal((await write([edit('scope.sc_1',scopeToken)])).status,200);
assert.equal((await write([edit('scope.sc_bad','x'.repeat(513))])).status,400);
assert.equal((await write([edit('scope.sc_bool',true)])).status,400);
const scopeState=await (await write([edit('scope.sc_2',scopeToken)])).json();
assert.equal(scopeState.marks['scope.sc_1'].value,scopeToken);
assert.equal(scopeState.marks['scope.sc_2'].value,scopeToken);
const scopeDeleted=await (await write([edit('scope.sc_1',false,Date.now()+200)])).json();
assert.equal(scopeDeleted.marks['scope.sc_1'].value,false);
for (const value of ['unknown/sl','physics/x','ess/x','math-aa/sl?scope=test',true,['biology/sl']]) {
  assert.equal((await write([edit('lastCourse',value)])).status,400);
}
const courseEdit=edit('lastCourse','chemistry/hl');
await write([courseEdit]);
const latest=await (await write([edit('lastCourse','biology/sl',courseEdit.time-1)])).json();
assert.equal(latest.marks.lastCourse.value,'chemistry/hl');
assert.equal(latest.marks['scope.sc_2'].value,scopeToken);
for (const [i,course] of ['ess/sl','ess/hl'].entries()) {
  const result=await write([edit('lastCourse',course,courseEdit.time+i+1)]);
  assert.equal(result.status,200);
  assert.equal((await result.json()).marks.lastCourse.value,course);
}
assert.deepEqual((await (await request('session',{},cookie(b))).json()).marks,{});
await request('logout',{account},cookie(a));
assert.equal((await write([])).status,401);
// The optional planner link: owner only, and invisible unless both settings exist.
const scheduleUrl='https://planner.test';
const owner=await signIn('Owner'),visitor=await signIn('Visitor');
const ownerId=(await owner.json()).account,visitorId=(await visitor.json()).account;
const handoff=(who,id,site)=>request('schedule-handoff',{account:id},who && cookie(who),site);
const session=async who=>(await request('session',{},cookie(who))).json();
assert.equal((await session(owner)).hasSchedule,undefined);
assert.equal((await handoff(owner,ownerId)).status,404);
env.OWNER_ACCOUNTS=` ,${ownerId}, `;
assert.equal((await session(owner)).hasSchedule,undefined);
assert.equal((await handoff(owner,ownerId)).status,404);
env.OWNER_SCHEDULE_URL=scheduleUrl+'/';
assert.equal((await session(owner)).hasSchedule,true);
const ownerSync=await (await request('progress',{account:ownerId,edits:[],revision:0},cookie(owner))).json();
assert.equal(ownerSync.hasSchedule,true);
assert.ok(!('hasSchedule' in await session(visitor)));
assert.equal((await handoff(visitor,visitorId)).status,404);
assert.equal((await handoff(visitor,ownerId)).status,401);
assert.equal((await handoff('',ownerId)).status,401);
assert.equal((await handoff(owner,ownerId,'https://other.test')).status,403);
sql.prepare('INSERT INTO schedule_handoff VALUES(?,?,?,?)').run('stale',ownerId,'x',Date.now()-1);
const issued=await (await handoff(owner,ownerId)).json();
assert.match(issued.url,/^https:\/\/planner\.test\/api\/sso\?code=[a-f0-9]{64}$/);
const again=await (await handoff(owner,ownerId)).json();
assert.notEqual(again.url,issued.url);
const code=issued.url.split('code=')[1];
const digest=Buffer.from(await crypto.subtle.digest('SHA-256',new TextEncoder().encode(code))).toString('hex');
const stored=sql.prepare('SELECT * FROM schedule_handoff ORDER BY expires').all();
assert.equal(stored.length,2);
assert.ok(stored.some(r=>r.token_hash===digest && r.account===ownerId && r.expires>Date.now()+50000 && r.expires<=Date.now()+60000));
assert.ok(!JSON.stringify(stored).includes(code));
env.OWNER_ACCOUNTS=visitorId.slice(0,20);
assert.ok(!('hasSchedule' in await session(visitor)));
delete env.OWNER_ACCOUNTS;
assert.ok(!('hasSchedule' in await session(owner)));
console.log('PASS planner link is owner only, hashed, short lived and absent by default');
// People can be invited by verified address. Only the hash of their account is ever stored.
const friend={email:'Friend@Example.test',email_verified:true};
const members=()=>sql.prepare('SELECT account,role FROM planner_members').all().map(r=>({...r}));
sql.exec('DROP TABLE planner_members');
const early=await signIn('Early',friend),earlyId=(await early.json()).account;
assert.ok(!sql.prepare("SELECT 1 FROM sqlite_master WHERE name='planner_members'").get(),'no table without invitations');
env.PLANNER_EMAILS=' other@example.test , friend@example.test,';
assert.ok(!('hasSchedule' in await session(early)),'a missing table is not an error');
assert.equal((await handoff(early,earlyId)).status,404);
for (const claims of [{email:'stranger@example.test',email_verified:true},{...friend,email_verified:false},{...friend,email_verified:'true'},
  {email:friend.email},{email_verified:true},{email:'friend@example.test.evil.test',email_verified:true},{email:'',email_verified:true}]) {
  const who=await signIn('Uninvited',claims),id=(await who.json()).account;
  assert.ok(!('hasSchedule' in await session(who)),JSON.stringify(claims));
  assert.equal((await handoff(who,id)).status,404);
}
const invited=await signIn('Friend',friend),friendId=(await invited.json()).account;
assert.deepEqual(members(),[{account:friendId,role:'member'}]);
assert.ok(!JSON.stringify(sql.prepare('SELECT * FROM planner_members').all()).toLowerCase().includes('example'));
assert.equal((await session(invited)).hasSchedule,true);
const friendUrl=(await (await handoff(invited,friendId)).json()).url;
assert.match(friendUrl,/^https:\/\/planner\.test\/api\/sso\?code=[a-f0-9]{64}$/);
assert.equal(sql.prepare('SELECT account FROM schedule_handoff ORDER BY expires DESC').get().account,friendId);
assert.equal((await handoff(invited,ownerId)).status,401);
assert.ok(!('hasSchedule' in await session(visitor)));
// Signing in again neither duplicates nor overwrites the row.
sql.prepare('UPDATE planner_members SET added_at=5').run();
await signIn('Friend',friend);
assert.equal(sql.prepare('SELECT added_at FROM planner_members').get().added_at,5);
// Taking the setting away, or the row, revokes access at once.
const invitations=env.PLANNER_EMAILS;
for (const off of [undefined,'',' , ']) {
  env.PLANNER_EMAILS=off;
  assert.ok(!('hasSchedule' in await session(invited)));
  assert.equal((await handoff(invited,friendId)).status,404);
}
env.PLANNER_EMAILS=invitations;
assert.equal((await session(invited)).hasSchedule,true);
delete env.OWNER_SCHEDULE_URL;
assert.ok(!('hasSchedule' in await session(invited)));
env.OWNER_SCHEDULE_URL=scheduleUrl+'/';
sql.exec('DELETE FROM planner_members');
assert.equal((await handoff(invited,friendId)).status,404);
delete env.PLANNER_EMAILS;
console.log('PASS invited accounts need a verified address, store no address and lose access when the invitation goes');
console.log('PASS token signature, expiry, audience, nonce, origin, session revocation, CAS, stale edits and account isolation');

const browser=await chromium.launch({channel:'chrome',headless:true});
const errors=[];
async function device(useClock=false) {
  const context=await browser.newContext();
  context.setDefaultTimeout(6000);
  const page=await context.newPage();
  if (useClock) await page.clock.install();
  const state={page,sub:'MathStudent',offline:false,cookies:new Map(),googleLoads:0,calls:[]};
  page.on('pageerror',e=>errors.push(String(e)));
  await context.route('**/*',async route=>{
    const req=route.request(),u=new URL(req.url());
    if (u.hostname==='accounts.google.com') {
      state.googleLoads++;
      return route.fulfill({contentType:'text/javascript',body:`window.google={accounts:{id:{
        initialize(config){this.config=config},
        renderButton(node){const b=document.createElement('button');b.id='test-login';b.textContent='Test login';
          b.onclick=()=>this.config.callback({credential:this.config.nonce});node.append(b)},
        disableAutoSelect(){}
      }}}`});
    }
    if (u.origin===scheduleUrl) { state.handoff=u; return route.fulfill({contentType:'text/html',body:'planner'}); }
    if (u.origin!==origin || u.pathname.endsWith('.png')) return route.abort();
    if (!u.pathname.startsWith('/api/')) return route.fulfill({path:root+(u.pathname==='/'?'index.html':u.pathname.slice(1))});
    const data=req.postDataJSON();
    state.calls.push({path:u.pathname,keys:data.edits?.map(e=>e.key)});
    if (state.offline) return route.abort();
    if (u.pathname==='/api/login') data.credential=await token(state.sub,data.credential);
    const res=await request(u.pathname.slice(5),data,[...state.cookies.values()].join('; '),req.headers().origin);
    for(const c of res.headers.getSetCookie()) state.cookies.set(c.split('=')[0],c.split(';')[0]);
    if (u.pathname==='/api/login' && state.switchTo) {
      const other=await signIn(state.switchTo);
      const c=cookie(other);
      state.cookies.set(c.split('=')[0],c);
    }
    return route.fulfill({status:res.status,json:await res.json()});
  });
  await page.goto(origin + '#/math-aa/sl');
  await page.waitForSelector('article');
  return state;
}
async function totals(p,s,d) {
  await p.waitForFunction(([s,d])=>['saved','done'].every((k,i)=>document.querySelector('.scope[data-value='+k+'] .num')?.textContent===String([s,d][i])),[s,d]);
}
const mark=(p,k,n=0)=>p.locator('article .'+k).nth(n).click();
const synced=p=>p.waitForFunction(()=>document.querySelector('#account-button').title.endsWith('Up to date'));
async function login(p) {
  await p.click('#account-button');
  await p.click('#test-login');
  await p.waitForSelector('#account-dialog',{state:'hidden'});
  await synced(p);
}
async function refresh(p) {
  await p.click('#account-button');
  const done=p.waitForResponse('**/api/progress');
  await p.click('#sync-now');
  await done;
  await p.keyboard.press('Escape');
}
try {
  const x=await device(),y=await device();
  const p=x.page,q=y.page;
  await totals(p,0,0);
  await mark(p,'saved');
  assert.equal(x.googleLoads,0);
  await login(p); await login(q);
  await totals(q,1,0);
  const original=await q.getAttribute('html','data-theme');
  const beforeTheme=y.calls.length;
  await q.click('#theme');
  assert.notEqual(await q.getAttribute('html','data-theme'),original);
  assert.equal(await q.evaluate(()=>localStorage.getItem('mathfolio.theme')),await q.getAttribute('html','data-theme'));
  await mark(q,'done',2);
  await synced(q);
  assert.equal(y.calls.length,beforeTheme+1);
  assert.equal(y.calls.at(-1).keys.length,1);
  assert.match(y.calls.at(-1).keys[0],/^done\./);
  await p.evaluate(()=>document.dispatchEvent(new Event('visibilitychange')));
  await totals(p,1,1);
  assert.equal(await p.getAttribute('html','data-theme'),original);
  x.offline=true;
  await mark(p,'saved',1);
  await p.waitForFunction(()=>document.querySelector('#account-button').title.includes('paused'));
  await mark(q,'saved',0);
  await synced(q);
  x.offline=false;
  await p.evaluate(()=>window.dispatchEvent(new Event('online')));
  await synced(p); await refresh(q);
  await totals(p,1,1); await totals(q,1,1);
  assert.equal(await q.locator('article .saved').nth(1).getAttribute('aria-pressed'),'true');
  await q.reload();await totals(q,1,1);
  assert.notEqual(await q.getAttribute('html','data-theme'),original);
  await p.click('#account-button');await p.click('#sign-out');await totals(p,1,0);
  x.sub='DifferentUser';
  await p.click('#account-button');
  assert.equal(await p.isChecked('#merge-guest'),false);
  await p.click('#test-login');await synced(p);await totals(p,0,0);
  for(const width of [320,375,430,700,932,1024,1200,1440]){
    await p.setViewportSize({width,height:800});
    assert.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'overflow '+width);
  }
  const shared=await device();
  shared.switchTo='SwitchedUser';
  await mark(shared.page,'saved');
  await shared.page.click('#account-button');
  await shared.page.click('#test-login');
  await shared.page.waitForSelector('#signed-options');
  await totals(shared.page,0,0);
  assert.equal(await shared.page.evaluate(()=>localStorage.getItem('mathfolio.guest.imported')),null);
  console.log('PASS no guest import when the session switches mid-login');
  const first=await device(), second=await device();
  first.sub=second.sub='CourseStudent';
  const home=async page=>{
    await page.goto(origin+'#/');
    await page.waitForSelector('.home-hero a');
  };
  await home(first.page);
  await home(second.page);
  await login(first.page);
  const before=first.calls.length;
  await first.page.click('.subject-card a[href="#/physics/hl"]');
  await first.page.waitForSelector('#heading .course-art');
  await synced(first.page);
  assert.deepEqual(first.calls.slice(before),[{path:'/api/progress',keys:['lastCourse']}]);
  await home(first.page);
  await first.page.click('.home-hero a');
  await first.page.waitForSelector('#heading .course-art');
  await refresh(first.page);
  assert.deepEqual(first.calls.slice(before+1),[{path:'/api/progress',keys:[]}]);
  await login(second.page);
  await second.page.waitForSelector('.home-hero[data-accent="sky"] a[href="#/physics/hl"]');
  await second.page.click('#account-button');
  await second.page.click('#sign-out');
  await second.page.waitForSelector('.home-hero[data-accent="emerald"] a[href="#/math-aa/sl"]');
  console.log('PASS last course sync, duplicate visit suppression and guest isolation');
  const idle=await device(true);
  idle.sub='IdleStudent';
  const t=idle.page;
  await login(t);
  const baseline=idle.calls.length;
  await t.click('#theme');
  for (let i=0;i<5;i++) await t.clock.fastForward(61000);
  await refresh(t);
  assert.deepEqual(idle.calls.slice(baseline),[{path:'/api/progress',keys:[]}]);
  idle.offline=true;
  await mark(t,'done');
  await t.waitForFunction(()=>document.querySelector('#account-button').title.includes('paused'));
  const afterFailure=idle.calls.length;
  await t.clock.fastForward(120000);
  idle.offline=false;
  await t.evaluate(()=>window.dispatchEvent(new Event('online')));
  await synced(t);
  assert.equal(idle.calls.length,afterFailure+1);
  assert.deepEqual(idle.calls.at(-1).keys,idle.calls[afterFailure-1].keys);
  console.log('PASS no idle or theme requests in 305 simulated seconds, no timer retries, one reconnect upload');
  const own=await device();
  own.sub='Owner';
  const o=own.page;
  assert.equal(await o.locator('.schedule-link').count(),0);
  env.OWNER_ACCOUNTS=ownerId;
  await login(o);
  await o.waitForSelector('#schedule-button');
  for (const width of [320,375,430,700,932,1024,1200,1260,1440]) {
    await o.setViewportSize({width,height:800});
    assert.ok(await o.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'owner overflow '+width);
    assert.ok(await o.isVisible('#schedule-button'));
  }
  await o.click('#account-button');
  assert.ok(await o.isVisible('#signed-options #schedule-open'));
  await o.click('#sign-out');
  await o.waitForSelector('.schedule-link',{state:'detached'});
  const other=await device();
  await login(other.page);
  assert.equal(await other.page.locator('.schedule-link').count(),0);
  await login(o);
  await o.click('#schedule-button');
  await o.waitForURL(scheduleUrl+'/**');
  assert.match(own.handoff.search,/^\?code=[a-f0-9]{64}$/);
  console.log('PASS planner button appears for the owner only, leaves on sign-out and opens a one-time link');
  assert.deepEqual(errors,[]);
  console.log('PASS optional guest, merge, two devices, theme, offline retry, reload, logout, another account and mobile widths');
} finally { await browser.close(); }
