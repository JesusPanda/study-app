// Guest mode works independently of this module, Google and Cloudflare.
// Syncs bookmarks, completed questions, flash question schedules, exam question results, compact scope links and the last course.
window.setupMathfolioSync = function(guest,display) {
  'use strict';
  if (location.protocol !== 'https:' && location.hostname !== 'localhost') return;
  const $ = sel => document.querySelector(sel);
  const flash = window.IBfolioFlash, review = window.IBfolioReview;
  const accountButton = document.createElement('button');
  accountButton.id = 'account-button';
  accountButton.className = 'btn soft';
  accountButton.innerHTML = '<svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4 21v-2a6 6 0 0 1 6-6h4a6 6 0 0 1 6 6v2"/></svg><span>Sign in</span>';
  $('#theme').after(accountButton);
  const calendarIcon = '<svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4m8-4v4m-8 7h3m2 0h3m-8 3h3"/></svg>';
  const dialog = document.createElement('dialog');
  dialog.id = 'account-dialog';
  dialog.setAttribute('aria-labelledby','account-title');
  dialog.innerHTML = `
    <form method="dialog"><h2 id="account-title">Sync your progress</h2>
      <button class="icon-btn" aria-label="Close account window">×</button></form>
    <div id="guest-options">
      <p>Use Google to sync bookmarks, completed questions, question results, flash question progress, custom study scopes and your last subject and level across devices. Your theme stays in this browser.</p>
      <label id="merge-label"><input type="checkbox" id="merge-guest">Include this browser’s guest progress &amp; custom scopes</label>
      <div id="google-button"></div>
      <button class="btn" id="login-retry" hidden>Try again</button>
      <button class="btn link" id="continue-guest">Continue as guest</button>
      <small>Guest progress stays in this browser. Signing in stores your progress, custom scope links, and a Google account identifier on Cloudflare. Your first name is used for the session. <a href="/privacy" target="_blank" rel="noopener">Privacy policy</a></small>
    </div>
    <div id="signed-options" hidden>
      <p id="identity"></p>
      <p id="sync-detail"></p>
      <button class="btn primary" id="sync-now">Sync now</button>
      <button class="btn" id="sign-out">Sign out</button>
      <small>Signing out returns you to this browser’s separate guest progress.</small>
    </div>
    <div id="account-message" role="status"></div>`;
  document.body.append(dialog);

  const changedKey = 'mathfolio.session.changed';
  const importedKey = 'mathfolio.guest.imported';
  const read = key => { try { return localStorage.getItem(key); } catch { return null; } };
  const write = (key,value) => { try { localStorage.setItem(key,value); return true; } catch { return false; } };
  let active=null, generation=0, googleReady, offset=0, loginAttempt=0;
  let checking=false, sessionUnknown=true;
  async function post(route,body={}) {
    const response = await fetch('/api/'+route,{
      method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body),
      credentials:'same-origin',cache:'no-store',signal:AbortSignal.timeout(15000)
    });
    if (!response.ok) throw Object.assign(Error('Request failed'),{status:response.status});
    const result = await response.json();
    offset = result.now-Date.now();
    return result;
  }

  function status(text) {
    const label=active ? active.label : 'Sign in';
    accountButton.querySelector('span').textContent=label;
    accountButton.title=active ? label+' · '+text : 'Sign in with Google to sync progress';
    accountButton.setAttribute('aria-label',accountButton.title);
    accountButton.classList.toggle('waiting',!!active && text!=='Up to date');
    $('#sync-detail').textContent=text;
    $('#account-title').textContent=active ? 'Your account' : 'Sync your progress';
    $('#identity').textContent=active ? 'Signed in as '+label : '';
    $('#guest-options').hidden=!!active;
    $('#signed-options').hidden=!active;
  }
  function message(text) { $('#account-message').textContent=text; }
  // These buttons exist only while the server confirms this account has a planner.
  function showSchedule(on) {
    const existing=document.querySelectorAll('.schedule-link');
    if (!on) { existing.forEach(b=>b.remove()); return; }
    if (existing.length) return;
    const make=(id,className)=>{
      const button=document.createElement('button');
      button.id=id;
      button.className=className+' schedule-link';
      button.title='My Schedule';
      button.setAttribute('aria-label','My Schedule');
      button.innerHTML=calendarIcon+'<span>My Schedule</span>';
      button.onclick=openSchedule;
      return button;
    };
    accountButton.before(make('schedule-button','btn soft'));
    $('#sync-now').before(make('schedule-open','btn'));
  }
  async function openSchedule() {
    const store=active, buttons=[...document.querySelectorAll('.schedule-link')];
    if (!store) return;
    buttons.forEach(b=>{b.disabled=true;});
    try {
      if (store.pending()) await store.flush();
      const {url}=await post('schedule-handoff',{account:store.account});
      if (active!==store) return;
      location.assign(url);
    } catch {
      message('Could not open your schedule. Reconnect and try again.');
      if (!dialog.open && active) dialog.showModal();
    } finally { buttons.forEach(b=>{b.disabled=false;}); }
  }
  function asGuest(note='') {
    generation++;
    active=null;
    guest.read();
    display(guest);
    status('');
    showSchedule(false);
    message(note);
  }

  function createAccount(data) {
    const {account,label}=data;
    const prefix='mathfolio.outbox.v1.'+account+'.';
    let revision=data.revision, base=data.marks, visible={}, busy=false, timer, lastTime=0;
    let scopesSupported=true, courseSupported=true, flashSupported=true, reviewSupported=true, timesSupported=true;
    const canSend = edit => (courseSupported || edit.key!=='lastCourse') &&
      (scopesSupported || !edit.key.startsWith('scope.')) && (flashSupported || !isFlash(edit.key)) &&
      (reviewSupported || !edit.key.startsWith('review.')) && (timesSupported || !edit.key.startsWith('times.'));
    // A flash schedule is merged question by question, so an older copy never hides a newer answer.
    const isFlash = key => key.startsWith('flash.');
    const combine = (old,edit) => isFlash(edit.key) && old ?
      {...(edit.time>old.time ? edit : old),value:flash.merge(old.value,edit.value)} : edit;
    const queue=new Map();
    const localOnly=new Set();
    function loadQueue() {
      try {
        for (let i=localStorage.length-1;i>=0;i--) {
          const key=localStorage.key(i);
          if (!key?.startsWith(prefix)) continue;
          try {
            const item=JSON.parse(localStorage.getItem(key));
            if (item && key===prefix+item.id && typeof item.key==='string' && Number.isSafeInteger(item.time)) {
              // Older versions could leave unsent theme changes in the outbox.
              if (item.key==='theme') localStorage.removeItem(key);
              else queue.set(item.id,item);
            }
          } catch {}
        }
      } catch {}
    }
    function project() {
      visible={...base};
      for (const edit of queue.values()) {
        const old=visible[edit.key];
        if (isFlash(edit.key)) visible[edit.key]=combine(old,edit);
        else if (!old || edit.time>old.time || (edit.time && edit.time===old.time && edit.id>old.id)) visible[edit.key]=edit;
      }
    }
    function show() {
      if (active!==store) return;
      project();
      display(store);
    }
    function schedule(ms=300) { clearTimeout(timer); timer=setTimeout(flush,ms); }
    // Stay below the server's request limit. Anything left over goes in the next request.
    function batch() {
      let size=0;
      return [...queue.values()].filter(canSend).slice(0,250).filter(edit=>(size+=String(edit.value).length+200)<200000);
    }
    function enqueue(key,value,seed=false) {
      const time=seed ? 0 : Math.max(Date.now()+offset,lastTime+1,(visible[key]?.time||0)+1);
      lastTime=Math.max(lastTime,time);
      const item={key,value,time,id:crypto.randomUUID()};
      if (isFlash(key)) {
        // The new text already holds everything still waiting for this subtopic, so send just this one.
        item.value=flash.merge(visible[key]?.value,value);
        for (const old of [...queue.values()]) if (old.key===key) {
          queue.delete(old.id);
          localOnly.delete(old.id);
          try { localStorage.removeItem(prefix+old.id); } catch {}
        }
      }
      queue.set(item.id,item);
      if (!write(prefix+item.id,JSON.stringify(item))) localOnly.add(item.id);
      if (!seed || !visible[key] || isFlash(key)) visible[key]=item;
      status('Waiting to sync');
      // Flash answers come every few seconds. They are already safe in this browser, so send them in groups.
      if (!isFlash(key)) schedule();
      else if (!timer) schedule(8000);
    }
    async function flush() {
      clearTimeout(timer);
      timer=0;
      if (active!==store || busy) return;
      busy=true;
      loadQueue();
      const edits=batch();
      if (edits.length) status('Syncing…');
      try {
        const response=await post('progress',{account,revision,edits});
        if (active!==store || response.account!==account) return;
        showSchedule(response.hasSchedule===true);
        for (const edit of edits) {
          queue.delete(edit.id);
          localOnly.delete(edit.id);
          try { localStorage.removeItem(prefix+edit.id); } catch {}
        }
        if (response.marks) {
          base=response.marks;
          revision=response.revision;
        }
        show();
        const remaining=[...queue.values()].some(canSend);
        status(remaining ? 'Waiting to sync' : (queue.size ? 'Some changes are local until the server updates' : 'Up to date'));
        if (remaining) schedule(10);
      } catch (error) {
        if (active!==store) return;
        // A rolling deployment must not block other progress on an older Worker.
        if (error.status===400 && courseSupported && edits.some(e=>e.key==='lastCourse')) {
          courseSupported=false;
          busy=false;
          return flush();
        }
        if (error.status===400 && scopesSupported && edits.some(e=>e.key.startsWith('scope.'))) {
          scopesSupported=false;
          busy=false;
          return flush();
        }
        if (error.status===400 && flashSupported && edits.some(e=>isFlash(e.key))) {
          flashSupported=false;
          busy=false;
          return flush();
        }
        if (error.status===400 && reviewSupported && edits.some(e=>e.key.startsWith('review.'))) {
          reviewSupported=false;
          busy=false;
          return flush();
        }
        if (error.status===400 && timesSupported && edits.some(e=>e.key.startsWith('times.'))) {
          timesSupported=false;
          busy=false;
          return flush();
        }
        if (error.status===401) {
          asGuest('Session ended. Sign in again to sync pending changes.');
          await checkSession();
          return;
        }
        status(error.status===413 ? 'Account storage limit reached. Download a backup.' :
          'Sync paused. Reconnect, return to this tab or choose Sync now to retry.');
      } finally { busy=false; }
    }
    const ids=kind=>Object.keys(visible).filter(k=>k.startsWith(kind+'.') && visible[k].value===true).map(k=>k.slice(kind.length+1));
    const scopeEntries=()=>{
      const out={};
      for (const [k,entry] of Object.entries(visible)) {
        if (k.startsWith('scope.') && typeof entry?.value==='string' && entry.value) {
          out[k.slice(6)]=entry.value;
        }
      }
      return out;
    };
    const flashEntries=()=>Object.fromEntries(Object.entries(visible)
      .filter(([k,entry])=>isFlash(k) && flash.isPacked(entry?.value)).map(([k,entry])=>[k.slice(6),entry.value]));
    const reviewEntries=()=>Object.fromEntries(Object.entries(visible)
      .filter(([k,entry])=>k.startsWith('review.') && review.isPacked(entry?.value)).map(([k,entry])=>[k.slice(7),entry.value]));
    // A ticked question without a number was done once.
    const times=id=>{
      const n=visible['times.'+id]?.value;
      return visible['done.'+id]?.value===true ? (Number.isInteger(n) && n>1 ? n : 1) : 0;
    };
    const store={
      account,label,flush,show,pending:()=>queue.size,
      read(){ loadQueue(); project(); },
      relevant:key=>key===null || key.startsWith(prefix),
      has:(kind,id)=>visible[kind+'.'+id]?.value===true,
      size:kind=>ids(kind).length,
      set:(kind,id,on)=>enqueue(kind+'.'+id,Boolean(on)),
      times,
      setTimes(id,n) {
        n=Math.min(999,Math.max(0,n));
        const was=times(id)>0;
        if (n>1 || visible['times.'+id]) enqueue('times.'+id,n);
        if (was!==n>0) enqueue('done.'+id,n>0);
      },
      lastCourse:()=>visible.lastCourse?.value,
      setLastCourse(value) {
        if (value!==(visible.lastCourse?.value || 'math-aa/sl')) enqueue('lastCourse',value);
      },
      getScopes:scopeEntries,
      setScope:(id,token)=>enqueue('scope.'+id,typeof token==='string' && token ? token : false),
      deleteScope:id=>enqueue('scope.'+id,false),
      getFlash:flashEntries,
      setFlash:(id,value)=>enqueue('flash.'+id,value),
      getReview:id=>visible['review.'+id]?.value,
      getReviews:reviewEntries,
      setReview:(id,value)=>enqueue('review.'+id,value),
      notice:()=>localOnly.size ? 'Some changes are only in this tab until sync succeeds.' : '',
      unavailable:()=>localOnly.size>0,
      backup(){
        store.read();
        const scopes=scopeEntries();
        const out={format:'mathfolio-progress',version:1,saved:ids('saved'),done:ids('done')};
        const counts=out.done.filter(id=>times(id)>1).map(id=>[id,times(id)]);
        if (counts.length) out.times=Object.fromEntries(counts);
        if (Object.keys(scopes).length) out.scopes=scopes;
        const cards=flashEntries();
        if (Object.keys(cards).length) out.flash=cards;
        const results=reviewEntries();
        if (Object.keys(results).length) out.review=results;
        return out;
      },
      restore(file,seed=false) {
        const kinds=['saved','done'];
        if (file?.format!=='mathfolio-progress' || file.version!==1 ||
            !kinds.every(k=>Array.isArray(file[k]) && file[k].every(id=>typeof id==='string' && /^[A-Za-z0-9._-]{1,128}$/.test(id)))) throw Error();
        let added=0;
        // Keep the larger number. A question that is new here is counted with its tick below.
        const ticked=new Set(file.done);
        for (const [id,n] of Object.entries(file.times || {})) {
          if (!ticked.has(id) || !Number.isInteger(n) || n>999 || n<=Math.max(1,times(id))) continue;
          if (seed && (visible['times.'+id] || visible['done.'+id]?.value===false)) continue;
          if (times(id)) added++;
          enqueue('times.'+id,n,seed);
        }
        for (const kind of kinds) for (const id of file[kind]) {
          const key=kind+'.'+id;
          if (visible[key]?.value===true || (seed && visible[key])) continue;
          enqueue(key,true,seed);
          added++;
        }
        if (file.scopes && typeof file.scopes==='object' && !Array.isArray(file.scopes)) {
          for (const [sid,token] of Object.entries(file.scopes)) {
            if (!/^[A-Za-z0-9._-]{1,64}$/.test(sid) || typeof token!=='string' || !token || token.length>512) continue;
            const key='scope.'+sid;
            if (visible[key]?.value===token || (seed && visible[key])) continue;
            enqueue(key,token,seed);
            added++;
          }
        }
        for (const [id,value] of Object.entries(file.flash || {})) {
          if (!flash.isKey(id) || !flash.isPacked(value)) continue;
          const old=visible['flash.'+id]?.value;
          if (flash.merge(old,value)===flash.merge(old)) continue;
          enqueue('flash.'+id,value,seed);
          added++;
        }
        for (const [id,value] of Object.entries(file.review || {})) {
          const key='review.'+id, old=visible[key]?.value;
          if (!/^[A-Za-z0-9._-]{1,128}$/.test(id) || !review.isPacked(value) || (old && review.unpack(old).last>=review.unpack(value).last)) continue;
          enqueue(key,value,seed);
          added++;
        }
        return added;
      }
    };
    store.read();
    return store;
  }

  async function checkSession(importFor=null) {
    const current=++generation;
    checking=true;
    try {
      const data=await post('session');
      if (current!==generation) return;
      sessionUnknown=false;
      if (!data.account) { asGuest(); return; }
      active=createAccount(data);
      showSchedule(data.hasSchedule===true);
      if (data.account===importFor) {
        active.restore(guest.backup(),true);
        write(importedKey,'1');
      }
      active.show();
      status(active.pending() ? 'Waiting to sync' : 'Up to date');
      if (active.pending()) active.flush();
    } catch {
      if (current===generation) {
        message('Could not reach IBfolio. Guest mode is still available.');
        sessionUnknown=true;
      }
    } finally { checking=false; }
  }

  function loadGoogle() {
    if (window.google?.accounts?.id) return Promise.resolve();
    if (!googleReady) googleReady=new Promise((resolve,reject)=>{
      const script=document.createElement('script');
      script.src='https://accounts.google.com/gsi/client';
      script.onload=resolve;
      script.onerror=()=>{googleReady=null;script.remove();reject(Error());};
      document.head.append(script);
    });
    return googleReady;
  }

  async function startLogin() {
    const attempt=++loginAttempt;
    $('#google-button').replaceChildren();
    $('#login-retry').hidden=true;
    message('Loading Google sign-in…');
    try {
      const [config]=await Promise.all([post('google'),loadGoogle()]);
      if (!dialog.open || attempt!==loginAttempt || active) return;
      const googleId=window.google.accounts.id;
      googleId.initialize({client_id:config.clientId,nonce:config.nonce,auto_select:false,
        callback:async ({credential})=>{
          if (!dialog.open || attempt!==loginAttempt || active) return;
          const include=!$('#merge-label').hidden && $('#merge-guest').checked;
          message('Signing in…');
          try {
            const login=await post('login',{credential});
            await checkSession(include ? login.account : null);
            if (active?.account!==login.account) throw Error();
            write(changedKey,crypto.randomUUID());
            message('');
            dialog.close();
          } catch { loginError(); }
        }
      });
      googleId.renderButton($('#google-button'),{type:'standard',theme:'outline',size:'large',text:'signin_with',shape:'pill'});
      message('');
    } catch { if (attempt===loginAttempt) loginError(); }
  }
  function loginError() {
    message('Google sign-in is unavailable. Try again or continue as a guest.');
    $('#login-retry').hidden=false;
  }
  accountButton.onclick=()=>{
    message('');
    dialog.showModal();
    if (!active) {
      const guestScopes = Object.keys(guest.getScopes?.() || {}).length;
      $('#merge-label').hidden=!(guest.size('saved')+guest.size('done')+guestScopes+Object.keys(guest.getFlash?.() || {}).length+
        Object.keys(guest.getReviews?.() || {}).length);
      $('#merge-guest').checked=!read(importedKey);
      startLogin();
    }
  };
  dialog.addEventListener('close',()=>{loginAttempt++;});
  $('#login-retry').onclick=startLogin;
  $('#continue-guest').onclick=()=>dialog.close();
  $('#sync-now').onclick=()=>{message('');active?.flush();};
  $('#sign-out').onclick=async()=>{
    const store=active;
    if (!store) return;
    if (store.pending()) await store.flush();
    if (active!==store) return;
    if (store.unavailable()) { message('Wait for your changes to sync before signing out.'); return; }
    try {
      await post('logout',{account:store.account});
      window.google?.accounts?.id.disableAutoSelect();
      asGuest();
      write(changedKey,crypto.randomUUID());
      dialog.close();
    } catch { message('Could not sign out. Reconnect and try again.'); }
  };
  window.addEventListener('storage',e=>{
    if (e.key===changedKey) { asGuest();dialog.close(); checkSession(); }
    else if (active?.relevant(e.key) && e.newValue===null) active.flush();
  });
  function resume() {
    if (checking) return;
    if (active) active.flush();
    else if (sessionUnknown) checkSession();
  }
  window.addEventListener('online',resume);
  window.addEventListener('pageshow',e=>{if(e.persisted) resume();});
  document.addEventListener('visibilitychange',()=>{ if (!document.hidden) resume(); else if (active?.pending()) active.flush(); });
  status('');
  return checkSession();
};
