// Gate 2 (real KaTeX 0.16.11) + Gate 3 (Markdown hygiene) + Gate 6 (bundle.js VM load)
const fs = require('fs');
const vm = require('vm');
const katex = require(process.argv[2]);
const bundle = JSON.parse(fs.readFileSync('data/economics/all_problems.json', 'utf8'));

let exprCount = 0;
let katexErrors = 0;
let mdIssues = 0;

function walk(o, id, path) {
  if (typeof o === 'string') {
    const s = o.replace(/\\\$/g, '\u0000');
    const re = /\$\$([\s\S]+?)\$\$|\$([^$\n]+?)\$/g;
    let m;
    while ((m = re.exec(s))) {
      const tex = (m[1] ?? m[2]).replace(/\u0000/g, '\\$');
      exprCount++;
      try {
        katex.renderToString(tex, { throwOnError: true, strict: 'ignore', displayMode: m[1] !== undefined });
      } catch (e) {
        katexErrors++;
        console.log('KATEX ERROR', id, path, e.message.slice(0, 140), '::', tex.slice(0, 100));
      }
    }
    // Check for odd unescaped ** bold markers (excluding math blocks)
    const noMath = s.replace(/\$\$[\s\S]*?\$\$/g, '').replace(/\$[^$\n]+?\$/g, '');
    const bolds = noMath.match(/\*\*/g);
    if (bolds && bolds.length % 2 !== 0) {
      mdIssues++;
      console.log('MD BOLD WARN', id, path, 'odd ** count:', bolds.length);
    }
  } else if (Array.isArray(o)) {
    o.forEach((x, i) => walk(x, id, `${path}[${i}]`));
  } else if (o && typeof o === 'object') {
    for (const k of Object.keys(o)) walk(o[k], id, path ? `${path}.${k}` : k);
  }
}

for (const p of bundle.problems) walk(p, p.id, '');
console.log(`GATE 2 (Real KaTeX ${katex.version}): expressions=${exprCount} | errors=${katexErrors}`);
console.log(`GATE 3 (Markdown bold check): warnings=${mdIssues}`);

// Gate 6: VM-load subjects.js, data/catalog.js, and data/economics/bundle.js
const ctx = { window: {} };
vm.runInNewContext(fs.readFileSync('subjects.js', 'utf8'), ctx);
vm.runInNewContext(fs.readFileSync('data/catalog.js', 'utf8'), ctx);
vm.runInNewContext(fs.readFileSync('data/economics/bundle.js', 'utf8'), ctx);
const b = ctx.window.IBFOLIO_BUNDLES.economics;
const cat = ctx.window.IBFOLIO_CATALOG.subjects.economics;
console.log(`GATE 6 (bundle.js + catalog.js VM load): total=${b.meta.totalProblems} | SL=${b.meta.slCount} | HL-only=${b.meta.hlOnlyCount} | catalogStatus=${cat.status}`);
console.log('  paperCounts =', JSON.stringify(b.meta.paperCounts));
console.log('  topicCounts =', JSON.stringify(b.meta.topicCounts));
console.log('  missingMsCount =', b.meta.missingMsCount, '| archetypes =', b.archetypes.length, '| mockPresets =', b.mockPresets.length);
if (katexErrors > 0 || mdIssues > 0) process.exit(1);
