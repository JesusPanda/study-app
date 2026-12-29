// Checks flash question files. Use:  node tools/check_flash.cjs data/flash/physics.json [...]
// The format is described in SCHEMA.md. tests/flash.cjs runs these same checks on every published file.
const fs = require('node:fs');
const strings = card => [card.q,card.e,...(card.o||[]),...(card.a===undefined ? [] : [card.a])];
const isTrueFalse = card => card.t==='choice' && card.o?.length===2 && [...card.o].sort().join()==='False,True';

function checkCards(code,cards) {
  const problems = [], seen = new Map(), numbers = new Set();
  const bad = (card,text) => problems.push(`${code} #${card?.n}: ${text}`);
  if (!Array.isArray(cards) || !cards.length) return [`${code}: no questions`];
  for (const card of cards) {
    if (!Number.isInteger(card.n) || card.n<1 || card.n>1295) bad(card,'n must be a whole number from 1 to 1295');
    if (numbers.has(card.n)) bad(card,'number is used twice');
    numbers.add(card.n);
    const extra = Object.keys(card).filter(k=>!['n','l','d','t','k','q','o','a','e'].includes(k));
    if (extra.length) bad(card,'unknown field '+extra.join(', '));
    if (!['SL','HL'].includes(card.l)) bad(card,'l must be SL or HL');
    if (![1,2,3].includes(card.d)) bad(card,'d must be 1, 2 or 3');
    if (!/^[a-z0-9]+(-[a-z0-9]+)*$/.test(card.k||'')) bad(card,'k must be a short-idea-name');
    if (card.t==='choice') {
      if (!Array.isArray(card.o) || card.o.length<2 || card.o.length>4) bad(card,'o needs 2 to 4 options');
      else {
        if (card.o.length===2 && !isTrueFalse(card)) bad(card,'two options are only for True and False');
        if (new Set(card.o.map(x=>String(x).trim().toLowerCase())).size!==card.o.length) bad(card,'repeats an option');
        if (card.o.some(x=>/\b(all|none|both|neither) of (the )?(above|these|them)\b|\b(option|answer)s? [A-D]\b/i.test(x))) bad(card,'options are shuffled, so they cannot refer to each other');
        if (card.o.some(x=>String(x).length>150)) bad(card,'an option is longer than 150 characters');
      }
      if (card.a!==undefined) bad(card,'choice questions put the right answer first in o and have no a');
    } else if (card.t==='recall') {
      if (!card.a) bad(card,'recall questions need an answer in a');
      if (String(card.a).length>320) bad(card,'answer is longer than 320 characters');
      if (card.o) bad(card,'recall questions have no options');
    } else bad(card,'t must be choice or recall');
    if (!card.e) bad(card,'explanation e is missing');
    if (String(card.q).length>300) bad(card,'question is longer than 300 characters');
    if (String(card.e).length>420) bad(card,'explanation is longer than 420 characters');
    for (const text of strings(card)) {
      if (typeof text!=='string' || !text.trim()) {bad(card,'has an empty text');continue;}
      // A single backslash in JSON turns \frac into a form feed and \times into a tab.
      if (/[\u0000-\u001f]/.test(text)) bad(card,'has a control character. Write LaTeX backslashes twice in JSON');
      if ((text.replace(/\\\$/g,'').match(/\$/g)||[]).length%2) bad(card,'has an unclosed $');
      if (/\\(frac|times|text|sqrt|Delta|theta|rightarrow|to|cdot)\b/.test(text.replace(/\$[^$]*\$/g,''))) bad(card,'has LaTeX outside $...$');
      if (/\\[,;: ]\^/.test(text)) bad(card,'has a superscript right after a space. Write \\,{}^\\circ');
      if (/[—–]\s*$|\bTODO\b|\blorem\b/i.test(text)) bad(card,'looks unfinished');
    }
    const key = String(card.q).toLowerCase().replace(/\W+/g,' ').trim();
    if (seen.has(key)) bad(card,'same question as #'+seen.get(key));
    seen.set(key,card.n);
  }
  return problems;
}
module.exports = {checkCards,isTrueFalse};

if (require.main===module) {
  let failed = 0;
  for (const name of process.argv.slice(2)) {
    let file;
    try { file = JSON.parse(fs.readFileSync(name,'utf8')); }
    catch (error) {console.log(name+': '+error.message);failed++;continue;}
    const topics = file.topics || {[file.code]:file.cards};
    for (const [code,cards] of Object.entries(topics)) {
      const problems = checkCards(code,cards);
      failed += problems.length;
      problems.forEach(x=>console.log(x));
      if (!Array.isArray(cards)) continue;
      const share = test => Math.round(100*cards.filter(test).length/cards.length)+'%';
      const options = cards.filter(c=>c.t==='choice' && c.o?.length>2);
      const longest = options.filter(c=>c.o.slice(1).every(x=>x.length<c.o[0].length)).length;
      console.log(`${code}: ${cards.length} questions, easy ${share(c=>c.d===1)} medium ${share(c=>c.d===2)} hard ${share(c=>c.d===3)}, `+
        `recall ${share(c=>c.t==='recall')}, HL ${share(c=>c.l==='HL')}, right answer is longest in ${longest} of ${options.length}`);
    }
  }
  console.log(failed ? failed+' problems' : 'OK');
  process.exitCode = failed ? 1 : 0;
}
