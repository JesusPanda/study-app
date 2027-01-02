// Flash questions: spaced repetition, compact progress and choosing what comes next.
// No page code here. app.js draws the screens and sync.js moves the progress between devices.
//
// The schedule is FSRS-6 with its published default weights (github.com/open-spaced-repetition).
// S is stability in days, D is difficulty from 1 to 10. Ratings: 1 missed, 2 nearly or guessed, 3 knew it.
window.IBfolioFlash = (() => {
  'use strict';
  // Subjects with a data/flash/<id>.json file. See SCHEMA.md to add one.
  const subjects = ['math-aa','physics','chemistry','economics'];
  const w = [0.212,1.2931,2.3065,8.2956,6.4133,0.8334,3.0194,0.001,1.8722,0.1666,0.796,
    1.4835,0.0614,0.2629,1.6483,0.6014,1.8729,0.5425,0.0912,0.0658,0.1542];
  // Aim to review while there is still a 95% chance of remembering: about 1, 3, 8, then 20 days.
  const retention = 0.95;
  const factor = 0.9**(-1/w[20])-1;
  const minute = 60000, day = 1440*minute, retry = 10*minute;
  // Minutes are counted from here so that saved progress stays short.
  const epoch = Date.UTC(2026,0,1);
  const clamp = (x,low,high) => Math.min(high,Math.max(low,x));

  // A study day starts at 4 in the morning, so a late evening still counts as the same day.
  function dayStart(time) {
    const d = new Date(time-4*60*minute);
    d.setHours(4,0,0,0);
    return d.getTime();
  }
  const daysBetween = (from,to) => Math.round((dayStart(to)-dayStart(from))/day);
  function addDays(time,n) {
    const d = new Date(dayStart(time));
    d.setDate(d.getDate()+n);
    return d.getTime();
  }

  const recallChance = (state,now) => (1+factor*Math.max(0,now-state.last)/day/state.s)**-w[20];
  const firstDifficulty = rating => w[4]-Math.exp(w[5]*(rating-1))+1;
  function memory(state,rating,now) {
    if (!state) return {s:w[rating-1],d:clamp(firstDifficulty(rating),1,10)};
    const {s,d} = state, days = Math.max(0,daysBetween(state.last,now));
    const next = d-w[6]*(rating-3)*(10-d)/9;
    const difficulty = clamp(w[7]*firstDifficulty(4)+(1-w[7])*next,1,10);
    let stability;
    if (!days) {
      const change = Math.exp(w[17]*(rating-3+w[18]))*s**-w[19];
      stability = s*(rating>1 ? Math.max(1,change) : change);
    } else {
      const r = (1+factor*days/s)**-w[20];
      stability = rating>1 ?
        s*(1+Math.exp(w[8])*(11-d)*s**-w[9]*(Math.exp((1-r)*w[10])-1)*(rating===2 ? w[15] : 1)) :
        Math.min(w[11]*d**-w[12]*((s+1)**w[13]-1)*Math.exp((1-r)*w[14]),s/Math.exp(w[17]*w[18]));
    }
    return {s:Math.max(0.01,stability),d:difficulty};
  }
  // A steady spread per question stops everything learned together from coming back on one day.
  const spread = n => (n*0.6180339887)%1;
  function interval(s,n,now,exam,target=retention) {
    let days = clamp(Math.round(s/factor*(target**(-1/w[20])-1)),1,365);
    if (days>2) days = Math.round(days*(0.9+0.2*spread(n)));
    // Bring a question back at least once more before the exam, over the second half of the time left.
    const left = exam ? daysBetween(now,exam)-1 : 0;
    if (left>0 && days>left) days = Math.max(1,Math.round(left*(0.5+0.5*spread(n))));
    return days;
  }
  function review(state,rating,n,now,exam,target) {
    const next = memory(state,rating,now);
    return {...next,last:now,due:rating===1 ? now+retry : addDays(now,interval(next.s,n,now,exam,target))};
  }

  // Saved form: one text per subtopic, "number.stability.difficulty.last.wait" in base 36 joined by ";".
  const base = x => Math.max(0,Math.round(x)).toString(36);
  const packed = /^[1-9a-z][0-9a-z]?(\.[0-9a-z]{1,7}){4}(;[1-9a-z][0-9a-z]?(\.[0-9a-z]{1,7}){4})*$/;
  const isPacked = value => typeof value==='string' && value.length<=16000 && packed.test(value);
  const rows = value => new Map(isPacked(value) ? value.split(';').map(row=>[row.slice(0,row.indexOf('.')),row]) : []);
  const pack = (n,{s,d,last,due}) => {
    const at = Math.max(0,Math.round((last-epoch)/minute));
    return [base(n),base(s*100),base(d*100),base(at),base((due-epoch)/minute-at)].join('.');
  };
  function unpack(value) {
    const out = new Map();
    for (const row of rows(value).values()) {
      const [n,s,d,last,wait] = row.split('.').map(x=>parseInt(x,36));
      out.set(n,{s:Math.max(1,s)/100,d:d/100,last:epoch+last*minute,due:epoch+(last+wait)*minute});
    }
    return out;
  }
  // Two devices can study the same subtopic. Keep the latest answer to each question.
  // server/worker.mjs has the same rule, and tests/flash.cjs compares the two.
  function merge(a,b) {
    const all = rows(a);
    for (const [n,row] of rows(b)) {
      const old = all.get(n);
      const at = x => parseInt(x.split('.')[3],36);
      if (!old || at(row)>at(old) || (at(row)===at(old) && row>old)) all.set(n,row);
    }
    return [...all].sort(([x],[y])=>parseInt(x,36)-parseInt(y,36)).map(([,row])=>row).join(';');
  }
  const key = (subject,code) => subject+'.'+code.replaceAll(' ','_');
  const isKey = value => typeof value==='string' && /^[a-z-]{1,32}\.[A-Za-z0-9._-]{1,32}$/.test(value);

  // Reviews first, with one new question after every three so that new topics keep moving.
  // recent holds the last few cards shown: neither they nor their close relatives come straight back.
  function pick(cards,states,{now,recent=[],sinceNew=0,extra=false}) {
    const state = c => states.get(c.id);
    const apart = list => {
      for (const n of [5,3,1]) {
        const last = recent.slice(-n);
        const ok = list.filter(c=>!last.some(r=>r.id===c.id || (r.code===c.code && r.k===c.k)));
        if (ok.length) return ok;
      }
      return list;
    };
    // A missed question also comes back within a session once a few others have been answered.
    const missed = c => state(c).due-state(c).last<=retry+minute;
    const due = cards.filter(c=>state(c) && (state(c).due<=now || (missed(c) && !recent.slice(-5).some(r=>r.id===c.id))));
    const fresh = cards.filter(c=>!state(c));
    const waiting = cards.filter(c=>state(c) && missed(c) && !due.includes(c));
    if (due.length && !(fresh.length && sinceNew>=3)) return apart(due).sort((a,b)=>state(a).due-state(b).due)[0];
    if (fresh.length) return pickNew(apart(fresh),cards,states,now,recent.at(-1)?.code);
    if (waiting.length) return waiting.sort((a,b)=>state(a).due-state(b).due)[0];
    if (!extra || !cards.length) return null;
    return apart(cards).sort((a,b)=>recallChance(state(a),now)-recallChance(state(b),now))[0];
  }
  // Mix subtopics and move through them evenly, easier questions first.
  function pickNew(fresh,cards,states,now,lastCode) {
    const today = dayStart(now), progress = new Map(), met = new Set();
    for (const c of cards) {
      const p = progress.get(c.code) || {seen:0,all:0};
      p.all++;
      const st = states.get(c.id);
      if (st) p.seen++;
      if (st?.last>=today) met.add(c.code+' '+c.k);
      progress.set(c.code,p);
    }
    // Leave another question on an idea met today for a later day when there is something else.
    const unmet = fresh.filter(c=>!met.has(c.code+' '+c.k));
    let pool = unmet.length ? unmet : fresh;
    const elsewhere = pool.filter(c=>c.code!==lastCode);
    if (elsewhere.length) pool = elsewhere;
    const share = c => progress.get(c.code).seen/progress.get(c.code).all;
    const least = Math.min(...pool.map(share));
    const level = pool.filter(c=>share(c)<=least+0.001);
    const code = level[Math.floor(Math.random()*level.length)].code;
    return level.filter(c=>c.code===code).sort((a,b)=>a.d-b.d || a.n-b.n)[0];
  }
  function counts(cards,states,now) {
    const out = {due:0,fresh:0,seen:0,today:0,next:Infinity};
    const start = dayStart(now);
    for (const c of cards) {
      const st = states.get(c.id);
      if (!st) {out.fresh++;continue;}
      out.seen++;
      if (st.last>=start) out.today++;
      if (st.due<=now) out.due++;
      else out.next = Math.min(out.next,st.due);
    }
    return out;
  }
  return {subjects,review,interval,recallChance,daysBetween,dayStart,addDays,pack,unpack,merge,isPacked,key,isKey,pick,counts};
})();
