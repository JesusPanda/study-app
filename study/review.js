// Results for real exam questions: how it went, how sure the student was and when to see it again.
// No page code here. app.js and study/practice.js draw the screens and sync.js moves results between devices.
//
// Each question is saved on its own as one flash.js row, "result.stability.difficulty.last.wait" in base 36.
// result is rating*2, plus 1 when the student was sure. Ratings: 1 no idea, 2 lost marks, 3 got it.
window.IBfolioReview = (() => {
  'use strict';
  const flash = window.IBfolioFlash;
  // Exam questions take minutes, not seconds, so wait longer than flash questions do:
  // a right answer comes back after about 4 days, then a few weeks.
  const target = 0.85;
  const isPacked = value => typeof value==='string' && /^[2-7](\.[0-9a-z]{1,7}){4}$/.test(value);
  const prefixes = {phys:'physics',chem:'chemistry',bio:'biology',econ:'economics',bm:'business-management',ess:'ess'};
  // The oldest Math AA questions have no prefix.
  const subjectOf = id => id.startsWith('math-ai-') ? 'math-ai' : prefixes[id.split('-')[0]] || 'math-aa';
  // The official key of these contradicts the worked solution, so a right answer would count as wrong.
  // Practice leaves them out, and the question bank shows them without saving a result by itself.
  const disputed = new Set(['phys-sl-2022-May-P1-TZ1-Q6','phys-sl-2022-November-P1-TZ0-Q28',
    'phys-sl-2023-May-P1-TZ2-Q7','phys-sl-2024-May-P1-TZ1-Q29']);
  // A steady number per question, used only to spread due dates.
  const seed = id => [...id].reduce((n,c)=>(n*31+c.charCodeAt(0))%997,7);

  // sure is true, false, or null when the student was not asked.
  function rate(before,{rating,sure=null},id,now,exam=0) {
    // A right answer the student was unsure of counts for less.
    const graded = rating===3 && sure===false ? 2 : rating;
    const next = flash.review(before,graded,seed(id),now,exam,target);
    if (rating===1) {
      // A confident mistake returns first, because it is the one most likely to be repeated.
      const left = exam ? flash.daysBetween(now,exam)-1 : 0;
      const days = sure===true ? 1 : 2;
      next.due = flash.addDays(now,left>0 ? Math.min(days,left) : days);
    }
    return {...next,rating,sure:sure!==false};
  }
  const pack = state => flash.pack(state.rating*2+(state.sure ? 1 : 0),state);
  function unpack(value) {
    if (!isPacked(value)) return undefined;
    const [[code,state]] = flash.unpack(value);
    return {...state,rating:code>>1,sure:Boolean(code&1)};
  }
  return {rate,pack,unpack,isPacked,subjectOf,isDisputed:id=>disputed.has(id)};
})();
