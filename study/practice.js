// Practice: mixed sets, reviews, learning a method in stages and naming the method.
// Everything on these pages reuses past-paper questions, their archetypes and their solution steps.
// Only mixed sets, reviews and the last stage of a method save a result.
(window.IBfolioPages ||= {}).practice = (() => {
  'use strict';
  const day = 86400000;
  let kit, s, level, problems = [], params = new URLSearchParams(), current = () => false;
  let view = '', run = null, q = null;
  // Kept while the tab is open. An empty topics value means the mock topics when there are any.
  const prefs = {topics:'',n:5};

  // Choosing questions. Nothing here touches the page, so tests/practice.cjs can run it directly.
  const text = p => [p.statementLatex,...(p.parts || []).map(x=>x.promptLatex)].join(' ');
  // A few Biology questions were withheld from the published paper, so only their number is known.
  const withheld = p => /^This question was omitted from the published/.test(p.statementLatex || '');
  const usable = p => p.msAvailable!==false && !window.IBfolioReview.isDisputed(p.id) && !withheld(p) && Boolean(p.options?.length ? p.correctOption : p.steps.length || p.finalAnswerLatex);
  const teachable = p => p.msAvailable!==false && !p.options?.length && p.steps.length>=3;
  const shuffled = list => list.map(x=>[Math.random(),x]).sort((a,b)=>a[0]-b[0]).map(x=>x[1]);
  const group = (list,key) => {
    const out = new Map();
    for (const x of list) out.set(key(x),[...(out.get(key(x)) || []),x]);
    return out;
  };
  // SL and HL papers share some questions word for word.
  function distinct(list) {
    const seen = new Set();
    return list.filter(p=>{
      const key = text(p)+JSON.stringify([p.options,p.diagramImages?.length]);
      return !seen.has(key) && seen.add(key);
    });
  }
  // Subtopics whose latest result was "no idea" or "lost marks".
  function weakTopics(list,result) {
    const latest = new Map();
    for (const p of list) {
      const r = result(p);
      if (r && !(latest.get(p.subtopic)?.last>=r.last)) latest.set(p.subtopic,r);
    }
    return new Set([...latest].filter(([,r])=>r.rating<3).map(([code])=>code));
  }
  // Reorder so that the same subtopic does not come twice in a row when that can be avoided.
  function spaced(list) {
    const groups = [...group(list,p=>p.subtopic).values()].map(x=>[...x]), out = [];
    while (out.length<list.length) {
      const left = groups.filter(g=>g.length).sort((a,b)=>b.length-a.length);
      const next = left.find(g=>g[0].subtopic!==out.at(-1)?.subtopic) || left[0];
      out.push(next.shift());
    }
    return out;
  }
  // A mixed set: different subtopics first, then different methods, then a balance of short and written questions.
  // Inside that, new questions and weak subtopics come first, and long questions wait. A set stays under two hours.
  function pick(pool,n,{result=()=>null,tried=()=>false,minutes=p=>p.marks,now=Date.now(),limit=120}={}) {
    const weak = weakTopics(pool,result), used = new Map(), out = [];
    const list = distinct(shuffled(pool.filter(usable))), kind = p => p.options?.length ? 'choice' : 'written';
    const mixedKinds = new Set(list.map(kind)).size>1;
    const base = new Map(list.map(p=>{
      const r = result(p);
      const history = !r ? (tried(p) ? 0 : 3) : now-r.last<14*day ? -6 : r.due<=now ? 1 : 0;
      return [p,history+(weak.has(p.subtopic) ? 2 : 0)-1.5*Math.log2(Math.max(1,minutes(p)/12))+Math.random()*2.5];
    }));
    const times = key => used.get(key) || 0;
    let total = 0;
    while (out.length<n) {
      let best = null, top = -Infinity;
      for (const p of list) {
        if (out.includes(p) || (out.length && total+minutes(p)>limit)) continue;
        const score = base.get(p)-20*times('s'+p.subtopic)-10*times('a'+p.archetype)-
          (mixedKinds && times(kind(p))>=Math.ceil(n*0.6) ? 8 : 0);
        if (score>top) {best = p;top = score;}
      }
      if (!best) break;
      out.push(best);
      total += minutes(best);
      for (const key of ['s'+best.subtopic,'a'+best.archetype,kind(best)]) used.set(key,times(key)+1);
    }
    return spaced(shuffled(out));
  }
  const dueList = (list,result,now=Date.now()) => list.filter(p=>usable(p) && result(p)?.due<=now).sort((a,b)=>result(a).due-result(b).due);

  // Methods with enough written questions to learn from, by archetype name.
  const methods = list => new Map([...group(list.filter(teachable),p=>p.archetype)].map(([name,all])=>[name,distinct(all)]).filter(([,all])=>all.length>=3));
  const rank = p => ['Easy','Medium','Hard'].indexOf(p.difficulty);
  // Each stage hides more of the solution. Three questions are enough if the third is done alone.
  function stages(list,result=()=>null) {
    const kinds = list.length>3 ? ['full','last','first','alone'] : ['full','last','alone'];
    const sorted = [...list].sort((a,b)=>rank(a)-rank(b) || a.marks-b.marks);
    const alone = sorted.slice(kinds.length-1);
    return kinds.map((kind,i)=>({kind,p:kind==='alone' ? alone.find(p=>!result(p)) || alone[0] : sorted[i]}));
  }

  // Word stems, without LaTeX commands or words that say little about the method.
  const filler = new Set(['with','from','into','that','this','their','using','than','intro','basic','problems','laws','theory','effect','effects','properties',
    'functions','equations','graphs','curves']);
  const stems = value => new Set((value.toLowerCase().replace(/\\[a-z]+/g,' ').match(/\p{L}{4,}/gu) || []).filter(w=>!filler.has(w)).map(w=>w.slice(0,6)));
  const generic = name => /^(other|mixed|general|misc|various|basic|intro)\b|data analysis/i.test(name);
  const overlap = (a,b) => [...a].filter(w=>b.has(w)).length;
  // True when the question already uses at least half of the words in the method's name.
  function givesAway(p) {
    const name = stems(p.archetype), words = stems(text(p)+' '+(p.options || []).map(o=>o.textLatex ?? o).join(' '));
    return !name.size || overlap(name,words)*2>=name.size;
  }
  const nameable = p => !generic(p.archetype) && text(p).trim().length>20 && text(p).length<900 && !givesAway(p);
  // Three wrong names: the same topic first. Skips names close to the right one and other methods the question may use.
  function otherNames(p,list) {
    const own = stems(p.archetype), found = new Map();
    for (const x of list) if (!found.has(x.archetype) || x.topic===p.topic) found.set(x.archetype,x);
    const close = name => {const words = stems(name);return overlap(own,words)*2>=Math.min(own.size,words.size);};
    const all = shuffled([...found.values()]).filter(x=>x.archetype!==p.archetype && !generic(x.archetype) &&
      !close(x.archetype) && !p.secondarySubtopics?.includes(x.subtopic));
    return all.sort((a,b)=>(b.topic===p.topic)-(a.topic===p.topic)).slice(0,3).map(x=>x.archetype);
  }
  function namingSet(pool,all,n=10) {
    const chosen = [], list = distinct(shuffled(pool.filter(nameable))), times = new Map();
    while (chosen.length<n && list.length) {
      const least = Math.min(...list.map(p=>times.get(p.archetype) || 0));
      const [p] = list.splice(list.findIndex(x=>(times.get(x.archetype) || 0)===least),1);
      times.set(p.archetype,least+1);
      const others = otherNames(p,all);
      if (others.length===3) chosen.push({p,names:shuffled([p.archetype,...others])});
    }
    return chosen;
  }

  // Addresses and small pieces of text.
  const home = () => `#/practice/${s.id}/${level}`;
  const link = (mode,extra={}) => home()+'?'+new URLSearchParams({mode,topics:topics(),...(mode==='mixed' || mode==='review' ? {n:prefs.n} : {}),...extra});
  const result = p => kit.resultFor(p);
  const mockPool = () => {
    const codes = new Set(kit.mockTopics(s.id,level));
    return problems.filter(p=>codes.has(p.subtopic));
  };
  const topics = () => prefs.topics!=='all' && mockPool().length ? 'mocks' : 'all';
  const pool = () => topics()==='mocks' ? mockPool() : problems;
  function minutes(p) {
    const own = s.papers.find(x=>x.code===p.paper && x[level+'Marks']);
    const refs = own ? [own] : kit.subjects.papersFor(s,level), total = key => refs.reduce((n,x)=>n+x[level+key],0);
    return p.marks*total('Minutes')/total('Marks');
  }
  function timeText(list) {
    const exact = list.reduce((n,p)=>n+minutes(p),0);
    const m = exact<10 ? Math.ceil(exact) : Math.round(exact/5)*5;
    return m<60 ? m+' min' : Math.floor(m/60)+' h'+(m%60 ? ' '+m%60+' min' : '');
  }
  const mixedSet = n => pick(pool(),n,{result,minutes,tried:p=>kit.progress().has('done',kit.progressId(p))});
  const courseName = () => kit.escape(s.shortName)+' '+level.toUpperCase();
  const topicName = p => kit.escape(kit.topicName(s.id,level,p.subtopic));
  const segments = (label,name,options,value) => `<div class="segments" role="radiogroup" aria-label="${kit.escape(label)}">${kit.join(options,([v,title])=>
    `<label><input type="radio" name="${name}" data-practice-set="${name}" value="${v}" ${String(value)===String(v) ? 'checked' : ''}><span>${title}</span></label>`)}</div>`;
  const levelOptions = [['sl','SL'],['hl','HL']];

  function hub() {
    view = 'hub';
    document.title = 'Practice · IBfolio';
    const now = Date.now(), saved = new Map(), {escape,icon,join} = kit;
    for (const [id,value] of Object.entries(kit.progress().getReviews())) {
      const subjectId = kit.review.subjectOf(id), n = saved.get(subjectId) || {due:0,all:0};
      n.all++;
      if (kit.review.unpack(value).due<=now) n.due++;
      saved.set(subjectId,n);
    }
    const mine = new Set(kit.mockEntries().map(e=>e.spec.subject));
    const list = kit.subjects.all().filter(x=>kit.catalog[x.id]?.pastPaperCount).sort((a,b)=>mine.has(b.id)-mine.has(a.id));
    kit.show(`<div id="practice"><div class="mocks-head"><h1>Practice</h1>
      <p>Work through real exam questions. The ones that go wrong come back soon, and the ones you get right come back later.</p></div>
      <div class="flash-subjects">${join(list,x=>{
        const l = kit.levelFor(x.id), n = saved.get(x.id) || {due:0,all:0}, stats = kit.catalog[x.id];
        const to = `#/practice/${x.id}/${l}`;
        return `<section class="panel" data-accent="${x.accent}" data-subject="${x.id}">
          <div class="flash-subject"><span class="subject-icon">${icon(x.icon)}</span><h2>${escape(x.shortName)}</h2>
            ${segments(x.shortName+' level','level-'+x.id,levelOptions,l)}</div>
          <p>${n.due ? `<strong>${n.due} to review</strong>` : `Nothing to review ${n.all ? 'right now' : 'yet'}`}</p>
          <small>${n.all ? n.all+' answered so far' : kit.count(l==='hl' ? stats.pastPaperCount : stats.pastPaperSlCount)+' from past papers'}</small>
          <div class="mock-actions"><a class="btn primary" href="${to}">Practise</a>
            ${n.due ? `<a class="btn" href="${to}?mode=review">Review ${n.due}</a>` : ''}</div></section>`;
      })}</div>
      <nav class="practice-more" aria-label="Other ways to study">${join([
        ['#/today','target','Today','Your plan for today'],
        ['#/flash','bolt','Flash questions','Short questions for a spare minute'],
        ['#/mocks-2027','cap',escape(kit.mocks.name),'Your topics and exam dates']
      ],([to,symbol,title,detail])=>`<a class="panel" href="${to}">${icon(symbol)}<span><b>${title}</b><small>${detail}</small></span>${icon('right')}</a>`)}</nav></div>`);
  }

  function subjectHome() {
    view = 'home';
    document.title = s.shortName+' practice · IBfolio';
    const {icon,count} = kit, due = dueList(problems,result).length, sample = mixedSet(prefs.n);
    const later = problems.map(result).filter(r=>r?.due>Date.now()).map(r=>r.due);
    const named = methods(pool()).size, mocks = mockPool().length;
    const mode = (to,symbol,title,detail,status,strong) => `<a class="panel practice-mode${strong ? ' strong' : ''}" href="${kit.escape(to)}">
      <span class="subject-icon">${icon(symbol)}</span><span><b>${title}</b><span>${detail}</span><small>${status}</small></span>${icon('right')}</a>`;
    kit.show(`<div id="practice"><a class="btn link practice-back" href="#/practice">${icon('back')}All subjects</a>
      <div class="mocks-head practice-title"><h1>${kit.escape(s.shortName)} practice</h1>${segments('Level','level',levelOptions,level)}</div>
      <div class="practice-options">${mocks ? `<div><span>Topics</span>${segments('Topics','topics',[['mocks','My mock topics'],['all','All topics']],topics())}</div>` : ''}
        <div><span>Questions in a set</span>${segments('Questions in a set','n',[[3,'3'],[5,'5'],[10,'10']],prefs.n)}</div></div>
      <div class="practice-modes">
        ${mode(link('review'),'reset','Review mistakes','Questions you have answered come back here when it is time to try them again.',
          due ? `${due} due now` : later.length ? `Nothing due. The next one is due ${kit.when(Math.min(...later))}.` : 'Nothing to review yet',due)}
        ${mode(link('mixed'),'shuffle','Mixed practice','Topics and methods are mixed, so you have to work out what each question needs.',
          sample.length ? `${count(sample.length)}, about ${timeText(sample)}` : 'No questions for these topics yet',!due)}
        ${mode(link('learn'),'layers','Learn a method','Start from a full solution, then do more of it yourself each time.',
          named ? count(named,'method')+' to choose from' : 'No methods for these topics yet')}
        ${mode(link('method'),'search','Name the method','Read a question and pick the method it needs. No working out.','Up to 10 questions. Nothing is saved.')}
      </div></div>`,{accent:s.accent});
  }

  function methodList(message='') {
    view = 'list';
    document.title = `Learn a method · ${s.shortName} · IBfolio`;
    const found = methods(pool()), {escape,icon} = kit;
    const groups = kit.subjects.topicsFor(s,level,true).map(t=>[t,[...found].filter(([,all])=>all[0].topic===t.topic)
      .sort((a,b)=>a[1][0].subtopic.localeCompare(b[1][0].subtopic,'en',{numeric:true}))]).filter(([,items])=>items.length);
    kit.show(`<div id="practice"><a class="btn link practice-back" href="${home()}">${icon('back')}${escape(s.shortName)} practice</a>
      <div class="mocks-head"><h1>Learn a method</h1><p>You get up to four questions of the same kind. Each one shows you less of the solution.</p></div>
      ${message ? `<div class="notice">${message}</div>` : ''}
      ${found.size ? `<label class="search practice-search">${icon('search')}<input type="search" data-practice-search placeholder="Find a method" aria-label="Find a method"></label>
      <p role="status" class="sr-only" id="practice-found"></p><p id="practice-none" hidden>No method matches. Try another word.</p>
      ${kit.join(groups,([t,items])=>`<section class="practice-methods"><h2>${escape(t.name)}</h2><div class="panel">${kit.join(items,([name,all])=>
        `<a href="${escape(link('learn',{method:name}))}" data-find="${escape((name+' '+all[0].subtopic+' '+kit.topicName(s.id,level,all[0].subtopic)).toLowerCase())}">
          <span><b>${escape(name)}</b><small>${escape(all[0].subtopic)} ${topicName(all[0])}</small></span><small>${kit.count(all.length)}</small>${icon('right')}</a>`)}</div></section>`)}` :
      `<p>There are not enough worked questions for these topics yet.</p>${topics()==='mocks' ? `<p><a class="btn primary" href="${escape(link('learn',{topics:'all'}))}">Show all topics</a></p>` : ''}`}</div>`,{accent:s.accent});
  }

  // One question at a time. draw() builds a new question, update() changes only what the student just did.
  const names = {mixed:'Mixed practice',review:'Review',method:'Name the method'};
  function message(title,body,actions) {
    run = q = null;
    kit.show(`<div id="practice" class="practice-session">${head('')}<div class="flash-body flash-finished"><h1 id="practice-question" tabindex="-1">${title}</h1>${body}</div>
      <div class="flash-actions">${actions}</div></div>`,{focus:true,accent:s.accent});
    focusHeading();
  }
  function head(detail,title=courseName()) {
    const done = run ? run.i/run.list.length*100 : 0;
    return `<div class="flash-head"><a class="icon-btn" href="${home()}" aria-label="Stop and go back" title="Stop">${kit.icon('x')}</a>
      <div><strong>${title}</strong>${detail ? `<small>${detail}</small>` : ''}</div><span></span>
      ${run ? `<div class="practice-bar" aria-hidden="true"><i style="width:${done}%"></i></div>` : ''}</div>`;
  }
  function focusHeading() {
    kit.top();
    kit.$('#practice-question')?.focus({preventScroll:true});
  }
  function next() {
    run.i++;
    if (run.i>=run.list.length) {finish();return;}
    showQuestion();
  }
  const stageNames = {full:'Read a full solution, one step at a time',last:'Do the last step yourself',first:'Do everything after step 1 yourself',alone:'Do this one on your own'};
  function showQuestion() {
    view = 'session';
    const item = run.list[run.i], {p} = item, {escape,icon} = kit;
    q = {...item,phase:'ask',shown:item.kind==='last' ? p.steps.length-1 : item.kind==='first' ? 1 : 0};
    const naming = run.mode==='method';
    const place = `${run.i+1} of ${run.list.length}`;
    const title = naming ? 'Which method does this question need?' : 'Question '+(run.i+1);
    const detail = run.mode==='mixed' || run.mode==='review' ? `${place}, about ${timeText(run.list.slice(run.i).map(x=>x.p))} left` : place;
    kit.show(`<div id="practice" class="practice-session">${head(detail,run.method ? escape(run.method) : naming ? names.method : courseName())}
      <div class="flash-body"><h1 id="practice-question" tabindex="-1">${title}</h1>
        ${item.kind ? `<p class="practice-stage">${stageNames[item.kind]}</p>` : ''}
        <div class="practice-meta"><span>${escape(p.source)}</span><span class="calculator">${icon(s.hasCalculatorToggle ? 'calc' : 'file')}${escape(kit.subjects.badgeFor(s,p))}</span><b>[${kit.count(p.marks,'mark')}]</b></div>
        ${kit.prompt({...p,options:[],statementLatex:headings(p.statementLatex)})}
        ${naming && p.options?.length ? `<div class="options practice-plain">${kit.join(p.options,(o,i)=>`<div><b>${escape(optionLabel(o,i))}</b><span>${kit.inline(o.textLatex ?? o)}</span></div>`)}</div>` : ''}
        <div id="practice-choices"></div><div id="practice-feedback" role="status"></div><div id="practice-solution"></div></div>
      <div class="flash-actions"><p id="practice-note" role="status"></p><div id="practice-buttons"></div></div></div>`,{focus:true,accent:s.accent});
    update();
    focusHeading();
  }
  // Economics texts start with a Markdown heading, which kit.prose leaves as it is.
  const headings = value => String(value ?? '').replace(/^#{1,6}\s+(.+)$/gm,'**$1**');
  const optionLabel = (o,i) => o.label || String.fromCharCode(65+i);
  function put(id,html) {
    const el = kit.$('#practice-'+id);
    if (el.innerHTML===html) return;
    el.innerHTML = html;
    kit.renderMath(el);
  }
  const worked = (p,from,to) => kit.join(p.steps.slice(from,to),(st,i)=>
    kit.step({...st,part:p.options?.length || st.title==='Part '+st.part ? '' : st.part},i+from));
  function ending(p) {
    const answer = !p.options?.length && p.finalAnswerLatex;
    return `${answer ? `<div class="final"><strong>Final answer</strong><div class="prose">${kit.prose(answer)}</div></div>` : ''}
      ${p.msNotes ? `<div class="notes"><b>Markscheme notes</b><div class="prose">${kit.prose(p.msNotes)}</div></div>` : ''}`;
  }
  const reveal = p => `<dl class="practice-reveal"><div><dt>Topic</dt><dd>${topicName(p)}</dd></div><div><dt>Method</dt><dd>${kit.math(p.archetype)}</dd></div></dl>`;
  const row = (...buttons) => `<div class="flash-rate">${buttons.join('')}</div>`;
  const primary = (action,label,value='') => kit.button('practice-'+action,label,'','btn primary',value);
  const sureButtons = (off,keys) => row(...[['0','Not sure','btn'],['1','I’m sure','btn primary']].map(([v,label,cls])=>
    `<button type="button" class="${cls}" data-action="practice-sure" data-value="${v}" ${keys ? 'data-key' : ''} ${off ? 'disabled' : ''}>${label}</button>`));
  const nextLabel = () => run.i+1<run.list.length ? 'Next question' : 'Finish';

  function update() {
    if (run.mode==='method') updateNaming();
    else if (q.kind && q.kind!=='alone') updateStage();
    else updateAnswer();
  }
  function dueText({rating,sure,due}) {
    const when = kit.when(due);
    if (rating===1 && sure) return `You were sure about this one, so it is worth a second look. It comes back ${when}.`;
    return rating===3 && !sure ? `You weren’t sure, so it comes back a bit sooner: ${when}.` : `Comes back ${when}.`;
  }
  function updateAnswer() {
    const {p,phase,picked,saved} = q, choice = p.options?.length, done = phase==='done', right = picked===p.correctOption;
    if (choice) put('choices',`<div class="options flash-options">${kit.join(p.options,(o,i)=>{
      const label = optionLabel(o,i), cls = !done ? '' : label===p.correctOption ? 'correct' : label===picked ? 'wrong' : 'other';
      return `<button type="button" ${done ? 'disabled' : 'data-key'} data-action="practice-pick" data-value="${kit.escape(label)}" aria-pressed="${label===picked}" class="${cls}">
        <b>${kit.escape(label)}</b><span>${kit.inline(o.textLatex ?? o)}</span>${cls==='correct' ? kit.icon('done') : cls==='wrong' ? kit.icon('x') : ''}</button>`;
    })}</div>`);
    if (phase==='ask') {
      put('note',choice ? (picked ? 'How sure are you?' : 'Choose an answer, then say how sure you are.') : 'Work it out on paper, then say how sure you are of your answer.');
      put('buttons',sureButtons(choice && !picked,!choice));
      return;
    }
    put('feedback',`<div class="flash-answer">${choice ? `<strong class="${right ? 'right' : 'missed'}">${right ? 'Correct' : 'Not quite'}</strong>
      <p>${right ? '' : `The answer is ${kit.escape(p.correctOption)}. `}${dueText(saved)}</p>` : '<strong>Worked solution</strong><p>Compare each step with what you wrote.</p>'}${reveal(p)}</div>`);
    put('solution',`<div class="worked">${worked(p,0,p.steps.length)}${ending(p)}</div>`);
    put('note',choice ? '' : done ? dueText(saved) : 'How did it go?');
    put('buttons',(choice ? '' : row(...[1,2,3].map(v=>
      `<button type="button" class="btn" data-key data-action="practice-rate" data-value="${v}" aria-pressed="${saved?.rating===v}">${kit.ratingNames[v]}</button>`)))+
      (done ? primary('next',nextLabel()) : ''));
  }
  function updateStage() {
    const {p,kind,phase,shown} = q, n = p.steps.length, done = phase==='done';
    put('solution',shown ? `<h2 class="practice-sub">${kind==='full' || done ? 'Worked solution' : 'The solution so far'}</h2><div class="worked">${worked(p,0,shown)}${done ? ending(p) : ''}</div>` : '');
    const part = p.parts.length>1 && p.steps[n-1].part?.startsWith('(') ? ` It belongs to part ${kit.escape(p.steps[n-1].part)}.` : '';
    put('note',kind==='full' ? (shown ? 'Why does this step work? Say it in your own words.' : 'Read the question. How would you start?') :
      done ? 'Compare it with yours. What did you do differently?' : kind==='last' ? 'Do the last step on paper.'+part : 'Do the rest on paper.');
    put('buttons',done ? primary('next',nextLabel()) : kind==='full' ? primary('step',shown ? `Next step (${shown+1} of ${n})` : `Show step 1 of ${n}`) :
      primary('rest',kind==='last' ? 'Show the last step' : 'Show the rest'));
  }
  function updateNaming() {
    const {p,names:list,picked,phase} = q, done = phase==='done', right = picked===p.archetype;
    put('choices',`<div class="options flash-options" role="group" aria-label="Methods">${kit.join(list,name=>{
      const cls = !done ? '' : name===p.archetype ? 'correct' : name===picked ? 'wrong' : 'other';
      return `<button type="button" ${done ? 'disabled' : 'data-key'} data-action="practice-name" data-value="${kit.escape(name)}" class="${cls}"><span>${kit.math(name)}</span>${cls==='correct' ? kit.icon('done') : cls==='wrong' ? kit.icon('x') : ''}</button>`;
    })}</div>`);
    put('feedback',done ? `<div class="flash-answer"><strong class="${right ? 'right' : 'missed'}">${right ? 'Correct' : 'Not quite'}</strong>
      <p>This is ${kit.math(p.archetype)}, from ${topicName(p)}.</p>${learnLink(p.archetype)}</div>` : '');
    put('buttons',done ? primary('next',nextLabel()) : '');
  }
  const learnLink = name => run.methods.has(name) ? `<a class="practice-learn" href="${kit.escape(link('learn',{method:name}))}">Learn this method</a>` : '';
  // After an answer, keep the keyboard at the question and bring the new part into view.
  function moved(target) {
    kit.$('#practice-question').focus({preventScroll:true});
    requestAnimationFrame(()=>kit.$(target)?.scrollIntoView({block:'start',behavior:matchMedia('(prefers-reduced-motion:reduce)').matches ? 'auto' : 'smooth'}));
  }

  function save(rating) {
    if (q.saved?.rating===rating) return;
    q.saved = kit.record(q.p,{rating,sure:q.sure});
    q.phase = 'done';
    run.answers[run.i] = {p:q.p,...q.saved};
  }
  function action(name,value) {
    if (name==='again') {begin();return;}
    if (!q) return;
    const {p,phase} = q;
    if (name==='next' && phase==='done') {next();return;}
    if (name==='pick' && phase==='ask') {
      q.picked = value;
      // Only the marks on the options change, so formulas stay as they are.
      for (const el of kit.$$('#practice-choices button')) el.setAttribute('aria-pressed',el.dataset.value===value);
      put('note','How sure are you?');
      put('buttons',sureButtons(false));
    } else if (name==='sure' && phase==='ask' && (!p.options?.length || q.picked)) {
      q.sure = value==='1';
      if (p.options?.length) save(q.picked===p.correctOption ? 3 : 1);
      else q.phase = 'mark';
      update();
      moved('#practice-feedback');
    } else if (name==='rate' && ['mark','done'].includes(phase)) {
      save(+value);
      update();
      kit.$('#practice-question').focus({preventScroll:true});
    } else if (name==='step' || name==='rest') {
      if (phase!=='ask') return;
      const from = q.shown;
      q.shown = name==='rest' ? p.steps.length : from+1;
      if (q.shown===p.steps.length) q.phase = 'done';
      update();
      moved(`#practice-solution .step:nth-of-type(${from+1})`);
    } else if (name==='name' && phase==='ask') {
      q.picked = value;
      q.phase = 'done';
      run.answers[run.i] = {p,right:value===p.archetype};
      update();
      moved('#practice-feedback');
    }
  }

  function finish() {
    view = 'end';
    const {mode,answers,method} = run, {escape,count,icon} = kit, naming = mode==='method';
    const good = answers.filter(a=>naming ? a.right : a.rating===3).length;
    const missed = answers.filter(a=>naming ? !a.right : a.rating<3);
    const revisit = [...group(missed,a=>naming ? a.p.archetype : a.p.subtopic).values()].map(list=>list[0].p);
    const title = method ? 'Method finished' : naming ? `You named ${good} of ${answers.length}` : mode==='review' ? 'Review finished' : 'Set finished';
    const more = mode==='review' ? dueList(problems,result).length : 1;
    kit.show(`<div id="practice" class="practice-session">${head('Finished',method ? escape(method) : naming ? names.method : courseName())}
      <div class="flash-body practice-end"><h1 id="practice-question" tabindex="-1">${title}</h1>
      ${method ? '<p>Only the question you did on your own was saved.</p>' : naming ? '' : `<p>You got ${good} of ${answers.length} right.</p>`}
      ${naming ? '' : `<ol class="panel practice-results">${kit.join(answers.filter(Boolean),a=>`<li><span class="practice-dot r${a.rating}">${icon(a.rating===3 ? 'done' : a.rating===2 ? 'flag' : 'x')}</span>
        <span><b>${kit.math(a.p.archetype)}</b><small>${escape(a.p.source)}</small><small>${a.p.options?.length ? (a.rating===3 ? 'Right' : 'Wrong') : kit.ratingNames[a.rating]}${a.sure ? '' : ', not sure'}. Comes back ${kit.when(a.due)}.</small></span></li>`)}</ol>`}
      ${revisit.length ? `<h2 class="practice-sub">${naming ? 'Methods to look at again' : 'Topics to go over again'}</h2><ul class="panel practice-results">${kit.join(revisit,p=>
        `<li><span><b>${naming ? kit.math(p.archetype) : topicName(p)}</b>${naming ? `<small>${topicName(p)}</small>` : run.methods.has(p.archetype) ? `<small>${kit.math(p.archetype)}</small>` : ''}${learnLink(p.archetype)}</span></li>`)}</ul>` : ''}</div>
      <div class="flash-actions">${row(`<a class="btn" href="${home()}">Back</a>`,method ? `<a class="btn primary" href="${escape(link('learn'))}">Another method</a>` :
        more ? primary('again',mode==='review' ? `Review ${Math.min(more,setSize())} more` : 'Another set') : `<a class="btn primary" href="${escape(link('mixed'))}">Mixed practice</a>`)}</div></div>`,{focus:true,accent:s.accent});
    q = null;
    focusHeading();
  }

  const setSize = () => Math.min(20,Math.max(1,Math.floor(+params.get('n')) || prefs.n));
  // Loading the bank again is free, and it clears the last set so that a repeated question counts as a new try.
  async function begin() {
    const still = current, mode = params.get('mode');
    run = q = null;
    view = 'loading';
    kit.show(`<p role="status" class="practice-loading">Loading ${kit.escape(s.shortName)} questions…</p>`,{focus:Boolean(mode),accent:s.accent});
    try {
      const list = await kit.openBank(s.id,level,still);
      if (!still()) return;
      problems = list;
    } catch {
      if (still()) kit.show(`<div class="notice" role="alert">Could not load the questions. Check your connection. ${kit.button('retry','Try again','reset')} <a href="#/practice">All subjects</a></div>`,{accent:s.accent});
      return;
    }
    // Wait briefly for the account, because its results decide which questions come up.
    for (let i=0;i<20 && kit.checkingSession();i++) {
      await new Promise(done=>setTimeout(done,100));
      if (!still()) return;
    }
    if (['mocks','all'].includes(params.get('topics'))) prefs.topics = params.get('topics');
    const all = methods(problems), n = setSize();
    if (mode==='learn') {
      const name = params.get('method');
      if (!all.has(name)) {methodList(name ? 'That method does not have enough worked questions. Choose another one.' : '');return;}
      run = {mode,method:name,list:stages(all.get(name),result)};
    } else if (mode==='method') {
      run = {mode,list:namingSet(pool(),problems)};
      // A short topic list may not have enough questions that hide their method.
      if (run.list.length<4) run.list = namingSet(problems,problems);
    } else if (mode==='review') run = {mode,list:dueList(problems,result).slice(0,n).map(p=>({p}))};
    else if (mode==='mixed') run = {mode,list:mixedSet(n).map(p=>({p}))};
    else {subjectHome();return;}
    document.title = `${names[mode] || run.method} · ${s.shortName} · IBfolio`;
    if (!run.list.length) {
      const later = problems.map(result).filter(r=>r?.due>Date.now()).map(r=>r.due);
      if (mode==='review') message('Nothing to review right now',`<p>${later.length ? `The next question is due ${kit.when(Math.min(...later))}.` : 'Questions you answer will come back here when it is time to try them again.'}</p>`,
        row(`<a class="btn" href="${home()}">Back</a>`,`<a class="btn primary" href="${kit.escape(link('mixed'))}">Mixed practice</a>`));
      else message('No questions here yet','<p>Try all topics or another way to practise.</p>',`<a class="btn primary" href="${home()}">Back</a>`);
      view = 'empty';
      return;
    }
    Object.assign(run,{i:0,answers:[],methods:all});
    showQuestion();
  }

  // Redraw a menu without losing the control the student is on.
  function redraw(draw) {
    const {name,value} = document.activeElement || {};
    draw();
    if (name) kit.$(`#practice input[name="${name}"][value="${value}"]`)?.focus({preventScroll:true});
  }
  return {
    title:'Practice',
    init(k) {kit = k;},
    open([id,l],query,isCurrent) {
      current = isCurrent;
      params = query;
      run = q = null;
      s = kit.subjects.get(id);
      if (!s || !kit.catalog[id]?.pastPaperCount) {
        if (location.hash!=='#/practice') history.replaceState(null,'','#/practice');
        hub();
        return;
      }
      level = ['sl','hl'].includes(l) ? l : kit.levelFor(id);
      const link = home()+(String(query) ? '?'+query : '');
      if (location.hash!==link) history.replaceState(null,'',link);
      begin();
    },
    action,
    change(el) {
      const name = el.dataset.practiceSet;
      if (!name) return;
      if (name.startsWith('level-')) {kit.setLevel(name.slice(6),el.value);redraw(hub);return;}
      if (name==='level') {kit.setLevel(s.id,el.value);location.hash = `#/practice/${s.id}/${el.value}`;return;}
      prefs[name] = name==='n' ? +el.value : el.value;
      redraw(subjectHome);
    },
    input(el) {
      if (!el.matches('[data-practice-search]')) return;
      const words = el.value.toLowerCase().trim().split(/\s+/);
      let n = 0;
      for (const part of kit.$$('.practice-methods')) {
        const rows = [...part.querySelectorAll('a')];
        for (const a of rows) {a.hidden = !words.every(w=>a.dataset.find.includes(w));n += !a.hidden;}
        part.hidden = rows.every(a=>a.hidden);
      }
      kit.$('#practice-none').hidden = n>0;
      kit.$('#practice-found').textContent = kit.count(n,'method')+' found';
    },
    key(e) {
      if (!q || e.metaKey || e.altKey || e.ctrlKey || e.repeat || e.target.closest('input,select,textarea')) return;
      const number = /^[1-4]$/.test(e.key) && kit.$$('#practice [data-key]')[e.key-1];
      // Enter presses a focused button by itself, except on the chosen option, where it moves on.
      const free = !e.target.closest('button,a,summary') || e.target.closest('[data-action=practice-pick][aria-pressed=true]');
      const go = e.key==='Enter' && free && kit.$('#practice-buttons .primary:not(:disabled)');
      if (!number && !go) return;
      e.preventDefault();
      (number || go).click();
      if (number && number.isConnected) number.focus({preventScroll:true});
    },
    // Signing in or another tab can change what is due. Never swap a question or a results page.
    progressChanged() {
      if (view==='hub') redraw(hub);
      else if (view==='home') redraw(subjectHome);
      else if (view==='empty') begin();
    },
    close() {run = q = null;view = '';},
    logic:{usable,teachable,distinct,weakTopics,spaced,pick,dueList,methods,stages,givesAway,nameable,otherNames,namingSet}
  };
})();
