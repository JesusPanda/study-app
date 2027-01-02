import {createRemoteJWKSet, jwtVerify} from 'jose';

const googleKeys = createRemoteJWKSet(new URL('https://www.googleapis.com/oauth2/v3/certs'));
const sessionName = '__Host-mf-session';
const nonceName = '__Host-mf-nonce';
const lifetime = 30 * 86400;
const hex = data => Array.from(new Uint8Array(data), b => b.toString(16).padStart(2,'0')).join('');
const random = () => hex(crypto.getRandomValues(new Uint8Array(32)));
const hash = async text => hex(await crypto.subtle.digest('SHA-256',new TextEncoder().encode(text)));
const cookie = (key,value,age) => key+'='+value+'; Path=/; Max-Age='+age+'; Secure; HttpOnly; SameSite=Strict';
function getCookie(request,key) {
  return (request.headers.get('Cookie') || '').split(/;\s*/).find(x => x.startsWith(key+'='))?.slice(key.length+1);
}
function reply(data,status=200,cookies=[]) {
  const headers = new Headers({'Cache-Control':'private, no-store','X-Content-Type-Options':'nosniff','X-Robots-Tag':'noindex'});
  for (const c of cookies) headers.append('Set-Cookie',c);
  return Response.json({...data,now:Date.now()},{status,headers});
}
const fail = status => reply({ok:false},status);
// Optional private planner, configured only through OWNER_ACCOUNTS and OWNER_SCHEDULE_URL secrets.
const isOwner = (account,env) => String(env.OWNER_ACCOUNTS || '').split(',').map(x => x.trim()).filter(Boolean).includes(account);
const canSchedule = (session,env) => Boolean(env.OWNER_SCHEDULE_URL) && isOwner(session.account,env);
const validFlagKey = key => typeof key === 'string' && /^(theme|(saved|done)\.[A-Za-z0-9._-]{1,128})$/.test(key);
const validScopeKey = key => typeof key === 'string' && /^scope\.[A-Za-z0-9._-]{1,64}$/.test(key);
// Flash question schedules: one text per subtopic. flash.js describes the format.
const validFlashKey = key => typeof key === 'string' && /^flash\.[a-z-]{1,32}\.[A-Za-z0-9._-]{1,32}$/.test(key);
const validFlash = value => typeof value === 'string' && value.length <= 16000 &&
  /^[1-9a-z][0-9a-z]?(\.[0-9a-z]{1,7}){4}(;[1-9a-z][0-9a-z]?(\.[0-9a-z]{1,7}){4})*$/.test(value);
// Exam question results: one short text per question. study/review.js describes the format.
const validReviewKey = key => typeof key === 'string' && /^review\.[A-Za-z0-9._-]{1,128}$/.test(key);
const validReview = value => typeof value === 'string' && /^[2-7](\.[0-9a-z]{1,7}){4}$/.test(value);
// How many times a question was ticked.
const validTimesKey = key => typeof key === 'string' && /^times\.[A-Za-z0-9._-]{1,128}$/.test(key);
const validTimes = value => Number.isInteger(value) && value>=0 && value<=999;
// Keep the latest answer to each question, whichever device it came from.
export function mergeFlash(a,b) {
  const rows = value => value ? value.split(';').map(row => [row.slice(0,row.indexOf('.')),row]) : [];
  const at = row => parseInt(row.split('.')[3],36);
  const all = new Map(rows(a));
  for (const [n,row] of rows(b)) {
    const old = all.get(n);
    if (!old || at(row)>at(old) || (at(row)===at(old) && row>old)) all.set(n,row);
  }
  return [...all].sort(([x],[y]) => parseInt(x,36)-parseInt(y,36)).map(([,row]) => row).join(';');
}
function validEdit(edit) {
  if (!edit || typeof edit.key !== 'string') return false;
  const validVal = edit.key==='lastCourse'
    ? typeof edit.value==='string' && /^(math-aa|math-ai|physics|chemistry|biology|ess|economics|business-management)\/(sl|hl)$/.test(edit.value)
    : validFlashKey(edit.key)
    ? validFlash(edit.value)
    : validTimesKey(edit.key)
    ? validTimes(edit.value)
    : validReviewKey(edit.key)
    ? validReview(edit.value)
    : validScopeKey(edit.key)
    ? (edit.value === false || (typeof edit.value === 'string' && edit.value.length > 0 && edit.value.length <= 512))
    : (validFlagKey(edit.key) && typeof edit.value === 'boolean');
  return validVal &&
    Number.isSafeInteger(edit.time) && edit.time>=0 && edit.time<=Date.now()+60000 &&
    typeof edit.id==='string' && /^[a-f0-9-]{36}$/.test(edit.id);
}

