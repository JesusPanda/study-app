// Checks drill files. Use:  node tools/check_drills.cjs data/drills/physics.json [...]   No names checks them all.
// The format is described in SCHEMA.md. This checks the form of each drill, not whether its answer is right.
const fs = require('node:fs'), path = require('node:path'), vm = require('node:vm');
const root = path.resolve(__dirname,'..'), folder = path.join(root,'data/drills');
const groups = ['method','mistake','equation','predict','facts','order','label','answer','diagram','chain','essay','numbers'];
const fields = {pick:['o'],mistake:['lines','bad','fix'],order:['steps'],label:['fig','labels','x'],check:['points','fig','minutes','marks'],number:['gen']};
const load = (w,name) => vm.runInContext(fs.readFileSync(path.join(root,name),'utf8'),w);
const w = {TextEncoder,TextDecoder,btoa,atob};
w.window = w;
vm.createContext(w);
for (const name of ['subjects.js','study/numbers.js']) load(w,name);
const makeRand = random => Object.assign((min,max,step=1)=>+(min+step*Math.floor(random()*(Math.round((max-min)/step)+1))).toFixed(10),
  {pick:list=>list[Math.floor(random()*list.length)]});

function checkText(text,limit) {
  if (typeof text!=='string' || !text.trim()) return 'has an empty text';
  if (text.length>limit) return `has a text longer than ${limit} characters`;
  // A single backslash in JSON turns \frac into a form feed and \times into a tab.
  if (/[\u0000-\u001f]/.test(text)) return 'has a control character. Write LaTeX backslashes twice in JSON';
  if ((text.replace(/\\\$/g,'').match(/\$/g)||[]).length%2) return 'has an unclosed $';
  if (/\\(frac|times|text|sqrt|Delta|theta|rightarrow|to|cdot)\b/.test(text.replace(/\$[^$]*\$/g,''))) return 'has LaTeX outside $...$';
  if (/\bTODO\b|\blorem\b/i.test(text)) return 'looks unfinished';
}
function checkFile(name) {
  const problems = [], {subject,topics} = JSON.parse(fs.readFileSync(name,'utf8'));
  const s = w.IBfolioSubjects.get(subject);
  if (!s || path.basename(name)!==subject+'.json') return {problems:['The subject must match the file name'],items:[]};
  const codes = l => new Set(w.IBfolioSubjects.topicsFor(s,l).flatMap(t=>t.subtopics.map(x=>x.code)));
  const sl = codes('sl'), hl = codes('hl'), all = [];
  for (const [code,items] of Object.entries(topics)) {
    if (!hl.has(code)) problems.push(code+' is not a current subtopic');
    const numbers = new Set(), questions = new Set();
    for (const c of items) {
      const bad = text => problems.push(`${code} #${c.n}: ${text}`);
      all.push(c);
      if (!Number.isInteger(c.n) || c.n<1 || c.n>1295 || numbers.has(c.n)) bad('n must be a unique whole number from 1 to 1295');
      numbers.add(c.n);
      if (!fields[c.t]) {bad('unknown type '+c.t);continue;}
      if (!groups.includes(c.g)) bad('g must be one of '+groups.join(', '));
      if (!['SL','HL'].includes(c.l)) bad('l must be SL or HL');
      if (c.l==='SL' && !sl.has(code)) bad('this subtopic is HL only');
      if (![1,2,3].includes(c.d)) bad('d must be 1, 2 or 3');
      if (!/^[a-z0-9]+(-[a-z0-9]+)*$/.test(c.k||'')) bad('k must be a short-idea-name');
      const extra = Object.keys(c).filter(k=>!['n','l','d','t','g','k','q','e',...fields[c.t]].includes(k));
      if (extra.length) bad('unknown field '+extra.join(', '));
      const say = (text,limit) => {const wrong = checkText(text,limit);if (wrong) bad(wrong);};
      const list = (key,min,max,limit) => {
        if (!Array.isArray(c[key]) || c[key].length<min || c[key].length>max) {bad(`${key} needs ${min} to ${max} entries`);return;}
        c[key].forEach(x=>say(x,limit));
        if (new Set(c[key]).size!==c[key].length) bad(key+' repeats an entry');
      };
      if (c.t!=='number') {
        say(c.q,400);say(c.e,600);
        if (questions.has(c.q)) bad('repeats a question');
        questions.add(c.q);
      }
      if (c.t==='pick') list('o',3,4,160);
      if (c.t==='mistake') {
        list('lines',3,8,220);say(c.fix,300);
        if (!Number.isInteger(c.bad) || !c.lines?.[c.bad]) bad('bad must be the position of the wrong line, counted from 0');
      }
      if (c.t==='order') list('steps',3,7,180);
      if (c.t==='label') {
        list('labels',3,9,60);
        if (c.x) list('x',1,4,60);
        if (c.x?.some(x=>c.labels.includes(x))) bad('x repeats a right label');
      }
      if (c.t==='check') {
        list('points',2,10,320);
        if (c.minutes!==undefined && !(c.minutes>=1 && c.minutes<=15)) bad('minutes must be from 1 to 15');
      }
      if (c.fig || c.t==='label') {
        const fig = path.join(folder,'fig',(c.fig||'')+'.svg');
        if (!/^[a-z0-9-]+$/.test(c.fig||'') || !fs.existsSync(fig)) bad('missing figure '+c.fig);
        else {
          const svg = fs.readFileSync(fig,'utf8');
          if (!/<svg[^>]*viewBox=/.test(svg) || /<script|<foreignObject|href=|\son\w+=/i.test(svg)) bad('the figure needs a viewBox and no scripts or links');
          if (c.t==='label') c.labels.forEach((_,i)=>{if (!new RegExp(`data-mark="${i+1}"`).test(svg)) bad(`the figure has no data-mark="${i+1}"`);});
        }
      }
      if (c.t==='number') {
        const make = w.IBfolioNumbers[c.gen];
        if (!make) {bad('missing generator '+c.gen);continue;}
        for (let i=0;i<200;i++) {
          const out = make(makeRand(Math.random));
          const wrong = checkText(out.q,400) || checkText(out.e,600) || (!Number.isFinite(out.answer) && 'has no number as its answer') ||
            (typeof out.unit!=='string' && 'needs a unit, which may be empty') || (/NaN|undefined|Infinity/.test(out.q+out.e) && 'shows a broken number');
          if (wrong) {bad(`generator ${c.gen} ${wrong}`);break;}
        }
      }
    }
  }
  return {problems,items:all,subject,topics};
}
const files = () => fs.readdirSync(folder).filter(x=>x.endsWith('.json')).map(x=>path.join(folder,x));
module.exports = {checkFile,files,groups,makeRand};
if (require.main===module) {
  let failed = 0;
  for (const name of process.argv.length>2 ? process.argv.slice(2) : files()) {
    const {problems,items} = checkFile(name), kinds = {};
    items.forEach(c=>{kinds[c.g+'/'+c.t]=(kinds[c.g+'/'+c.t]||0)+1;});
    problems.forEach(x=>console.log(x));
    failed += problems.length;
    console.log(path.basename(name)+': '+items.length+' drills',kinds);
  }
  console.log(failed ? failed+' problems' : 'OK');
  process.exitCode = failed ? 1 : 0;
}
