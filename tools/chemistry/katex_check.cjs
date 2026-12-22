// Real KaTeX 0.16.11 parse check for one compiled batch or a bundle JSON.
// Usage: node tools/chemistry/katex_check.cjs <katex.min.js> <file.json>
const fs = require('fs');
const katex = require(require('path').resolve(process.argv[2]));
const data = JSON.parse(fs.readFileSync(process.argv[3], 'utf8'));
const problems = Array.isArray(data) ? data : data.problems;
let n = 0, bad = 0, md = 0, warns = 0;
const origWarn = console.warn; console.warn = () => { warns++; };
function walk(o, id, path) {
  if (typeof o === 'string') {
    const s = o.replace(/\\\$/g, '\u0000');
    const re = /\$\$([\s\S]+?)\$\$|\$([^$\n]+?)\$/g;
    let m;
    while ((m = re.exec(s))) {
      const tex = (m[1] ?? m[2]).replace(/\u0000/g, '\\$');
      n++;
      try { katex.renderToString(tex, { throwOnError: true, strict: 'ignore', displayMode: m[1] !== undefined }); }
      catch (e) { bad++; console.log('KATEX ERROR', id, path, e.message.slice(0, 140), '::', tex.slice(0, 120)); }
    }
    const noMath = s.replace(/\$\$[\s\S]*?\$\$/g, '').replace(/\$[^$\n]+?\$/g, '');
    const b = noMath.match(/\*\*/g);
    if (b && b.length % 2) { md++; console.log('MD BOLD WARN', id, path, 'odd ** count'); }
  } else if (Array.isArray(o)) o.forEach((x, i) => walk(x, id, `${path}[${i}]`));
  else if (o && typeof o === 'object') for (const k of Object.keys(o)) walk(o[k], id, path ? `${path}.${k}` : k);
}
for (const p of problems) walk(p, p.id, '');
console.warn = origWarn;
console.log(`KATEX expressions=${n} errors=${bad} mdWarnings=${md} unicodeMetricWarnings=${warns}`);
process.exit(bad || md ? 1 : 0);