// Compare individual edits and retry concurrent updates without replacing other devices' changes.
// A zero timestamp seeds guest marks/scopes only when the account has never touched that key.
async function sync(db,session,edits,knownRevision,env) {
  for (let attempt=0;attempt<5;attempt++) {
    const row = await db.prepare('SELECT revision, marks FROM progress WHERE account=?').bind(session.account).first();
    if (!row) return fail(503);
    const info = {account:session.account,label:session.label,revision:row.revision};
    if (canSchedule(session,env)) info.hasSchedule = true;
    if (!edits.length && knownRevision===row.revision) return reply(info);
    const marks = JSON.parse(row.marks);
    // Keep old tabs' mixed batches working without syncing their theme.
    delete marks.theme;
    let dirty = false;
    for (const {key,value,time,id} of edits) {
      if (key==='theme') continue;
      const old = marks[key];
      if (validFlashKey(key)) {
        const merged = mergeFlash(old?.value,value);
        if (merged===old?.value) continue;
        marks[key] = {value:merged,time:Math.max(time,old?.time || 0),id};
        dirty = true;
        continue;
      }
      if (old && (time===0 || time<old.time || (time===old.time && id<=old.id))) continue;
      marks[key] = {value,time,id};
      dirty = true;
    }
    if (!dirty) return reply({...info,marks});
    if (Object.keys(marks).length>25000) return fail(413);
    const updated = await db.prepare('UPDATE progress SET revision=revision+1,marks=? WHERE account=? AND revision=?')
      .bind(JSON.stringify(marks),session.account,row.revision).run();
    if (updated.meta.changes) return reply({...info,revision:row.revision+1,marks});
  }
  return fail(409);
}

// Hand the signed-in owner to their planner with a one-minute, single-use code. Only its hash is stored.
async function scheduleHandoff(db,session,env) {
  const code = random();
  const now = Date.now();
  await db.batch([
    db.prepare('CREATE TABLE IF NOT EXISTS schedule_handoff (token_hash TEXT PRIMARY KEY, account TEXT NOT NULL, label TEXT NOT NULL, expires INTEGER NOT NULL)').bind(),
    db.prepare('DELETE FROM schedule_handoff WHERE expires<=?').bind(now),
    db.prepare('INSERT INTO schedule_handoff(token_hash,account,label,expires) VALUES(?,?,?,?)')
      .bind(await hash(code),session.account,session.label,now+60000)
  ]);
  return reply({ok:true,url:env.OWNER_SCHEDULE_URL.replace(/\/+$/,'')+'/api/sso?code='+code});
}

async function api(request,env,keys) {
  const url = new URL(request.url);
  if (!url.pathname.startsWith('/api/')) return env.ASSETS.fetch(request);
  if (request.method!=='POST' || request.headers.get('Origin')!==url.origin ||
      request.headers.get('Content-Type')?.split(';')[0]!=='application/json') return fail(403);
  if (!env.DB || !env.GOOGLE_CLIENT_ID) return fail(503);
  if (Number(request.headers.get('Content-Length'))>256000) return fail(413);
  let body;
  try {
    const raw = await request.text();
    if (raw.length>256000) return fail(413);
    body = JSON.parse(raw);
    if (!body || typeof body!=='object') return fail(400);
  } catch { return fail(400); }
  const db = env.DB;
  const token = getCookie(request,sessionName);
  const digest = token && await hash(token);
  const route = url.pathname;
  if (route==='/api/google') {
    const nonce=random();
    return reply({nonce,clientId:env.GOOGLE_CLIENT_ID},200,[cookie(nonceName,nonce,600)]);
  }
  if (route==='/api/login') {
    const nonce=getCookie(request,nonceName);
    if (!nonce || typeof body.credential!=='string' || body.credential.length>10000) return fail(401);
    let payload;
    try {
      ({payload}=await jwtVerify(body.credential,keys,{
        algorithms:['RS256'],issuer:['https://accounts.google.com','accounts.google.com'],
        audience:env.GOOGLE_CLIENT_ID,requiredClaims:['exp','iat','sub','nonce'],maxTokenAge:'10m'
      }));
    } catch { return fail(401); }
    if (payload.nonce!==nonce || !payload.sub || (payload.azp && payload.azp!==env.GOOGLE_CLIENT_ID)) return fail(401);
    const account=await hash('mathfolio:google:'+payload.sub);
    const label=String(payload.given_name || 'Google account').slice(0,60);
    const sid=random();
    const now=Date.now();
    await db.batch([
      db.prepare('DELETE FROM sessions WHERE expires<=?').bind(now),
      db.prepare('DELETE FROM sessions WHERE token_hash=?').bind(digest || ''),
      db.prepare('INSERT OR IGNORE INTO progress(account) VALUES(?)').bind(account),
      db.prepare('INSERT INTO sessions(token_hash,account,label,expires) VALUES(?,?,?,?)')
        .bind(await hash(sid),account,label,now+lifetime*1000)
    ]);
    return reply({account,label},200,[cookie(sessionName,sid,lifetime),cookie(nonceName,'',0)]);
  }
  if (!['/api/session','/api/progress','/api/logout','/api/schedule-handoff'].includes(route)) return fail(404);
  const session=digest && await db.prepare('SELECT account,label FROM sessions WHERE token_hash=? AND expires>?')
    .bind(digest,Date.now()).first();
  if (!session) return route==='/api/session' ? reply({account:null}) : fail(401);
  if (route==='/api/session') return sync(db,session,[],undefined,env);
  if (body.account!==session.account) return fail(401);
  if (route==='/api/logout') {
    await db.prepare('DELETE FROM sessions WHERE token_hash=?').bind(digest).run();
    return reply({account:null},200,[cookie(sessionName,'',0)]);
  }
  if (route==='/api/schedule-handoff') return canSchedule(session,env) ? scheduleHandoff(db,session,env) : fail(404);
  if (!Array.isArray(body.edits) || body.edits.length>250 || !body.edits.every(validEdit)) return fail(400);
  return sync(db,session,body.edits,body.revision,env);
}

// The production entry point always uses Google's public keys.
export function makeHandler(keys) {
  return async (request,env) => {
    try { return await api(request,env,keys); }
    catch { return fail(503); }
  };
}
export default {fetch:makeHandler(googleKeys)};
