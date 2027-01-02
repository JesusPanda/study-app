// The daily plan at #/today and its short card on the landing page.
// It chooses questions that already exist, from saved results, exam dates and the time the student has.
//
// The plan must not change while it is being worked through, but every answer changes what is due.
// So the first look of each study day saves a few numbers per subject (the "facts") in localStorage and
// plan() always starts from those. They are made again when the day, the account or the subjects change.
// What is done is never stored: it is counted from saved results, so work from any page or device counts.
// Changing the time plans again from the same facts, which keeps the work already done.
(window.IBfolioPages ||= {}).today = (() => {
  'use strict';
  const storageKey = 'mathfolio.today', times = [15,30,60,90], minute = 60000;
  // Estimated minutes for one exam question, because the questions themselves are too large to load here.
  // Almost every economics question is a whole essay or data response, so it only fits a long session.
  const pace = {'math-aa':7,'math-ai':7,physics:5,chemistry:5,biology:5,economics:75};
  const rate = id => pace[id] || 5;
  // Flash questions take about 20 seconds.
  const isFlash = kind => ['flash','recall','new'].includes(kind);
  const cost = (kind,id,n) => isFlash(kind) ? Math.ceil(n/3) : n*rate(id);
  const clamp = (x,low,high) => Math.min(high,Math.max(low,x));
  const plural = (n,one,many) => `${n} ${n===1 ? one : many}`;
  const examText = days => days<1 ? 'Exam today' : days===1 ? 'Exam tomorrow' : `Exam in ${days} days`;
  let kit, flash, state = '', timer = 0, waited = 0, kept = null, observer = null;

  // Each subject: {id,level,questions,flash,exams:[{time,minutes}],due,mistakes,flashDue,fresh,weak,idle,seen}.
  // due counts exam questions to repeat. fresh is null until the flash questions are loaded. weak is 0 to 1 or null.
  // idle is the days since the last practice or null. now only matters through the study day and finished exams.
  // turn moves the rotation on when a finished plan is extended.
  function plan({subjects,minutes,now,turn=0}) {
    let all = subjects.filter(s=>s.questions || s.flash).map(s=>{
      const next = Math.min(...(s.exams || []).filter(e=>e.time+e.minutes*minute>now).map(e=>e.time));
      const days = next===Infinity ? null : flash.daysBetween(now,next);
      const idle = Math.min(3,s.idle ?? 3), load = ((s.due || 0)*rate(s.id)+(s.flashDue || 0)/3)/15;
      const urgency = days===null ? 0.6 : days<1 ? 2 : 0.6+5/(days+1);
      return {...s,due:s.questions && s.due || 0,flashDue:s.flash && s.flashDue || 0,fresh:s.flash ? s.fresh ?? 999 : 0,
        days,idle,over:Boolean(s.exams?.length) && days===null,light:days!==null && days<=1,spent:0,
        weight:urgency*(1+(s.weak ?? 0.3))*(1+0.2*idle)*(1+0.5*Math.min(1,load))};
    }).sort((a,b)=>a.id<b.id ? -1 : 1);
    if (all.some(s=>!s.over)) all = all.filter(s=>!s.over);
    if (!all.length) return [];

    // Exams today or tomorrow come first, then the heaviest subject. The others take turns:
    // the longest untouched first, and a daily rotation when that is equal.
    const m = all.length, slots = Math.min(m,minutes<30 ? 2 : minutes<60 ? (m>3 ? 3 : 2) : minutes<90 ? 4 : 5);
    const heavy = [...all].sort((a,b)=>b.weight-a.weight);
    const chosen = heavy.filter(s=>s.light).slice(0,slots);
    if (chosen.length<slots) chosen.push(heavy.find(s=>!chosen.includes(s)));
    const step = Math.max(1,slots-1), offset = (flash.daysBetween(Date.UTC(2026,0,1),now)+turn)*step%m;
    const place = new Map(all.map((s,i)=>[s,(i-offset+m)%m]));
    chosen.push(...all.filter(s=>!chosen.includes(s)).sort((a,b)=>b.idle-a.idle || place.get(a)-place.get(b)).slice(0,slots-chosen.length));
    chosen.sort((a,b)=>b.weight-a.weight);
    const total = chosen.reduce((n,s)=>n+s.weight,0);
    for (const s of chosen) s.budget = minutes*(chosen.length>1 ? Math.min(0.6,s.weight/total) : 1);

    const tasks = [];
    let left = minutes;
    const find = (s,test) => tasks.find(t=>t.s===s && test(t.kind));
    function add(s,kind,wanted) {
      const n = Math.min(Math.floor(wanted),isFlash(kind) ? left*3 : Math.floor(left/rate(s.id)));
      if (n<1) return false;
      const old = find(s,k=>k===kind), before = old ? cost(kind,s.id,old.n) : 0;
      if (old) old.n += n;
      else tasks.push({s,kind,n});
      const extra = cost(kind,s.id,(old ? old.n : n))-before;
      left -= extra; s.spent += extra;
      return true;
    }
    // Spaced repetition first. Before an exam this is all there is, with no new exam questions.
    for (const s of chosen) {
      if (s.due) add(s,'review',Math.min(s.due,Math.max(1,Math.round(s.budget*0.6/rate(s.id)))));
      if (s.flashDue) add(s,'flash',Math.min(s.flashDue,clamp(Math.floor(s.budget*(s.light ? 1 : 0.4))*3,6,24)));
      if (s.light && !s.spent) {
        if (s.fresh) add(s,'recall',Math.min(9,s.fresh));
        else if (s.questions) add(s,'mixed',2);
      }
    }
    const open = chosen.filter(s=>!s.light);
    for (const s of open) {
      if (!s.questions) continue;
      const n = Math.floor((s.budget-s.spent)/rate(s.id)+0.4);
      // The most urgent subject may use most of a long session for one whole essay.
      const essay = s===chosen[0] && rate(s.id)>30 && left>=rate(s.id)+10;
      add(s,'mixed',Math.min(12,n || (essay || !(s.spent || s.flash) ? 1 : 0)));
    }
    for (const s of open) {
      const spare = s.budget-s.spent;
      if (s.fresh && !find(s,isFlash) && (spare>=2 || !s.spent)) add(s,'new',Math.min(s.fresh,clamp(Math.floor(spare)*3,6,
        // Where exam questions are too long to fit, flash questions are the main practice.
        find(s,k=>k==='mixed') || rate(s.id)<=30 ? 15 : 30)));
    }
    // Use up the time that is left: more exam questions, then more flash questions.
    for (const limit of [12,20]) {
      for (const list of [open,all.filter(s=>!s.light && !chosen.includes(s))]) {
        for (let grew=true;grew;) {
          grew = false;
          for (const s of list) if (s.questions && (find(s,k=>k==='mixed')?.n || 0)<limit) grew = add(s,'mixed',1) || grew;
        }
      }
    }
    for (const s of [...chosen,...all.filter(s=>!chosen.includes(s))]) {
      if (left<2 || !s.flash) continue;
      // Before an exam, stay with what is due or a short recall set.
      const old = find(s,isFlash), room = Math.min(s.light ? Math.max(9,s.flashDue) : 24,24,s.flashDue+s.fresh)-(old?.n || 0);
      if (room>0 && (old || left>2)) add(s,old?.kind || (s.flashDue ? 'flash' : s.light ? 'recall' : 'new'),Math.min(room,left*3));
    }

    const rank = {review:0,flash:1,recall:1,mixed:2,new:3};
    return tasks.sort((a,b)=>rank[a.kind]-rank[b.kind] || b.s.weight-a.s.weight)
      .map(({s,kind,n})=>({kind,subject:s.id,level:s.level,n,minutes:cost(kind,s.id,n),why:why(s,kind,n)}));
  }
  function why(s,kind,n) {
    const soon = s.light ? examText(s.days)+'. ' : '';
    if (kind==='review') return soon+(s.mistakes ? plural(s.mistakes,'mistake is due','mistakes are due') : plural(s.due,'question is due','questions are due'));
    if (kind==='flash') return soon+plural(s.flashDue,'is due','are due')+(n>s.flashDue ? ', the rest are new' : '');
    if (s.light) return examText(s.days)+', so keep it light';
    if (!s.seen) return 'Not practised yet';
    if (kind==='new') return 'New questions';
    if (s.weak>=0.5) return 'Needs more practice';
    if (s.days!==null && s.days<=21) return examText(s.days);
    return s.idle>=3 ? 'Not practised for a few days' : 'Keeps your topics fresh';
  }

  // The time choice and today's facts. A copy stays in memory in case the browser blocks storage.
  function read() {
    try {
      const saved = JSON.parse(localStorage.getItem(storageKey));
      if (saved && typeof saved==='object') return saved;
    } catch {}
    return kept || {};
  }
  function write(change) {
    kept = {...read(),...change};
    try { localStorage.setItem(storageKey,JSON.stringify(kept)); } catch {}
  }
  const minutesNow = () => times.includes(read().minutes) ? read().minutes : 30;

  // Saved results by subject. Flash rows keep the saved form of the subtopic code.
  function history() {
    const exam = {}, short = {};
    for (const [id,value] of Object.entries(kit.progress().getReviews())) {
      const row = kit.review.unpack(value);
      if (row) (exam[kit.review.subjectOf(id)] ||= []).push(row);
    }
    for (const [key,value] of Object.entries(kit.progress().getFlash())) {
      const id = key.slice(0,key.indexOf('.'));
      for (const [n,row] of flash.unpack(value)) (short[id] ||= []).push({...row,key,n});
    }
    return {exam,short};
  }
  // Subjects from Mocks 2027. Before those are chosen, the ones already opened or practised.
  function courses({exam,short}) {
    const chosen = kit.mockEntries().map(({spec})=>({id:spec.subject,level:spec.level,mock:true}));
    const ids = new Set([(kit.progress().lastCourse() || '').split('/')[0],...Object.keys(exam),...Object.keys(short)]);
    const list = chosen.length ? chosen : kit.subjects.all().filter(s=>ids.has(s.id)).map(s=>({id:s.id,level:kit.levelFor(s.id)}));
    return list.map(c=>({...c,exams:c.mock ? kit.examsFor(c.id,c.level) : [],flash:flash.subjects.includes(c.id),
      questions:kit.catalog[c.id][c.level==='hl' ? 'pastPaperCount' : 'pastPaperSlCount']>0}));
  }
  // Flash answers the student could be shown. Until the questions load, go by the syllabus alone.
  function reachable(c,rows=[]) {
    const cards = kit.flashCards(c.id,c.level);
    const codes = new Set(kit.codesFor(c.id,c.level).map(code=>flash.key(c.id,code)));
    const ids = new Set(cards.map(card=>flash.key(c.id,card.code)+'#'+card.n));
    return {cards:cards.length,rows:rows.filter(r=>codes.has(r.key) && (!cards.length || ids.has(r.key+'#'+r.n)))};
  }
  function factsFor(c,{exam,short},now) {
    const start = flash.dayStart(now), before = row => row.last<start;
    const rows = exam[c.id] || [], due = rows.filter(r=>before(r) && r.due<=now);
    const cards = short[c.id] || [], known = reachable(c,cards);
    const flashDue = known.rows.filter(r=>before(r) && r.due<=now).length;
    const recent = rows.filter(before).sort((a,b)=>b.last-a.last).slice(0,20), met = known.rows.filter(before);
    const signs = [];
    if (recent.length>2) signs.push(recent.filter(r=>r.rating<3).length/recent.length);
    if (met.length>5) signs.push(Math.min(1,2*(1-met.reduce((n,r)=>n+flash.recallChance(r,start),0)/met.length)));
    const last = Math.max(...[...rows,...cards].filter(before).map(r=>r.last));
    return {id:c.id,level:c.level,due:due.length,mistakes:due.filter(r=>r.rating<3).length,flashDue,
      fresh:known.cards ? known.cards-known.rows.length : null,
      // Flash answers from earlier today do not count towards the ones that are still due.
      flashFrom:flashDue ? cards.filter(r=>!before(r)).length : 0,
      weak:signs.length ? signs.reduce((a,b)=>a+b)/signs.length : null,
      idle:last>0 ? flash.daysBetween(last,now) : rows.length+cards.length ? 0 : null,seen:rows.length+cards.length>0};
  }
  function dayFacts(list,saved,now) {
    const day = flash.dayStart(now);
    const key = [kit.progress().account || 'guest',...list.map(c=>c.id+'/'+c.level)].join(' ');
    const old = read().day;
    if (old?.day===day && old.key===key && old.facts?.length===list.length) return old;
    const made = {day,key,facts:list.map(c=>factsFor(c,saved,now)),more:[]};
    // Until sign-in is known these may be another student's results.
    if (!kit.checkingSession()) write({day:made});
    return made;
  }
  // Once the flash questions are loaded, leave out those the student has switched off or finished.
  function refineFacts(now) {
    const saved = history(), list = courses(saved), today = dayFacts(list,saved,now);
    if (kit.checkingSession()) return;
    let changed = false;
    today.facts.forEach((f,i)=>{
      const exact = f.fresh===null && factsFor(list[i],saved,now);
      if (!exact || exact.fresh===null) return;
      const done = (saved.short[f.id] || []).filter(r=>r.last>=today.day).length;
      f.flashDue = Math.min(f.flashDue,exact.flashDue+done-f.flashFrom);
      f.fresh = exact.fresh+done;
      changed = true;
    });
    if (changed) write({day:today});
  }

  // Work done today in each subject. Clearing a due question counts as review and other exam questions as mixed practice.
  function doneToday(f,{exam,short},now) {
    const start = flash.dayStart(now), rows = exam[f.id] || [], today = r => r.last>=start;
    const waiting = rows.filter(r=>!today(r) && r.due<=now).length, review = Math.max(0,f.due-waiting);
    return {review,mixed:Math.max(0,rows.filter(today).length-review),
      flash:Math.max(0,(short[f.id] || []).filter(today).length-f.flashFrom)};
  }
  const stream = kind => isFlash(kind) ? 'flash' : kind;
  // Everything the page and the card show, or null when no subject is known.
  function readPlan(now=Date.now()) {
    const saved = history(), list = courses(saved);
    if (!list.length) return null;
    const today = dayFacts(list,saved,now), work = {}, used = {};
    const facts = today.facts.map((f,i)=>({...f,...list[i]}));
    for (const f of facts) work[f.id] = doneToday(f,saved,now);
    const tasks = plan({subjects:facts,minutes:minutesNow(),now}).map(t=>{
      // Two tasks never share the same work.
      const key = t.subject+stream(t.kind), from = used[key] || 0;
      used[key] = from+t.n;
      return {...t,from};
    });
    for (const t of [...tasks,...(today.more || [])]) {
      t.done = clamp(work[t.subject][stream(t.kind)]-t.from,0,t.n);
      if (isFlash(t.kind)) {
        // Nothing is left to ask, for example after choosing fewer topics.
        const cards = kit.flashCards(t.subject,t.level), n = cards.length && flash.counts(cards,kit.flashStates(t.subject),now);
        if (n && !n.due && !n.fresh) t.done = t.n;
      }
      const extra = !tasks.includes(t);
      if (extra) tasks.push(t);
      t.key = [extra ? 'more' : 'plan',t.subject,t.kind,t.from].join('-');
    }
    // Some due questions cannot be shown again, for example after changing level, so any task can be skipped for the day.
    const kept = tasks.filter(t=>t.done>=t.n || !today.skipped?.includes(t.key));
    return {now,saved,list,today,work,tasks:kept,next:kept.find(t=>t.done<t.n)};
  }
  function extend() {
    const view = readPlan(), {list,saved,now,today,work} = view;
    const turn = today.more.length+1;
    const subjects = list.map(c=>{
      const f = factsFor(c,saved,now), did = work[c.id];
      return {...f,...c,idle:did.review+did.mixed+did.flash ? 0 : f.idle};
    });
    const more = plan({subjects,minutes:15,now,turn}).map(t=>({...t,from:work[t.subject][stream(t.kind)]}));
    today.more.push(...more);
    write({day:today});
    draw();
  }
  function skip(key) {
    const {today} = readPlan();
    today.skipped = [...(today.skipped || []),key];
    write({day:today});
    draw();
    kit.$('#today-tasks [data-key]')?.focus({preventScroll:true});
  }

  const name = t => `${kit.subjects.get(t.subject).shortName} ${t.level.toUpperCase()}`;
  const what = t => isFlash(t.kind) ? kit.count(t.n,'flash question') : t.kind==='review' ? kit.count(t.n,'exam question')+' to try again' :
    t.n===1 ? '1 exam question' : `${t.n} mixed exam questions`;
  function link(t,mock) {
    if (isFlash(t.kind)) return kit.flashLink(t.subject,t.level);
    return `#/practice/${t.subject}/${t.level}?mode=${t.kind}&n=${Math.max(1,t.n-t.done)}${t.kind==='mixed' && mock ? '&topics=mocks' : ''}`;
  }
  const minutesLeft = tasks => tasks.reduce((n,t)=>n+t.minutes*(1-t.done/t.n),0);
  const about = n => `about ${kit.count(Math.max(1,Math.round(n)),'minute')}`;
  const accent = id => kit.escape(kit.subjects.get(id).accent);

  function taskHtml(t,view) {
    const {escape,icon} = kit, current = t===view.next, finished = t.done>=t.n;
    const href = escape(link(t,view.list[0].mock)), verb = t.done ? 'Continue' : 'Start';
    const label = escape(`${verb} ${name(t)}: ${what(t)}`);
    const some = t.done>0 && !finished;
    return `<li class="${current ? 'panel today-next' : 'today-task'}" data-accent="${accent(t.subject)}">
      <span class="subject-icon">${icon(finished ? 'done' : kit.subjects.get(t.subject).icon)}</span>
      <div><strong>${escape(name(t))}</strong><span class="today-what">${what(t)}</span>
        <small>${finished ? 'Done' : `${escape(t.why)} · ${t.minutes} min`}</small>
        ${some ? `<progress value="${t.done}" max="${t.n}" aria-label="${escape(what(t))}"></progress><small>${t.done} of ${t.n} done</small>` : ''}</div>
      ${finished ? '' : `<a class="btn ${current ? 'primary' : 'soft'}" data-key="${t.key}" href="${href}" aria-label="${label}">${verb}${current ? icon('right') : ''}</a>`}
      ${current ? `<button type="button" class="btn link" data-action="today-skip" data-value="${t.key}" aria-label="${escape(`Skip ${name(t)}: ${what(t)} for today`)}">Skip for today</button>` : ''}</li>`;
  }
  function tasksHtml(view) {
    const {tasks,next} = view, rest = tasks.filter(t=>t!==next && t.done<t.n), finished = tasks.filter(t=>t.done>=t.n);
    const list = (title,items) => items.length ? `<h2>${title}</h2><ul class="today-list">${kit.join(items,t=>taskHtml(t,view))}</ul>` : '';
    return (next ? list('Do this next',[next]) : `<div class="panel today-finished"><h2>${finished.length ? 'That’s today’s plan done' : 'Nothing left for today'}</h2>
        <p>You can stop here. There will be a new plan tomorrow.</p>${kit.button('today-more','Do a bit more','plus').replace('<button','<button data-key="more"')}</div>`)+
      list('After that',rest)+list('Done',finished);
  }
  const dayName = time => new Intl.DateTimeFormat('en-GB',{weekday:'long',day:'numeric',month:'long'}).format(time);
  function examsHtml({list,now}) {
    const rows = list.flatMap(c=>c.exams.filter(e=>e.time+e.minutes*minute>now).map(e=>({...e,c}))).sort((a,b)=>a.time-b.time);
    if (!rows.length) return '';
    const days = e => flash.daysBetween(now,e.time), first = days(rows[0]), groups = new Map();
    const week = rows.filter(e=>days(e)<=7);
    for (const e of week.length ? week : rows.slice(0,1)) groups.set(e.date,[...(groups.get(e.date) || []),e]);
    return `<section class="panel mock-exams"><div class="mock-title"><h2>Next exam ${first<1 ? 'today' : first===1 ? 'tomorrow' : `in ${first} days`}</h2>
        ${kit.mocks.exams.draft ? '<span class="pill t3">Draft timetable</span>' : ''}</div>
      ${week.length>1 ? '<p>Your exams in the next 7 days.</p>' : ''}
      <div>${kit.join([...groups.values()],items=>`<section><h3>${dayName(items[0].time)}</h3><ul>${kit.join(items,e=>
        `<li data-accent="${accent(e.c.id)}"><time datetime="${e.date}T${e.start}">${e.start}</time>
          <strong>${kit.escape(name({subject:e.c.id,level:e.c.level}))}</strong><span>${kit.escape(e.paper)} · ${e.minutes} min</span></li>`)}</ul></section>`)}</div></section>`;
  }
  // Weak can mean missed answers or ones not seen for a while: subtopics with at least three flash answers and a poor chance of being remembered in three days.
  function weakest({list,saved,now}) {
    const open = list.filter(c=>!c.exams.length || c.exams.some(e=>e.time+e.minutes*minute>now)), found = [];
    for (const c of open.length ? open : list) for (const code of kit.codesFor(c.id,c.level)) {
      const rows = (saved.short[c.id] || []).filter(r=>r.key===flash.key(c.id,code));
      if (rows.length<3) continue;
      const chance = rows.reduce((n,r)=>n+flash.recallChance(r,flash.addDays(now,3)),0)/rows.length;
      if (chance<0.8) found.push({c,code,chance});
    }
    return found.sort((a,b)=>a.chance-b.chance).slice(0,3);
  }
  // The question bank, limited to one subtopic by an ordinary study scope link.
  const topicLink = (c,code) => `#/${c.id}/${c.level}?scope=`+encodeURIComponent(window.IBfolioScopes.encode({subject:c.id,level:c.level,
    name:kit.topicName(c.id,c.level,code).slice(0,60),subtopics:[code],sourceType:'past-paper'}));
  function weakHtml(view) {
    const found = weakest(view);
    return found.length ? `<section class="panel today-weak"><h2>Weakest topics</h2><p>You missed these flash questions or have not seen them for a while.</p><ul>${kit.join(found,({c,code})=>{
      const href = c.questions ? topicLink(c,code) : kit.flashLink(c.id,c.level);
      return `<li data-accent="${accent(c.id)}"><a data-key="weak-${kit.escape(c.id+code)}" href="${kit.escape(href)}"><span><strong>${kit.escape(kit.topicName(c.id,c.level,code))}</strong>
        <small>${kit.escape(name({subject:c.id,level:c.level}))}</small></span><span class="today-go">Practise${kit.icon('right')}</span></a></li>`;})}</ul></section>` : '';
  }

  // Replace a part of the page only when it changed, and keep keyboard focus where it was.
  function set(el,html) {
    if (!el || el.todayHtml===html) return;
    const key = el.contains(document.activeElement) && document.activeElement.dataset.key;
    el.innerHTML = el.todayHtml = html;
    if (key) ([...el.querySelectorAll('[data-key]')].find(x=>x.dataset.key===key) || el.querySelector('[data-key]'))?.focus({preventScroll:true});
  }
  const shells = {
    loading:()=>'<h1>Today</h1><p role="status">Loading your plan…</p>',
    choose:()=>`<h1>Today</h1><p>This page plans what to study each day from your exam dates, your past answers and the time you have.
      Choose your subjects to start.</p><a class="btn primary" href="#/mocks-2027">Choose my subjects ${kit.icon('right')}</a>`,
    empty:()=>`<h1>Today</h1><p>The app has no questions for your subjects yet, so there is nothing to plan. Your topic lists are still there to use as a checklist.</p>
      <a class="btn primary" href="#/mocks-2027">See my topics</a>`,
    plan:()=>'<h1>Today</h1><p id="today-date"></p>'
  };
  function draw() {
    const view = readPlan(), ready = view?.list.some(c=>c.questions || c.flash);
    const waiting = kit.checkingSession() && waited<40;
    const wanted = ready ? 'plan' : waiting ? 'loading' : view ? 'empty' : 'choose';
    if (wanted!==state) {
      state = wanted;
      kit.show(`<div id="today"><div class="mocks-head">${shells[state]()}</div>
        ${state==='plan' ? `<div class="today-grid"><div><fieldset class="today-time"><legend>How long do you have?</legend>
          <div class="segments">${kit.join(times,n=>`<label><input type="radio" name="today-minutes" value="${n}"><span>${n} min</span></label>`)}</div></fieldset>
          <p id="today-status" role="status"></p><div id="today-tasks"></div><div id="today-note"></div></div>` : '<div class="today-grid">'}
        <div id="today-side"><div id="today-exams"></div><div id="today-weak"></div><div id="today-schedule"></div></div></div></div>`);
    }
    if (ready) {
      const {tasks,next} = view, finished = tasks.filter(t=>t.done>=t.n).length;
      kit.$('#today-date').textContent = dayName(view.now-4*60*minute);
      for (const box of kit.$$('[name=today-minutes]')) box.checked = +box.value===minutesNow();
      const text = !next ? '' : `${finished ? `${finished} of ${tasks.length} done` : kit.count(tasks.length,'task')}, ${about(minutesLeft(tasks))}${finished ? ' left' : ''}.`;
      if (kit.$('#today-status').textContent!==text) kit.$('#today-status').textContent = text;
      set(kit.$('#today-tasks'),tasksHtml(view));
      set(kit.$('#today-note'),view.list[0].mock ? '' :
        '<p class="today-note">This uses the subjects you have opened. <a href="#/mocks-2027">Choose your subjects</a> to plan around your exam dates.</p>');
    }
    set(kit.$('#today-exams'),view && state!=='loading' ? examsHtml(view) : '');
    set(kit.$('#today-weak'),ready ? weakHtml(view) : '');
    drawSchedule();
    settle();
  }
  // The planner button exists only for some accounts and can appear or go at any time.
  function drawSchedule() {
    set(kit.$('#today-schedule'),kit.$('#schedule-button') ? kit.button('today-schedule','Open My Schedule','clock').replace('<button','<button data-key="schedule"') : '');
  }
  // Nothing announces the end of the sign-in check for a guest, so look again until it is over.
  function settle() {
    if (timer || !kit.checkingSession()) return;
    timer = setTimeout(()=>{
      timer = 0;
      waited++;
      if (kit.checkingSession() && waited!==40) {settle();return;}
      if (state) draw();
      else if (kit.$('#today-card')) card(kit.$('#today-card'));
    },100);
  }
  function card(el) {
    const view = readPlan();
    let html = '';
    // Mocks 2027 already invites new students on the landing page, so stay out of the way until then.
    if (view?.list.some(c=>c.questions || c.flash)) {
      const t = view.next;
      html = `<div class="panel mocks-card" ${t ? `data-accent="${accent(t.subject)}"` : ''}><div><h2>Today</h2>
        <p>${t ? `<strong>${kit.escape(name(t))}: ${what(t)}.</strong> ${kit.escape(t.why)}.` : 'Today’s plan is done.'}</p></div>
        <div class="mock-links">${t ? `<a class="btn primary" data-key="start" href="${kit.escape(link(t,view.list[0].mock))}">${t.done ? 'Continue' : 'Start'} ${kit.icon('right')}</a>` : ''}
          <a class="btn" data-key="plan" href="#/today">See today’s plan</a></div></div>`;
    }
    set(el,html);
    settle();
  }

  return {
    title:'Today',plan,card,
    init(k) {kit = k;flash = k.flash;},
    async open(args,query,current) {
      state = '';
      draw();
      observer = new MutationObserver(drawSchedule);
      observer.observe(kit.$('header'),{childList:true,subtree:true});
      // Small files. Exact numbers of new questions and the student's topic choices need them.
      await Promise.allSettled(flash.subjects.map(kit.loadFlash));
      if (!current()) return;
      refineFacts(Date.now());
      draw();
    },
    action(action,value) {
      if (action==='skip') skip(value);
      if (action==='more') extend();
      if (action==='schedule') kit.$('#schedule-button')?.click();
    },
    change(el) {
      if (el.name!=='today-minutes') return;
      const {day} = read();
      // Extra tasks belong to the old length. Their answers still count in the new plan.
      write({minutes:+el.value,...(day ? {day:{...day,more:[]}} : {})});
      draw();
    },
    progressChanged() {draw();},
    close() {
      observer?.disconnect();
      clearTimeout(timer);
      timer = 0;
      state = '';
    }
  };
})();
