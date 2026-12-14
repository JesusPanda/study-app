// Gate 2: parse every $...$ / $$...$$ in a bundle with real KaTeX (throwOnError, strict ignore).
// usage: NODE_PATH=<dir with katex> node katex_gate.cjs data/math-aa/all_problems.json [idPrefix]
const katex = require('katex'); const fs = require('fs');
const f = process.argv[2], prefix = process.argv[3] || '';
const d = JSON.parse(fs.readFileSync(f, 'utf8')); const list = Array.isArray(d) ? d : d.problems;
let n = 0, bad = 0;
function walk(o, id, path) {
  if (typeof o === 'string') {
    const s = o.replace(/\\\$/g, '\u0000');
    const re = /\$\$([\s\S]+?)\$\$|\$([^$]+?)\$/g; let m;
    while ((m = re.exec(s))) {
      const tex = (m[1] ?? m[2]).replace(/\u0000/g, '\\$'); n++;
      try { katex.renderToString(tex, { throwOnError: true, strict: 'ignore', displayMode: m[1] !== undefined }); }
      catch (e) { bad++; console.log('KATEX ERROR', id, path, e.message.slice(0, 120), '::', tex.slice(0, 80)); }
    }
  } else if (Array.isArray(o)) o.forEach((x, i) => walk(x, id, path + '[' + i + ']'));
  else if (o && typeof o === 'object') for (const k of Object.keys(o)) walk(o[k], id, path + '.' + k);
}
for (const p of list) if (p.id.startsWith(prefix)) walk(p, p.id, '');
console.log('expressions checked:', n, 'errors:', bad); process.exit(bad ? 1 : 0);
