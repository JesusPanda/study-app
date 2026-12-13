(() => {
  'use strict';
  const $ = selector => document.querySelector(selector);
  const $$ = selector => [...document.querySelectorAll(selector)];
  const escape = value => String(value ?? '').replace(/[&<>"']/g, c =>
    ({'&':'&amp;', '<':'&lt;', '>':'&gt;', '"':'&quot;', "'":'&#39;'})[c]);
  const math = value => escape(value).replaceAll('&amp;nbsp;', '\u00a0');
  const protectMath = value => {
    const tokens = [];
    const safe = String(value ?? '').replace(
      /\$\$[\s\S]*?\$\$|\\\[[\s\S]*?\\\]|\\\([\s\S]*?\\\)|\$(?:\\.|[^$\\])+\$/g,
      m => `\uE000${tokens.push(math(m)) - 1}\uE001`
    );
    return {safe, tokens};
  };
  const restoreTokens = (html, tokens) =>
    html.replace(/\uE000(\d+)\uE001/g, (_, i) => tokens[+i]);
  const formatInline = (safe, tokens) => {
    const code = [];
    let html = escape(safe).replaceAll('&amp;nbsp;', '\u00a0');
    html = html.replace(/``([^`\n]+?)&#39;&#39;/g, '“$1”');
    html = html.replace(/(?<!`)`(?!`)([^`\n]+?)(?<!`)`(?!`)/g, (_, s) => `\uE002${code.push(`<code>${s}</code>`) - 1}\uE003`);
    html = html.replace(/\*\*([^*\n]+?)\*\*/g, '<strong>$1</strong>');
    html = html.replace(/(^|[^\w*])\*([^\s*](?:[^*\n]*?[^\s*])?)\*(?!\w)/g, '$1<em>$2</em>');
    html = html.replace(/\uE002(\d+)\uE003/g, (_, i) => code[+i]);
    return restoreTokens(html, tokens);
  };
  const inline = value => {
    const {safe, tokens} = protectMath(value);
    return formatInline(safe, tokens);
  };
  const isTableSep = line => /^\|?(?:\s*:?-{2,}:?\s*\|)+\s*:?-{2,}:?\s*\|?$/.test(line.trim()) && line.includes('|');
  const splitRow = line => line.trim().replace(/^\|/, '').replace(/\|$/, '').split('|').map(c => c.trim());
  const prose = value => {
    const {safe, tokens} = protectMath(value);
    const lines = safe.replace(/\r\n?/g, '\n').split('\n');
    const blocks = [];
    let i = 0;
    while (i < lines.length) {
      if (!lines[i].trim()) { i++; continue; }
      if (i + 1 < lines.length && lines[i].includes('|') && isTableSep(lines[i + 1])) {
        const headers = splitRow(lines[i]);
        const aligns = splitRow(lines[i + 1]).map(c =>
          c.startsWith(':') && c.endsWith(':') ? 'center' : c.endsWith(':') ? 'right' : 'left'
        );
        i += 2;
        const rows = [];
        while (i < lines.length && lines[i].trim() && lines[i].includes('|')) {
          rows.push(splitRow(lines[i++]));
        }
        const cols = Math.max(headers.length, ...rows.map(r => r.length));
        const cell = (tag, text, idx) =>
          `<${tag}${aligns[idx] ? ` style="text-align:${aligns[idx]}"` : ''}>${formatInline(text ?? '', tokens)}</${tag}>`;
        const headHtml = Array.from({length: cols}, (_, idx) => cell('th', headers[idx], idx)).join('');
        const bodyHtml = rows.map(r => `<tr>${Array.from({length: cols}, (_, idx) => cell('td', r[idx], idx)).join('')}</tr>`).join('');
        blocks.push(`<div class="table-wrap"><table class="md-table"><thead><tr>${headHtml}</tr></thead><tbody>${bodyHtml}</tbody></table></div>`);
        continue;
      }
      if (/^\s*[-•*]\s+/.test(lines[i])) {
        const items = [];
        while (i < lines.length && /^\s*[-•*]\s+/.test(lines[i])) {
          items.push(`<li>${formatInline(lines[i++].replace(/^\s*[-•*]\s+/, ''), tokens)}</li>`);
        }
        blocks.push(`<ul class="md-list">${items.join('')}</ul>`);
        continue;
      }
      const para = [];
      while (
        i < lines.length &&
        lines[i].trim() &&
        !/^\s*[-•*]\s+/.test(lines[i]) &&
        !(i + 1 < lines.length && lines[i].includes('|') && isTableSep(lines[i + 1]))
      ) {
        para.push(formatInline(lines[i++], tokens));
      }
      blocks.push(`<p>${para.join('<br>')}</p>`);
    }
    return blocks.join('');
  };
  const join = (list, fn) => list.map(fn).join('');
  const sum = list => list.reduce((s,p) => s + p.marks, 0);
  const count = (n, noun = 'question') => `${n} ${noun}${n === 1 ? '' : 's'}`;
  const paths = {
    focus:'M3 9V4h5m8 0h5v5M3 15v5h5m8 0h5v-5M15 12a3 3 0 1 1-6 0 3 3 0 1 1 6 0',
    moon:'M21 13A9 9 0 0 1 11 3a9 9 0 1 0 10 10z',
    sun:'M17 12a5 5 0 1 1-10 0 5 5 0 1 1 10 0M12 2v2m0 16v2M2 12h2m16 0h2M5 5l1 1m12 12 1 1M5 19l1-1M18 6l1-1',
    library:'M4 4v16M8 4v16M12 5v15M16 4l4 15',
    grid:'M3 3h7v7H3zM14 3h7v7h-7zM3 14h7v7H3zM14 14h7v7h-7z',
    file:'M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8zM14 2v6h6M8 12h8M8 16h6',
    cap:'M2 9l10-5 10 5-10 5zM6 11v6q6 4 12 0v-6M22 9v7',
    panel:'M4 4h16q1 0 1 1v14q0 1-1 1H4q-1 0-1-1V5q0-1 1-1zM9 4v16',
    target:'M21 12a9 9 0 1 1-9-9M17 12a5 5 0 1 1-5-5M12 12l9-9m-4 0v4h4',
    layers:'M2 7l10-5 10 5-10 5zM2 12l10 5 10-5M2 17l10 5 10-5',
    save:'M6 3h12q1 0 1 1v17l-7-5-7 5V4q0-1 1-1z',
    done:'M22 12a10 10 0 1 1-20 0 10 10 0 1 1 20 0M8 12l3 3 5-6',
    down:'M6 9l6 6 6-6', right:'M9 6l6 6-6 6', back:'M19 12H5m7-7-7 7 7 7',
    search:'M18 10.5a7.5 7.5 0 1 1-15 0 7.5 7.5 0 1 1 15 0M16 16l5 5',
    sort:'M8 20V4m-4 4 4-4 4 4M16 4v16m-4-4 4 4 4-4',
    reset:'M3 11a9 9 0 1 1 2 7M3 5v6h6',
    print:'M6 8V3h12v5M6 17H3V8h18v9h-3M6 14h12v7H6zM17 11h1',
    calc:'M6 2h12q2 0 2 2v16q0 2-2 2H6q-2 0-2-2V4q0-2 2-2zM8 6h8v3H8zM8 13h.2M12 13h.2M16 13h.2M8 17h.2M12 17h.2M16 17h.2',
    book:'M12 6Q8 3 2 5v14q5-2 10 1 5-3 10-1V5q-6-2-10 1v14',
    eye:'M2 12Q12-4 22 12 12 28 2 12M15 12a3 3 0 1 1-6 0 3 3 0 1 1 6 0',
    zoom:'M18 10.5a7.5 7.5 0 1 1-15 0 7.5 7.5 0 1 1 15 0M16 16l5 5M7 10.5h7M10.5 7v7',
    x:'M6 6l12 12M6 18 18 6', play:'M6 4l14 8-14 8z', pause:'M8 5v14m8-14v14',
    clock:'M22 12a10 10 0 1 1-20 0 10 10 0 1 1 20 0M12 6v6l4 2',
    shuffle:'M3 6h3c6 0 6 12 12 12h3m-3-3 3 3-3 3M3 18h3q2 0 4-3m4-6q2-3 4-3h3m-3-3 3 3-3 3',
    diagram:'M3 4h18v16H3zM3 17l6-6 4 4 3-3 5 5M16 8h.1',
    flag:'M5 22V4q4-3 7 0t8 0v10q-4 3-8 0t-7 0',
    bars:'M5 20v-5m7 5V9m7 11V4'
  };
  const icon = key => `<svg class="icon" aria-hidden="true" viewBox="0 0 24 24"><path d="${paths[key]}"/></svg>`;
  const button = (action, label, symbol, cls = 'btn', value = '') =>
    `<button type="button" class="${cls}" data-action="${action}" data-value="${escape(value)}">${symbol ? icon(symbol) : ''}${label}</button>`;
  const select = (name, label, options, value, symbol = '') =>
    `<label class="select ${name}">${symbol ? icon(symbol) : ''}<select aria-label="${label}" data-filter="${name}">${join(options, ([v, text]) =>
      `<option value="${escape(v)}" ${String(value) === String(v) ? 'selected' : ''}>${escape(text)}</option>`)}</select>${icon('down')}</label>`;
  const mathQueue = new Set();
  let mathFrame;
  function typeset(node) {
    if (!window.renderMathInElement) return;
    window.renderMathInElement(node, {
      delimiters: [
        {left:'$$', right:'$$', display:true}, {left:'$', right:'$', display:false},
        {left:'\\(', right:'\\)', display:false}, {left:'\\[', right:'\\]', display:true}
      ],
      throwOnError:false, strict:'ignore', trust:false, ignoredClasses:['katex']
    });
  }
  function renderMath(node) {
    mathQueue.add(node);
    cancelAnimationFrame(mathFrame);
    mathFrame = requestAnimationFrame(() => {
      for (const el of mathQueue) if (el.isConnected) typeset(el);
      mathQueue.clear();
    });
  }

  const topics = ['Number & Algebra','Functions','Geometry & Trigonometry','Statistics & Probability','Calculus'];
  const sizes = [9,11,8,13,11];
  const scopes = [
    ['monday','target','Monday P2 Test','SL 1.1–1.9 & 2.1–2.7b'],
    ['full','layers','Full AA SL','Topics 1–5'],
    ['saved','save','Bookmarked / Review'], ['done','done','Completed']
  ];
  const mondaySubtopics = new Set([
    'SL 1.1','SL 1.2','SL 1.3','SL 1.4','SL 1.5','SL 1.6','SL 1.7','SL 1.8','SL 1.9',
    'SL 2.1','SL 2.2','SL 2.3','SL 2.4','SL 2.5','SL 2.6','SL 2.7'
  ]);
  const isMonday = p => p.mondayScope !== undefined ? Boolean(p.mondayScope) : mondaySubtopics.has(p.subtopic);
  const filterOptions = {
    paper:[['','All papers'],['P2','Paper 2 (GDC)'],['P1','Paper 1 (No GDC)']],
    section:[['','All sections'],['A','Section A'],['B','Section B']],
    year:[['','All years'], ...[2026,2025,2024,2023,2022,2021,'QB'].map(y=>[y,y])],
    difficulty:[['','All difficulties'], ...['Easy','Medium','Hard'].map(x=>[x,x])],
    sourceType:[['','All sources'],['past-paper','Past Papers'],['questionbank','Questionbank']],
    sort:[['new','Newest first'],['topic','Topic order'],['asc','Marks ↑'],['desc','Marks ↓']]
  };
  const defaults = scope => ({paper:scope === 'monday' ? 'P2' : '', section:'', year:'', difficulty:'',
    sourceType:'', sort:'new', query:'', topic:0, sub:'', archetype:''});
  // Progress belongs to the browser profile and stays independent of the current bank.
  const guestProgress = (() => {
    const prefix = 'mathfolio.progress.v1.';
    const kinds = ['saved','done'];
    const validId = id => typeof id === 'string' && /^[A-Za-z0-9._-]{1,128}$/.test(id);
    const pending = new Map();
    let marks = {saved:new Set(), done:new Set()};
    let warning = '';

    function apply(target, key, value) {
      const match = /^(saved|done)\.(.+)$/.exec(key.slice(prefix.length));
      if (!match || !validId(match[2])) return;
      const [,kind,id] = match;
      if (value === '1') target[kind].add(id);
      else if (value === '0') target[kind].delete(id);
      else warning = 'Some saved progress could not be read.';
    }

    function read() {
      const next = {saved:new Set(), done:new Set()};
      warning = '';
      try {
        const store = window.localStorage;
        for (const kind of kinds) {
          // Protect the original lists from old tabs still writing whole arrays.
          const original = prefix + 'original.' + kind;
          const snapshot = store.getItem(original);
          const legacy = store.getItem('mathfolio.' + kind);
          for (const raw of new Set([snapshot,legacy])) {
            if (raw === null) continue;
            try {
              const ids = JSON.parse(raw);
              if (!Array.isArray(ids)) throw Error();
              for (const id of ids) {
                if (validId(id)) next[kind].add(id);
                else warning = 'Some older progress could not be read.';
              }
            } catch { warning = 'Some older progress could not be read.'; }
          }
          const combined = JSON.stringify([...next[kind]]);
          if (next[kind].size && !warning && snapshot !== combined) {
            try { store.setItem(original,combined); }
            catch { warning = 'This browser could not back up older progress.'; }
          }
        }
        // Each override affects just one flag on one question. Zero is an explicit removal.
        for (let i=0; i<store.length; i++) {
          const key = store.key(i);
          if (key?.startsWith(prefix)) apply(next,key,store.getItem(key));
        }
        for (const [key,value] of pending) apply(next,key,value);
        marks = next;
      } catch { warning = 'Browser storage is unavailable.'; }
    }

    function set(kind,id,active) {
      const key = prefix + kind + '.' + id;
      const value = active ? '1' : '0';
      apply(marks,key,value);
      try {
        localStorage.setItem(key,value);
        pending.delete(key);
      } catch { pending.set(key,value); }
    }

    function backup() {
      read();
      return {format:'mathfolio-progress',version:1,saved:[...marks.saved],done:[...marks.done]};
    }

    function restore(file) {
      if (file?.format !== 'mathfolio-progress' || file.version !== 1 ||
          !kinds.every(k => Array.isArray(file[k]) && file[k].every(validId))) throw Error();
      read();
      let added = 0;
      for (const kind of kinds) for (const id of file[kind]) {
        if (marks[kind].has(id)) continue;
        set(kind,id,true);
        added++;
      }
      return added;
    }

    return {
      read, set, backup, restore,
      has: (kind,id) => marks[kind].has(id),
      size: kind => marks[kind].size,
      relevant: key => key === null || key.startsWith(prefix) || kinds.some(k => key === 'mathfolio.' + k),
      notice: () => pending.size ? 'Some changes are only in this tab. Download a backup before closing it.' : warning,
      unavailable: () => pending.size > 0
    };
  })();
  let progress = guestProgress;
  const flags = {saved:new Set(), done:new Set()};
  const progressId = p => p.progressId || p.id;
  let data, problems, byId, syllabus, mode = 'bank', scope = 'monday', filters = defaults(scope);
  let page = 1, expanded = 0, practice = null, mock = null, building = true;
  const pageSize = 12;
  const drawers = new Map();
  const isMobile = () => matchMedia('(max-width: 930px)').matches;
  const top = () => window.scrollTo(0,0);
  const topicOrder = (a,b) => a.subtopic.localeCompare(b.subtopic, 'en', {numeric:true});
  const newest = (a,b) => (Number(b.year)||0) - (Number(a.year)||0) ||
    Number(/^nov/i.test(b.session)) - Number(/^nov/i.test(a.session)) || a.qnum - b.qnum;
  function matches(p) {
    const f = filters;
    if (flags[scope] && !flags[scope].has(p.id)) return false;
    if (f.year && f.year !== (p.sourceType === 'questionbank' ? 'QB' : String(p.year))) return false;
    if (['paper','section','difficulty','sourceType'].some(k => f[k] && f[k] !== p[k])) return false;
    return !f.query.trim() || p.search.includes(f.query.toLowerCase().trim());
  }
  function inScope(p) {
    return (scope !== 'monday' || isMonday(p)) && (!filters.topic || p.topic === filters.topic)
      && (!filters.sub || p.subtopic === filters.sub);
  }
  function filtered() {
    return problems.filter(p => matches(p) && inScope(p) && (!filters.archetype || p.archetype === filters.archetype))
      .sort(({new:newest,topic:topicOrder,asc:(a,b)=>a.marks-b.marks,desc:(a,b)=>b.marks-a.marks})[filters.sort]);
  }

  function sidebar() {
    const el = $('#syllabus');
    const scroll = el.scrollTop;
    const pool = problems.filter(p => matches(p) && (!filters.archetype || p.archetype === filters.archetype)
      && (scope !== 'monday' || p.topic > 2 || isMonday(p)));
    const numbers = new Map();
    for (const p of pool) for (const k of [p.topic,p.subtopic]) numbers.set(k,(numbers.get(k)||0)+1);
    const options = [...new Set(problems.filter(inScope).map(p=>p.archetype))].sort((a,b)=>a.localeCompare(b));
    el.innerHTML = `<section><h2>Study scope</h2>${join(scopes, ([id,symbol,name,detail]) =>
      `<button class="scope" data-action="scope" data-value="${id}" aria-pressed="${id === scope}">
        ${icon(symbol)}<span>${name}${detail ? ` <small>(${detail})</small>` : ''}</span>
        ${flags[id] ? `<span class="num">${flags[id].size}</span>` : ''}</button>`)}
      </section><section><h2>Syllabus</h2>${join(syllabus, ({topic:t,name,subtopics}) =>
        `<button class="topic ${filters.topic === t ? 'active' : ''} ${scope === 'monday' && t > 2 ? 'off-scope' : ''}" data-action="topic" data-value="${t}" aria-expanded="${expanded === t}">
          <span class="number t${t}">${t}</span><span>${escape(name)}</span><span class="num">${numbers.get(t)||0}</span>${icon(expanded === t ? 'down' : 'right')}</button>
        ${expanded === t ? `<div class="subs">${join(subtopics, ({code,name:title}) => {
          const off = scope === 'monday' && !mondaySubtopics.has(code);
          return `<button class="${off ? 'off-scope' : ''}" data-action="sub" data-value="${code}" aria-pressed="${filters.sub === code}"><span>${code} ${escape(title)}</span><span class="num">${off ? '—' : (numbers.get(code)||0)}</span></button>`;
        })}</div>` : ''}`)}
      </section><section><h2>Exercise archetype</h2>
      ${select('archetype','Exercise archetype',[['','All archetypes'], ...options.map(v=>[v,v])],filters.archetype)}</section>`;
    el.scrollTop = scroll;
    const total = problems.length, done = flags.done.size;
    const percent = total ? Math.round(done/total*100) : 0;
    $('#progress').innerHTML = `<div><strong>${icon('bars')}Overall progress</strong><b>${percent}%</b></div>
      <progress value="${done}" max="${total||1}"></progress>${done} of ${total} completed
      <button class="btn soft" data-action="backups">Back up &amp; restore</button>`;
    renderMath(el);
  }

  function filterBar() {
    $('#filters').innerHTML = `<div class="filter-bar panel">
      <div class="search-row"><label class="search">${icon('search')}<input type="search" id="query" aria-label="Search questions" placeholder="Search questions, topics or keywords…" value="${escape(filters.query)}"></label>
      ${select('sort','Sort',filterOptions.sort,filters.sort,'sort')}</div>
      <div class="select-row">${join(['paper','section','year','difficulty','sourceType'],
        k=>select(k,k === 'sourceType' ? 'Source' : k,filterOptions[k],filters[k]))}</div></div>`;
  }
  function printMenu() {
    return `<details class="print-menu"><summary class="btn primary">${icon('print')}<span>Export / Print Full PDF</span><span class="compact">PDF</span> ${icon('down')}</summary>
      <div>${button('print','Exam Only','file','menu-item','exam')}${button('print','Exam + Step-by-Step Solutions','book','menu-item','solutions')}</div></details>`;
  }
  function themeButton() {
    const dark = document.documentElement.dataset.theme === 'dark';
    const label = dark ? 'Light mode' : 'Dark mode';
    $('#theme').innerHTML = icon(dark ? 'sun' : 'moon') + '<span>'+label+'</span>';
    $('#theme').setAttribute('aria-label','Switch to '+label.toLowerCase());
    $('#theme').title = label;
  }

  // A wave graphic drawn from a family of curves, unique to each study view.
  function landscape() {
    const shift = {bank:0,guide:42,mock:-36}[mode];
    const curves = Array.from({length:31},(_,i)=>{
      const t = i/30;
      return `<path opacity="${0.27+t*.67}" d="M${-10+t*28} ${153+t*40}
        C${95+t*88} ${130-t*200} ${125+t*56} ${-75+t*365} ${237+t*102} ${68-t*20+shift}
        S${415+t*22} ${140-t*300} 560 ${-80+t*256}"/>`;
    }).join('');
    return `<svg class="landscape" viewBox="0 0 525 144" preserveAspectRatio="none" aria-hidden="true">
      <defs><pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M16 14v4m-2-2h4" stroke="#90c7aa" opacity=".48"/></pattern></defs>
      <rect x="30" width="495" height="144" fill="url(#grid)"/>
      <g fill="none" stroke="#cefa87" stroke-width=".92">${curves}</g>
      <path d="M237 0v144M94 ${68+shift}H525" stroke="#c4f8d3" opacity=".44" stroke-dasharray="3 5"/>
      <circle cx="237" cy="${68+shift}" r="8" fill="#0b503f" stroke="#e0ffa1"/>
      <circle cx="237" cy="${68+shift}" r="3.5" fill="#e0ffa1"/>
    </svg>`;
  }
  function render() {
    const title = {bank:'Questionbank',guide:'Archetype Guide',mock:'Mock Exams'}[mode];
    document.title = title + ' · Mathfolio | IB Math AA SL';
    $$('nav button').forEach(el => el.setAttribute('aria-pressed',el.dataset.value === mode));
    $('#heading').innerHTML = `${landscape()}<div class="intro"><small>IB MATHEMATICS <i></i> AA SL</small><h1>${title}</h1><p>${{
      bank: scope === 'monday'
        ? 'Monday P2 SL scope: Topic 1 (1.1–1.9 all) & Topic 2 (2.1, 2.2a–b, 2.3a–b, 2.4–2.6, 2.7b). Excludes 2.7a/c & 2.8–2.11.'
        : 'Practice by topic and exercise type.',
      guide: scope === 'monday'
        ? 'Recurring patterns in Monday’s SL scope (SL 1.1–1.9 & 2.1–2.7b).'
        : 'Explore recurring question patterns and work through examples.',
      mock:'Choose a preset or build a timed paper from the questionbank.'
    }[mode]}</p></div>`;
    $('#filters').innerHTML = '';
    if (mode !== 'mock' && !practice) filterBar();
    results();
  }

  function tag(p) {
    return `<span class="pill t${p.topic}">${escape(p.subtopic)} · ${math(p.subtopicName)}</span>`;
  }
  function toggle(p, key, symbol, label) {
    const active = flags[key].has(p.id);
    return `<button class="icon-btn ${key}" data-action="${key}" aria-label="${label}" title="${label}" aria-pressed="${active}">${icon(symbol)}</button>`;
  }
  function figures(p, printing) {
    if (!p.diagramImages?.length) return '';
    const images = join(p.diagramImages, (src,i) => {
      const img = `<img src="${escape(src)}" alt="Diagram ${i+1} for ${escape(p.source)}">`;
      return printing ? img : `<button data-action="view" aria-label="Enlarge diagram ${i+1}">${img}${icon('zoom')}</button>`;
    });
    return printing ? `<div class="printed-images">${images}</div>` :
      `<details open class="figures"><summary>${icon('diagram')}Official diagram${p.diagramImages.length > 1 ? 's' : ''} ${icon('down')}</summary><div>${images}</div></details>`;
  }
  function prompt(p, printing = false) {
    return `<div class="statement"><div class="prose">${prose(p.statementLatex)}</div>${figures(p,printing)}
      ${join(p.parts, part=> `<div class="part"><b>${escape(part.label)}</b><div class="prose">${prose(part.promptLatex)}</div>
      <span>${part.marks != null ? '['+escape(part.marks)+']' : ''}</span></div>`)}</div>`;
  }
  function step(st,i) {
    const marks = Array.isArray(st.marks) ? st.marks : [st.marks].filter(Boolean);
    return `<section class="step"><div class="step-title"><span>${i+1}</span> <b>${escape(st.part)} ${inline(st.title)}</b>
      <div class="badges">${join(marks,m=>{
        const code = String(m).replace(/[\[\]]/g,'');
        const type = code.startsWith('AG') ? 'AG' : code.charAt(0);
        return `<span class="mark m${escape(type)}">[${escape(code)}]</span>`;
      })}</div></div><div class="prose">${prose(st.contentLatex)}</div>
      ${st.gdcTip ? `<div class="tip"><strong>${icon('calc')}GDC Tip</strong> ${inline(st.gdcTip)}</div>` : ''}</section>`;
  }
  const unavailable = '<div class="notice">Official markscheme not included for this paper.</div>';
  function solution(p, printing = false) {
    if (p.msAvailable === false) return unavailable;
    const steps = p.steps || [];
    const n = steps.length;
    const {shown,answer} = printing ? {shown:n,answer:true} : drawers.get(p.id) || {shown:0,answer:false};
    const final = p.finalAnswerLatex;
    if (!n && !final && !p.msNotes) return '<div class="notice">No worked solution available.</div>';
    return `${!printing ? `<div class="actions">
      ${shown < n ? button('next', shown ? 'Reveal Next Step' : `Show Step 1 of ${n}`, shown ? 'right' : 'book','btn soft') : ''}
      ${shown < n && n > 1 ? button('all','Show All Steps','','btn link') : ''}
      ${shown ? button('hide','Hide Steps','','btn link') : ''}
      ${final ? button('answer',answer ? 'Hide Final Answer' : 'Final Answer','eye','btn answer') : ''}
      </div>` : ''}
      ${shown || answer || !n && !final ? `<div class="worked">
        ${join(steps.slice(0,shown),step)}
        ${answer && final ? `<div class="final"><strong>Final Answer</strong><div class="prose">${prose(final)}</div></div>` : ''}
        ${shown === n && p.msNotes ? `<div class="notes"><b>${data.meta?.sample ? 'Sample' : 'Official'} Markscheme Notes</b><div class="prose">${prose(p.msNotes)}</div></div>` : ''}
      </div>` : ''}`;
  }
  function card(p, index) {
    return `<article class="question panel" data-id="${escape(p.id)}">
      <div class="card-top">
        <span class="index">${String(index+1).padStart(2,'0')}</span>
        <h3>${escape(p.source)}</h3>
        <div class="metadata"><span class="calculator">${icon('calc')}${p.calculator ? 'GDC':'No GDC'}</span>
          <b>[${count(p.marks,'mark')}]</b></div>
        <div class="tools">${toggle(p,'saved','save','Bookmark')}${toggle(p,'done','done','Mark done')}</div>
      </div>
      <div class="tags">${tag(p)}<span class="pill pattern">${math(p.archetype)}</span></div>
      ${prompt(p)}<div class="solution">${solution(p)}</div></article>`;
  }
  function guide(list) {
    const groups = new Map();
    for (const p of list) {
      const key = JSON.stringify([p.topic,p.subtopic,p.archetype]);
      if (!groups.has(key)) groups.set(key,[]);
      groups.get(key).push(p);
    }
    return [...groups.values()];
  }
  function pattern(group) {
    const first = group[0];
    const years = group.filter(p=>p.sourceType === 'past-paper').map(p=>Number(p.year)).filter(Boolean);
    const p2 = group.filter(p=>p.paper === 'P2').length;
    const min = Math.min(...years), max = Math.max(...years);
    const span = years.length ? `${count(years.length,'appearance')} ${min === max ? 'in '+min : 'across '+min+'–'+max}` : '';
    const qb = group.length - years.length;
    return `<details class="panel group"><summary><div>${tag(first)}<h3>${math(first.archetype)}</h3>
      <p>${[span,qb ? qb + ' from questionbank' : ''].filter(Boolean).join(' · ')}</p></div>
      <div class="metrics"><span><b>${group.length-p2}</b>Paper 1</span><span><b>${p2}</b>Paper 2</span><span><b>${(sum(group)/group.length).toFixed(1)}</b>Avg marks</span></div>${icon('down')}</summary>
      ${join(group,p=>button('practice',`<b>${escape(p.source)}</b><span>${p.paper} · ${escape(p.difficulty)} · ${count(p.marks,'mark')}</span>${icon('right')}`,'','example',p.id))}</details>`;
  }
  let guidePosition = 0;
  let focusRun = null;
  function showFocus() {
    const {list,index} = focusRun;
    const current = list[index];
    const el = $('#results');
    const control = (label,dir,symbol,disabled) =>
      `<button class="btn" aria-label="${label} question" data-action="move" data-value="${dir}" ${disabled ? 'disabled' : ''}>${icon(symbol)}<span>${label}</span></button>`;
    el.innerHTML = `<div class="focus-bar">
        ${button('exit','Exit Focus','x','btn link')}
        <strong>${index+1} / ${list.length}</strong>
        ${control('Previous',-1,'back',!index)}${control('Next',1,'right',index===list.length-1)}
        <progress value="${index+1}" max="${list.length}"></progress>
      </div>
      ${card(current,index)}
      <div class="shortcuts"><kbd>←</kbd> <kbd>→</kbd> Change question
      ${current.msAvailable && current.steps.length ? '<kbd>S</kbd> Reveal a step' : ''}
      <kbd>Esc</kbd> Exit Focus</div>`;
    renderMath(el);
    top();
  }
  function moveFocus(dir) {
    const next = focusRun.index+dir;
    if (next>=0 && next<focusRun.list.length) {
      focusRun.index = next;
      showFocus();
    }
  }
  function exitFocus() {
    const {index,list,scroll,start} = focusRun;
    focusRun = null;
    document.body.classList.remove('focusing');
    const position = filtered().indexOf(list[index]);
    if (position>=0) page = Math.floor(position/pageSize)+1;
    results();
    if (start===index || position<0) window.scrollTo(0,scroll);
    else $$('article')[position%pageSize]?.scrollIntoView();
  }
  function results() {
    sidebar();
    const el = $('#results');
    el.setAttribute('aria-busy','false');
    if (mode === "mock") { el.innerHTML = building ? builder() : runner(); syncRunner(); }
    else if (practice) el.innerHTML = button('return','Back to archetypes','back','btn link return') + card(practice,0);
    else {
      const list = filtered();
      const items = mode === 'guide' ? guide(list) : list;
      const pages = Math.ceil(items.length/pageSize);
      page = Math.max(1, Math.min(page,pages));
      const start = (page-1)*pageSize;
      const active = [filters.sub || (filters.topic ? 'Topic '+filters.topic : ''),filters.archetype].filter(Boolean).join(' · ');
      el.innerHTML = `<div class="results-bar"><span role="status"><strong>${count(list.length)}</strong> <span>·</span> ${mode === 'guide' ? count(items.length,'archetype') : count(sum(list),'mark')}${active ? ' · '+math(active) : ''}</span>
        ${button('reset','<span>Reset filters</span><span class="compact">Reset</span>','reset','btn link')}${mode === 'bank' && list.length ? `<button class="btn focus-trigger" data-action="focus" title="Focus mode" aria-label="Focus mode">${icon('focus')}<span>Focus</span></button>${printMenu()}` : ''}</div>
        ${items.length ? join(items.slice(start,start+pageSize),(item,i) => mode === 'guide' ? pattern(item) : card(item,i+start)) :
          `<div class="panel empty">${icon('search')}<h3>No matching questions</h3><p>${flags[scope]?.size === 0 ? 'Use the bookmark or check icon on a question to add it here.' : 'Try a different scope or clear the current filters.'}</p>${button('browse','Browse full syllabus','','btn soft')}</div>`}
        ${pages>1 ? `<div class="pagination">${page>1 ? button('page','Previous','back','btn',page-1) : ''} Page ${page} of ${pages} ${page<pages ? button('page','Next','right','btn',page+1) : ''}</div>` : ''}`;
    }
    renderMath(el);
  }
  function refresh() {
    practice = null;
    if (mode === 'mock') mode = 'bank';
    page = 1;
    render();
    top();
  }

  const presetSpecs = [
    ['Monday P2 SL Exact Test Mock','SL 1.1–1.9 & 2.1–2.7b · Paper 2',80,90,/monday/i,p=>isMonday(p) && p.paper==='P2'],
    ['Full AA SL Paper 2 Mock','Topics 1–5 · Paper 2',80,90,/^full/i,p=>p.paper==='P2'],
    ['1A · Sequences, Series & Finance','SL 1.2–1.4, 1.8',32,35,/\b1a\b/i,p=>isMonday(p) && /^SL 1\.[2348]$/.test(p.subtopic)],
    ['1B · Logs, Proof & Binomial','SL 1.1, 1.5–1.7, 1.9',32,35,/\b1b\b/i,p=>isMonday(p) && /^SL 1\.[15679]$/.test(p.subtopic)],
    ['2A · Lines, Functions, Composite & Inverse','SL 2.1–2.5',32,35,/\b2a\b/i,p=>isMonday(p) && /^SL 2\.[1-5]$/.test(p.subtopic)],
    ['2B · Quadratics & Graph Features (Monday)','SL 2.4, 2.6, 2.7b',32,35,/\b2b\b/i,p=>isMonday(p) && /^SL 2\.[467]$/.test(p.subtopic)],
    ['Later Topic 2 · Discriminant, Rationals & Transforms','SL 2.7a/c, 2.8–2.11 (Not on Mon)',36,40,/later topic 2/i,p=>/^SL 2\.(?:[7-9]|10|11)$/.test(p.subtopic) && !isMonday(p)],
    ...[3,4,5].map(t=>[topics[t-1],'Topic '+t,t===5?40:36,t===5?45:40,new RegExp('topic '+t,'i'),p=>p.topic===t])
  ];
  const custom = {topics:new Set([1,2]), paper:'P2', marks:80, mondayOnly:true};
  let presets;
  function loadPresets() {
    return presetSpecs.map(([title,desc,target,minutes,match,test])=>{
      const preset = data.mockPresets?.find(x=>match.test(x.title || x.id));
      const ids = [...new Set(preset?.problemIds || [])];
      const questions = ids.map(id=>byId.get(id)).filter(p=>p && test(p));
      const pool = problems.filter(test);
      return {title,desc,target:preset?.targetMarks || target,minutes:preset?.durationMin || minutes,
        questions:questions.length === ids.length ? questions : [],pool};
    });
  }
  function presetTile(p,i) {
    return `<button class="panel preset" data-action="preset" data-value="${i}" ${p.pool.length ? '' : 'disabled'}>
      <div><small>${p.desc}</small><h3>${p.title}</h3>
      <span>${p.pool.length ? `${icon('clock')}${p.minutes} min · ~${p.target} marks` : 'No questions available'}</span></div>${icon('right')}</button>`;
  }
  function builder() {
    return `${mock ? button('resume','Return to current exam','back','btn soft return') : ''}
      <div class="preset-grid featured">${join(presets.slice(0,2),presetTile)}</div>
      <section class="builder panel"><h3>Custom Mock Builder</h3>
        <fieldset><legend>Select topics</legend>${join(topics,(name,i)=>`<label class="choice"><input type="checkbox" value="${i+1}" ${custom.topics.has(i+1)?'checked':''}>${i+1}. ${name}</label>`)}</fieldset>
        <label class="choice monday-toggle"><input type="checkbox" data-monday-only ${custom.mondayOnly?'checked':''}>Restrict Topic 2 to Monday SL scope (SL 2.1–2.7b only; excludes 2.7a/c &amp; 2.8–2.11)</label>
        <div class="custom-row"><div>Paper${select('customPaper','Mock paper',[['P2','Paper 2 (GDC)'],['P1','Paper 1 (No GDC)'],['','Both']],custom.paper)}</div>
        <div>Target marks${select('customMarks','Target marks',[30,45,60,80].map(m=>[m,m]),custom.marks)}</div>
        ${button('generate','Generate Fresh Mock','shuffle','btn primary')}</div><div id="builder-error" role="alert"></div></section>
      <h2 class="section-title">Monday Test Mini-Mocks (SL 1.1–1.9 &amp; 2.1–2.7b)</h2><div class="preset-grid">${join(presets.slice(2,6),(p,i)=>presetTile(p,i+2))}</div>
      <h2 class="section-title">Later Topic 2 &amp; Year 2 Topic Mocks</h2><div class="preset-grid year2">${join(presets.slice(6),(p,i)=>presetTile(p,i+6))}</div>`;
  }
  // Randomized subset sum. Keep the most diverse paper at each reachable mark total.
  function assemble(pool,target) {
    const shuffled = pool.slice();
    for (let i=shuffled.length-1;i>0;i--) {
      const j = Math.floor(Math.random()*(i+1));
      [shuffled[i],shuffled[j]] = [shuffled[j],shuffled[i]];
    }
    const limit = target + Math.max(...pool.map(p=>p.marks));
    const dp = [{list:[],score:0}];
    for (const p of shuffled) {
      for (let i=limit;i>=p.marks;i--) {
        const before = dp[i-p.marks];
        if (!before) continue;
        const list = [...before.list,p];
        const score = new Set(list.map(q=>q.topic)).size*100 +
          new Set(list.map(q=>q.section)).size*10 + new Set(list.map(q=>q.subtopic)).size;
        if (!dp[i] || dp[i].score < score) dp[i] = {list,score};
      }
    }
    let best = 0;
    for (let i=1;i<=limit;i++) if (dp[i] && (!best || Math.abs(target-i)<Math.abs(target-best))) best=i;
    return dp[best].list.sort((a,b)=>a.section.localeCompare(b.section));
  }
  function startMock({title,target,minutes,pool,questions}) {
    if (!pool.length) {
      $('#builder-error').textContent = 'No questions match. Choose another topic or paper.';
      return;
    }
    const list = questions?.length ? questions : assemble(pool,target);
    mock = {title,target,list,total:sum(list),minutes,remaining:minutes*60000,deadline:0,score:0};
    building = false;
    list.forEach(p=>drawers.delete(p.id));
    results();
    top();
  }
  function runner() {
    const m = mock;
    return `<div class="runner panel">
      <div class="runner-title"><div><h3>${escape(m.title)}</h3><p>${count(m.list.length)} · ${m.total} marks${m.total !== m.target ? ' (target '+m.target+')' : ''} · ${m.minutes} min</p></div>${button('builder','Change mock','back','btn link')}</div>
      <div class="runner-controls"><div>${icon('clock')}<strong id="timer"></strong>
      ${button('timer','Start','play','btn primary')}${button('restart','Reset','reset','btn')}</div>
      <div><label>Self-score <input type="number" min="0" max="${m.total}" value="${m.score}" id="score"> / ${m.total}</label>
      <strong id="grade"></strong></div></div>
      <div class="runner-print">${button('print','Print / Save Clean Exam PDF','print','btn','exam')}
      ${button('print','Print / Save PDF + Solutions','book','btn','solutions')}</div></div>
      ${join(m.list,(p,i)=>(p.section!==m.list[i-1]?.section ? `<h2 class="section-title">Section ${escape(p.section)}</h2>` : '')+card(p,i))}`;
  }
  function tick() {
    if (!mock) return;
    if (mock.deadline) {
      mock.remaining = Math.max(0,mock.deadline-Date.now());
      if (!mock.remaining) mock.deadline = 0;
    }
    const timer = $('#timer');
    if (!timer) return;
    const s = Math.ceil(mock.remaining/1000);
    const text = s ? `${Math.floor(s/60)}:${String(s%60).padStart(2,'0')}` : 'Time’s up';
    if (timer.textContent !== text) timer.textContent = text;
    const btn = $('[data-action="timer"]');
    const label = mock.deadline ? 'Pause' : 'Start';
    if (btn.textContent !== label) btn.innerHTML = icon(mock.deadline?'pause':'play') + label;
    btn.disabled = !s;
  }
  function grade() {
    const pct = mock.score*100/mock.total;
    const level = 1 + [17,29,44,58,68,79].filter(t=>pct>=t).length;
    $('#grade').textContent = `${Number(pct.toFixed(1))}% · Est. grade ${level}/7`;
  }
  function syncRunner() {
    tick();
    if ($('#grade')) grade();
  }
  const printRoot = $('#printout');
  let printing = false;
  function preparePrint(withSolutions) {
    const exam = mode === 'mock' && !building;
    const list = exam ? mock.list : focusRun ? [focusRun.list[focusRun.index]] : practice ? [practice] : filtered();
    if (!list.length) return false;
    const title = exam ? mock.title : 'IB Mathematics · Analysis and Approaches SL';
    const heading = `<div class="print-head"><b>${data.meta?.sample ? 'Sample questions · ' : ''}IB Math AA SL</b>
      <h1>${escape(title)}</h1>${count(list.length)} · ${count(sum(list),'mark')}${exam?' · '+mock.minutes+' minutes':''}<p>Name ___________________________________ &nbsp; Date ______________</p></div>`;
    printRoot.innerHTML = heading + join(list,(p,i)=>`<section class="printed">
      <h3>${i+1}. &nbsp; ${escape(p.source)} <span>[${count(p.marks,'mark')}]</span></h3>
      <small>Section ${escape(p.section)} · ${p.calculator ? 'GDC':'No GDC'}</small>
      ${prompt(p,true)}</section>`) + (withSolutions ?
      `<div class="print-solutions"><h1>Step-by-Step Solutions</h1>${join(list,(p,i)=>`<section class="printed">
        <h3>${i+1}. &nbsp; ${escape(p.source)}</h3>${solution(p,true)}</section>`)}</div>` : '');
    typeset(printRoot);
    return true;
  }
  async function exportPDF(withSolutions) {
    if (printing) return;
    $('.print-menu')?.removeAttribute('open');
    printing = true;
    try {
      if (!preparePrint(withSolutions)) return;
      document.body.classList.add('preparing');
      await Promise.all([...printRoot.querySelectorAll('img')].map(img=>img.decode().catch(()=>{})));
      await document.fonts?.ready;
      window.print();
    } finally {
      document.body.classList.remove('preparing');
      printing = false;
    }
  }
  window.addEventListener('beforeprint',()=>{ if (!printing) preparePrint(false); });
  window.addEventListener('afterprint',()=>{ printRoot.replaceChildren(); });


  document.addEventListener('error', event=>{
    const img = event.target;
    if (img.tagName !== 'IMG') return;
    if (img.closest('.figures, .printed-images')) {
      (img.closest('button') || img).replaceWith('Diagram unavailable.');
    }
  },true);
  function closeSidebar() { document.body.classList.remove('open'); }
  function updateProgress() {
    // Counts and filtered lists only include questions in this edition.
    const changed = new Set();
    for (const [kind,set] of Object.entries(flags)) {
      for (const p of problems) {
        const active = progress.has(kind,progressId(p));
        if (active === set.has(p.id)) continue;
        changed.add(kind);
        if (active) set.add(p.id);
        else set.delete(p.id);
      }
    }
    $('#progress-warning').textContent = progress.notice();
    const hidden = progress.size('saved') + progress.size('done') - flags.saved.size - flags.done.size;
    $('#backup-hidden').textContent = hidden ? `Backups also include ${count(hidden,'mark')} for questions outside this edition.` : '';
    if (!changed.size) return;
    if (changed.has(scope) && mode !== 'mock' && !practice && !focusRun) results();
    else {
      sidebar();
      for (const btn of $$('#results article .tools [data-action]')) {
        const kind = btn.dataset.action;
        if (changed.has(kind)) btn.setAttribute('aria-pressed',flags[kind].has(btn.closest('article').dataset.id));
      }
    }
  }

  function setupProgress() {
    $('#status').insertAdjacentHTML('afterend','<div id="progress-warning" role="alert"></div>');
    document.body.insertAdjacentHTML('beforeend',`
      <dialog id="backups" aria-labelledby="backup-title">
        <form method="dialog"><h2 id="backup-title">Back up &amp; restore</h2>
          <button class="icon-btn" aria-label="Close backup window">${icon('x')}</button></form>
        <p>Bookmarks and completed questions are saved in this browser on this device. Download a copy before clearing site data or switching browsers.</p>
        <p id="backup-hidden"></p>
        <button class="btn primary" data-action="download">Download backup</button>
        <hr>
        <p>Restore a Mathfolio backup to add its progress to yours. Your existing marks will stay in place.</p>
        <button class="btn" data-action="restore">Choose backup file</button>
        <input hidden type="file" accept=".json,application/json">
        <div role="status"></div>
      </dialog>`);
    const input = $('#backups input');
    input.addEventListener('change',async () => {
      const file = input.files[0];
      if (!file) return;
      input.value = '';
      const status = $('#backups [role=status]');
      try {
        if (file.size > 2*1024*1024) throw Error();
        const added = progress.restore(JSON.parse(await file.text()));
        updateProgress();
        status.textContent = progress.unavailable() ? progress.notice() :
          (added ? `Added ${count(added,'mark')} from the backup.` : 'All marks are already here.');
      } catch { status.textContent = 'Could not load this file. Choose a valid Mathfolio JSON backup.'; }
    });
    let timer;
    function sync() {
      clearTimeout(timer);
      progress.read();
      updateProgress();
    }
    window.addEventListener('storage',event => {
      if (event.key === 'mathfolio.theme' && ['light','dark'].includes(event.newValue)) {
        document.documentElement.dataset.theme = event.newValue;
        themeButton();
      }
      if (!progress.relevant(event.key)) return;
      clearTimeout(timer);
      timer = setTimeout(sync,25);
    });
    window.addEventListener('pageshow',event => { if (event.persisted) sync(); });
    document.addEventListener('visibilitychange',() => { if (!document.hidden) sync(); });
    sync();
    window.setupMathfolioSync?.(guestProgress, store => {
      progress = store;
      $('#backups p').textContent = store === guestProgress ?
        'Guest bookmarks and completed questions are saved in this browser on this device.' :
        'This file includes your signed-in bookmarks and completed questions, including changes waiting to sync.';
      updateProgress();
    });
  }

  function downloadProgress() {
    const file = new Blob([JSON.stringify(progress.backup(),null,2)],{type:'application/json'});
    const link = document.createElement('a');
    link.href = URL.createObjectURL(file);
    link.download = 'mathfolio-progress-' + new Date().toISOString().slice(0,10) + '.json';
    link.click();
    setTimeout(() => URL.revokeObjectURL(link.href),30000);
  }
  let openedGroups = [];
  document.addEventListener('click', event=>{
    if (!event.target.closest('.print-menu')) $('.print-menu')?.removeAttribute('open');
    if (event.target === $('#viewer')) $('#viewer').close();
    const btn = event.target.closest('[data-action]');
    if (!btn) return;
    const {action,value:v} = btn.dataset;
    const article = btn.closest('article');
    const p = article && byId.get(article.dataset.id);
    switch(action) {
      case 'focus': {
        const list = filtered();
        const start = (page-1)*pageSize;
        focusRun = {list,index:start,start,scroll:scrollY};
        document.body.classList.add('focusing');
        showFocus();
        break;
      }
      case 'move': moveFocus(+v); break;
      case 'exit': exitFocus(); break;
      case 'theme': {
        const root = document.documentElement;
        root.dataset.theme = root.dataset.theme === 'dark' ? 'light' : 'dark';
        try { localStorage.setItem('mathfolio.theme',root.dataset.theme); } catch {}
        themeButton();
        break;
      }
      case 'sidebar':
        document.body.classList.toggle(isMobile()?'open':'collapsed');
        break;
      case 'mode':
        mode = v; practice = null; page = 1; render(); top(); break;
      case 'scope': case 'browse': case 'reset':
        if (action !== 'reset') scope = v || 'full';
        filters = defaults(scope); expanded = 0; refresh(); closeSidebar(); break;
      case 'topic':
        if (+v>2 && scope==='monday') {
          scope = 'full';
          filters.paper = '';
        }
        expanded = expanded===+v ? 0 : +v;
        Object.assign(filters,{topic:expanded,sub:'',archetype:''});
        refresh(); break;
      case 'sub':
        if (scope === 'monday' && !mondaySubtopics.has(v)) {
          scope = 'full';
          filters.paper = '';
        }
        filters.sub = filters.sub === v ? '' : v;
        filters.archetype = '';
        refresh(); closeSidebar(); break;
      case 'page': page = +v; results(); top(); break;
      case 'saved': case 'done':
        progress.set(action,progressId(p),!flags[action].has(p.id));
        updateProgress(); break;
      case 'backups':
        $('#backups [role=status]').textContent = progress.notice();
        $('#backups').showModal(); break;
      case 'download': downloadProgress(); break;
      case 'restore': $('#backups input').click(); break;
      case 'all': case 'next': case 'hide': case 'answer': {
        const drawer = drawers.get(p.id) || {shown:0,answer:false};
        if (action==='answer') drawer.answer = !drawer.answer;
        else drawer.shown = action==='hide' ? 0 : action==='all' ? p.steps.length : drawer.shown+1;
        drawers.set(p.id,drawer);
        const area = article.querySelector('.solution');
        area.innerHTML = solution(p);
        renderMath(area);
        const focus = area.querySelector(`[data-action="${action}"]`) || area.querySelector('button');
        focus?.focus({preventScroll:true});
        if (action === 'next' || action === 'answer' && drawer.answer) {
          requestAnimationFrame(()=>area.querySelector(action==='next'?'.step:last-of-type':'.final')?.scrollIntoView({block:'nearest'}));
        }
        break;
      }
      case 'practice':
        guidePosition = scrollY;
        openedGroups = $$('.group').map(el=>el.open);
        practice = byId.get(v); render(); top(); break;
      case 'return':
        practice = null; render();
        $$('.group').forEach((el,i)=>{el.open=openedGroups[i];});
        window.scrollTo(0,guidePosition); break;
      case 'view':
        $('#viewer img').src = btn.querySelector('img').src;
        $('#viewer').classList.remove('large');
        $('#viewer').showModal(); break;
      case 'zoom': $('#viewer').classList.toggle('large'); break;
      case 'close': $('#viewer').close(); break;
      case 'print': exportPDF(v==='solutions'); break;
      case 'preset': startMock(presets[+v]); break;
      case 'generate':
        startMock({title: custom.mondayOnly ? 'Custom Monday SL Mock' : 'Custom AA SL Mock',target:custom.marks,minutes:Math.round(custom.marks*90/80),
          pool:problems.filter(p=>custom.topics.has(p.topic) && (!custom.paper || p.paper===custom.paper) && (!custom.mondayOnly || p.topic > 2 || isMonday(p)))});
        break;
      case 'builder': case 'resume':
        building = action==='builder';
        if (building && mock) { tick(); mock.deadline=0; }
        results(); top(); break;
      case 'timer':
        tick();
        mock.deadline = mock.deadline ? 0 : Date.now()+mock.remaining;
        tick(); break;
      case 'restart':
        mock.deadline=0; mock.remaining=mock.minutes*60000; tick(); break;
    }
  });
  document.addEventListener('keydown',e=>{
    if ($('#account-dialog')?.open) return;
    if (focusRun && !$('#viewer').open && !e.metaKey && !e.altKey && !e.ctrlKey) {
      if (e.key==='Escape') exitFocus();
      if (e.key==='ArrowRight') moveFocus(1);
      if (e.key==='ArrowLeft') moveFocus(-1);
      if (e.key.toLowerCase()==='s' && !e.repeat) $('article [data-action=next]')?.click();
      return;
    }
    if (e.key==='Escape' && !$('#backups')?.open) {
      closeSidebar();
      $('.print-menu')?.removeAttribute('open');
    }
  });
  document.addEventListener('change',({target:el})=>{
    if (el.matches('.builder input[data-monday-only]')) {
      custom.mondayOnly = el.checked;
      return;
    }
    if (el.matches('.builder input')) {
      if (el.checked) custom.topics.add(+el.value);
      else custom.topics.delete(+el.value);
    }
    const key = el.dataset.filter;
    if (!key) return;
    if (key==='customMarks') custom.marks=+el.value;
    else if (key==='customPaper') custom.paper=el.value;
    else {
      filters[key] = el.value;
      if (key==='archetype') {refresh();closeSidebar();}
      else {page=1;results();}
    }
  });
  document.addEventListener('input',({target:el})=>{
    if (el.id==='query') {
      filters.query = el.value;
      page = 1; results();
    }
    if (el.id==='score') {
      mock.score = Math.max(0,Math.min(mock.total,Math.floor(+el.value)));
      if (el.value && +el.value!==mock.score) el.value=mock.score;
      grade();
    }
  });
  async function init() {
    themeButton();
    $$('[data-icon]').forEach(el=>el.insertAdjacentHTML('afterbegin',icon(el.dataset.icon)));
    data = window.IB_MATH_PLATFORM_DATA;
    if (!data) {
      const response = await fetch('data/all_problems.json');
      if (!response.ok) throw Error('Missing dataset');
      data = await response.json();
    }
    if (Array.isArray(data)) data = {problems:data};
    problems = data.problems.map(p=>({...p,archetype:p.archetype||p.subtopicName,
      search:[p.id,p.source,p.topicName,p.subtopic,p.subtopicName,p.archetype,p.statementLatex,...p.parts.map(part=>part.promptLatex)].join(' ').toLowerCase()}));
    byId = new Map(problems.map(p=>[p.id,p]));
    syllabus = topics.map((name,i)=>{
      const topic = i+1;
      const catalog = data.topics?.find(t=>t.topic===topic)?.subtopics || [];
      return {topic,name,subtopics:Array.from({length:sizes[i]},(_,j)=>{
        const code = `SL ${topic}.${j+1}`;
        return {code,name:catalog.find(s=>s.code===code)?.name || problems.find(p=>p.subtopic===code)?.subtopicName || ''};
      })};
    });
    presets = loadPresets();
    setupProgress();
    if (data.meta?.sample) $('#status').textContent = 'Sample edition · Original questions with illustrative paper labels.';
    if (!window.renderMathInElement) $('#status').textContent += ' Connect to the internet and reload to typeset formulas.';
    render();
    setInterval(tick,250);
  }
  init().catch(error=>{
    $('#results').setAttribute('aria-busy','false');
    $('#results').innerHTML = '<div class="notice">Unable to open the questionbank. Check data/bundle.js or serve data/all_problems.json over HTTP and reload.</div>';
    console.error(error);
  });
})();
