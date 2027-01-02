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
      const heading = /^\s*#{1,6}\s+(.+)$/.exec(lines[i]);
      if (heading) {
        blocks.push(`<p><strong>${formatInline(heading[1],tokens)}</strong></p>`);
        i++;
        continue;
      }
      const para = [];
      while (
        i < lines.length &&
        lines[i].trim() &&
        !/^\s*[-•*]\s+/.test(lines[i]) &&
        !/^\s*#{1,6}\s+\S/.test(lines[i]) &&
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
    plus:'M12 5v14M5 12h14', copy:'M8 8h13v13H8zM4 16H3V3h13v1',
    edit:'M4 16 17 3l4 4L8 20l-5 1zM14 6l4 4', trash:'M3 6h18M9 6V3h6v3M5 6l1 15h12l1-15M10 10v7m4-7v7',
    sigma:'M19 7V4H5l8 8-8 8h14v-3', chart:'M3 3v18h18M6 16l5-7 4 3 6-8M17 4h4v4',
    atom:'M13 12a1 1 0 1 1-2 0 1 1 0 1 1 2 0M3 3C10-3 27 16 21 21S-3 9 3 3M3 21C-3 15 15-3 21 3S9 27 3 21',
    flask:'M8 3h8M10 3v6L3 19q-1 2 2 2h14q3 0 2-2L14 9V3M7 14q2-2 5 0t5 0',
    dna:'M2 14c9 0 8 8 8 8M14 2c0 8 8 8 8 8M2 21C5 6 19 19 22 3M5 15l4 4M15 5l4 4M9 12l3 3M12 9l3 3',
    sprout:'M12 17v-6c0-5 4-8 10-8 0 6-4 9-10 9M12 15C6 15 2 12 2 6c6 0 10 3 10 9M2 20q2.5-2 5 0t5 0 5 0 5 0',
    globe:'M22 12a10 10 0 1 1-20 0 10 10 0 1 1 20 0M2 12h20M12 2q-9 10 0 20 9-10 0-20',
    briefcase:'M2 7h20v13H2zM8 7V4h8v3M2 11q10 5 20 0M12 12v4',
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
    minus:'M5 12h14',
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
    bars:'M5 20v-5m7 5V9m7 11V4',
    bolt:'M13 2 4 14h7l-1 8 9-12h-7z', sliders:'M4 7h9m5 0h2M4 17h2m5 0h9M18 7a2.5 2.5 0 1 1-5 0 2.5 2.5 0 1 1 5 0M11 17a2.5 2.5 0 1 1-5 0 2.5 2.5 0 1 1 5 0'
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

  const subjects = window.IBfolioSubjects, codec = window.IBfolioScopes;
  const catalog = window.IBFOLIO_CATALOG.subjects;
  const flash = window.IBfolioFlash, review = window.IBfolioReview;
  // Study pages kept in their own files. Each one registers itself under its route name.
  const pages = window.IBfolioPages || {};
  let openPage = null;
  const defaults = () => ({paper:[], section:[], year:[], difficulty:[], questionType:[], levelFilter:[],
    sort:'new', query:'', topic:0, sub:'', archetype:''});
  const eraConfig = () => subject?.syllabusEras || {current:'2025',legacy:'2016',currentLabel:'2025+',legacyLabel:'Pre-2025',title:'2025 Syllabus'};
  const eraCode = () => {
    if (!subject?.hasSyllabusToggle || activeScope || era === 'all') return 'all';
    const e = eraConfig();
    return era === 'current' ? e.current : era === 'legacy' ? e.legacy : era;
  };
  function filterOptions(forLevel, includeYear = false) {
    const activeEra = eraCode();
    const options = {paper:[['','All papers'], ...subjects.papersFor(subject,forLevel,activeEra).map(p=>[p.code,p.label])]};
    if (subject.sections.length) options.section = [['','All sections'], ...subject.sections];
    if (subject.questionTypes?.length) options.questionType = [['','All question types'], ...subject.questionTypes];
    if (includeYear) {
      const years = [...new Set(problems.filter(matchesEra).map(p=>String(p.year||'')).filter(Boolean))];
      options.year = [['','All years'], ...years.sort((a,b)=>(+b||0)-(+a||0)).map(y=>[y,y])];
    }
    options.difficulty = [['','All difficulties'], ...['Easy','Medium','Hard'].map(x=>[x,x])];
    if (forLevel==='hl') options.levelFilter = [['','All (SL + HL)'],['sl','SL'],['hl','HL']];
    return options;
  }
  const filterLabels = {paper:'Paper',section:'Section',difficulty:'Difficulty',year:'Year',
    questionType:'Question type',levelFilter:'Level',era:'Exam era'};
  const sourceLabel = `<span class="source-label" title="Source: Past papers">${icon('file')}Past papers</span>`;
  const sortOptions = [['new','Newest first'],['topic','Topic order'],['asc','Marks ↑'],['desc','Marks ↓']];
  // Progress belongs to the browser profile and stays independent of the current bank.
  const guestProgress = (() => {
    const prefix = 'mathfolio.progress.v1.';
    const kinds = ['saved','done'];
    const validId = id => typeof id === 'string' && /^[A-Za-z0-9._-]{1,128}$/.test(id);
    const pending = new Map();
    const blank = () => ({saved:new Set(), done:new Set(), times:new Map(), scope:new Map(), flash:new Map(), review:new Map(), lastCourse:''});
    let marks = blank();
    let warning = '';

    function apply(target, key, value) {
      if (key===prefix+'lastCourse') {target.lastCourse=value;return;}
      const match = /^(saved|done|times|scope|flash|review)\.(.+)$/.exec(key.slice(prefix.length));
      if (!match || !validId(match[2])) return;
      const [,kind,id] = match;
      if (kind === 'flash') {
        if (flash.isKey(id) && flash.isPacked(value)) target.flash.set(id,flash.merge(target.flash.get(id),value));
        else warning = 'Some flash question progress could not be read.';
        return;
      }
      if (kind === 'times') {
        if (/^\d{1,3}$/.test(value)) target.times.set(id,+value);
        else warning = 'Some saved progress could not be read.';
        return;
      }
      if (kind === 'review') {
        if (review.isPacked(value)) target.review.set(id,value);
        else warning = 'Some question results could not be read.';
        return;
      }
      if (kind === 'scope') {
        if (value === '0') target.scope.delete(id);
        else if (codec.isValidId(id) && codec.decode(value)) target.scope.set(id,value);
        else warning = 'Some saved scopes could not be read.';
        return;
      }
      if (value === '1') target[kind].add(id);
      else if (value === '0') target[kind].delete(id);
      else warning = 'Some saved progress could not be read.';
    }

    function read() {
      const next = blank();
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

    function persist(key,value) {
      apply(marks,key,value);
      try {
        localStorage.setItem(key,value);
        pending.delete(key);
      } catch { pending.set(key,value); }
    }
    function set(kind,id,active) {
      persist(prefix + kind + '.' + id,kind === 'scope' ? (active || '0') : active ? '1' : '0');
    }

    // Another tab may have answered questions in the same subtopic since this one last read them.
    function setFlash(id,value) {
      const name = prefix+'flash.'+id;
      let stored = '';
      try { stored = localStorage.getItem(name); } catch {}
      persist(name,flash.merge(flash.merge(marks.flash.get(id),stored),value));
    }

    const setReview = (id,value) => persist(prefix+'review.'+id,value);

    // A ticked question without a number was done once.
    const times = id => marks.done.has(id) ? Math.max(1,marks.times.get(id) || 1) : 0;
    function setTimes(id,n) {
      n = Math.min(999,Math.max(0,n));
      if (n>1 || marks.times.has(id)) persist(prefix+'times.'+id,String(n));
      if (marks.done.has(id)!==n>0) set('done',id,n>0);
    }

    function backup() {
      read();
      const file = {format:'mathfolio-progress',version:1,saved:[...marks.saved],done:[...marks.done]};
      const counts = file.done.filter(id=>times(id)>1).map(id=>[id,times(id)]);
      if (counts.length) file.times = Object.fromEntries(counts);
      if (marks.scope.size) file.scopes = Object.fromEntries(marks.scope);
      if (marks.flash.size) file.flash = Object.fromEntries(marks.flash);
      if (marks.review.size) file.review = Object.fromEntries(marks.review);
      return file;
    }

    function restore(file) {
      if (file?.format !== 'mathfolio-progress' || file.version !== 1 ||
          !kinds.every(k => Array.isArray(file[k]) && file[k].every(validId))) throw Error();
      read();
      let added = 0;
      // Keep the larger number. A question that is new here is counted with its tick below.
      const ticked = new Set(file.done);
      for (const [id,n] of Object.entries(file.times || {})) {
        if (!ticked.has(id) || !Number.isInteger(n) || n>999 || n<=Math.max(1,times(id))) continue;
        if (marks.done.has(id)) added++;
        persist(prefix+'times.'+id,String(n));
      }
      for (const kind of kinds) for (const id of file[kind]) {
        if (marks[kind].has(id)) continue;
        set(kind,id,true);
        added++;
      }
      for (const [id,token] of Object.entries(file.scopes || {})) {
        if (!codec.isValidId(id) || !codec.decode(token) || marks.scope.get(id) === token) continue;
        set('scope',id,token);
        added++;
      }
      for (const [id,value] of Object.entries(file.flash || {})) {
        if (!flash.isKey(id) || !flash.isPacked(value)) continue;
        const old = marks.flash.get(id);
        if (flash.merge(old,value) === flash.merge(old)) continue;
        setFlash(id,value);
        added++;
      }
      for (const [id,value] of Object.entries(file.review || {})) {
        const old = marks.review.get(id);
        if (!validId(id) || !review.isPacked(value) || (old && review.unpack(old).last>=review.unpack(value).last)) continue;
        setReview(id,value);
        added++;
      }
      return added;
    }

    return {
      read, set, backup, restore,
      lastCourse: () => marks.lastCourse,
      setLastCourse(value) {
        if (marks.lastCourse!==value) persist(prefix+'lastCourse',value);
      },
      getScopes: () => Object.fromEntries(marks.scope),
      setScope: (id,token) => set('scope',id,token),
      deleteScope: id => set('scope',id,false),
      getFlash: () => Object.fromEntries(marks.flash),
      setFlash,
      getReview: id => marks.review.get(id),
      getReviews: () => Object.fromEntries(marks.review),
      setReview, times, setTimes,
      has: (kind,id) => marks[kind].has(id),
      size: kind => marks[kind].size,
      relevant: key => key === null || key.startsWith(prefix) || kinds.some(k => key === 'mathfolio.' + k),
      notice: () => pending.size ? 'Some changes are only in this tab. Download a backup before closing it.' : warning,
      unavailable: () => pending.size > 0
    };
  })();
  let progress = guestProgress;
  // Hold a direct-link visit until we know which account owns it.
  let checkingSession = true, pendingCourse = '';
  function rememberCourse() {
    const value = subject.id+'/'+level;
    if (checkingSession) pendingCourse=value;
    else progress.setLastCourse(value);
  }
  const flags = {saved:new Set(), done:new Set()};
  const progressId = p => p.progressId || p.id;
  let data, subject, level, problems = [], byId = new Map(), syllabus = [], legacySyllabus = [];
  let mode = 'bank', scope = 'full', filters = defaults(), activeScope = null, savedScopes = [];
  let era = 'all', showRetired = false;
  let routeVersion = 0, ready = false;
  const course = () => `${subject.shortName} ${level.toUpperCase()}`;
  const subjectScopes = () => savedScopes.filter(x=>x.spec.subject === subject.id);
  const scopeLink = ({spec,token}) => '#/'+spec.subject+'/'+spec.level+'?scope='+encodeURIComponent(token);
  const hlBadge = item => item.level==='HL' ? '<span class="hl-badge">HL</span>' : '';
  const topicLabel = t => t.numbered===false ? escape(t.name) : `${t.topic}. ${escape(t.name)} ${hlBadge(t)}`;
  function topicColor(topicNum) {
    const idx = syllabus.findIndex(t => t.topic === topicNum);
    if (idx >= 0) return (idx % 7) + 1;
    const legIdx = legacySyllabus.findIndex(t => t.topic === topicNum);
    if (legIdx >= 0) return (legIdx % 7) + 1;
    return ((Math.abs(Number(topicNum) || 1) - 1) % 7) + 1;
  }
  const eligible = (p,l) => l === 'hl' || p.level !== 'HL';
  let page = 1, expanded = 0, practice = null, mock = null, building = true;
  const pageSize = 12;
  const drawers = new Map();
  const isMobile = () => matchMedia('(max-width: 930px)').matches;
  const top = () => window.scrollTo(0,0);
  const topicOrder = (a,b) => a.subtopic.localeCompare(b.subtopic, 'en', {numeric:true});
  const newest = (a,b) => (Number(b.year)||0) - (Number(a.year)||0) ||
    Number(/^nov/i.test(b.session)) - Number(/^nov/i.test(a.session)) || a.qnum - b.qnum ||
    progressId(a).localeCompare(progressId(b),'en',{numeric:true});
  function matchesEra(p) {
    if (!subject?.hasSyllabusToggle || activeScope) return true;
    const code = eraCode();
    const e = eraConfig();
    if (p.syllabus2025Fit === 'retired') return showRetired && code !== e.current;
    if (code === e.current && p.syllabus !== e.current) return false;
    if (code === e.legacy && p.syllabus !== e.legacy) return false;
    return true;
  }
  function matches(p) {
    const f = filters;
    if (!matchesScope(p) || !matchesEra(p)) return false;
    if (f.levelFilter.length && !f.levelFilter.includes(p.level.toLowerCase())) return false;
    if (['paper','section','questionType','difficulty','year'].some(k => f[k].length && !f[k].includes(String(p[k])))) return false;
    return !f.query.trim() || p.search.includes(f.query.toLowerCase().trim());
  }
  function matchesScope(p) {
    return (!flags[scope] || flags[scope].has(p.id)) && (!activeScope || codec.matchesProblem(activeScope.spec,p));
  }
  function inScope(p) {
    return (!filters.topic || p.topic === filters.topic) && (!filters.sub || p.subtopic === filters.sub);
  }
  function filtered() {
    return problems.filter(p => matches(p) && inScope(p) && (!filters.archetype || p.archetype === filters.archetype))
      .sort(({new:newest,topic:topicOrder,asc:(a,b)=>a.marks-b.marks,desc:(a,b)=>b.marks-a.marks})[filters.sort]);
  }

  function switcher() {
    const e = eraConfig();
    $('#switcher').innerHTML = `<label class="select">${icon(subject.icon)}<select id="subject-switcher" aria-label="Switch subject">
      ${join(subjects.all(),s=>`<option value="${s.id}" ${subject===s?'selected':''}>${escape(s.shortName)}</option>`)}
      </select>${icon('down')}</label>
      <div class="levels" role="group" aria-label="Study level">${join(['sl','hl'],l=>
        `<a href="#/${subject.id}/${l}" ${l===level?'aria-current="page"':''}>${l.toUpperCase()}</a>`)}</div>
      ${subject.hasSyllabusToggle ? `<div class="era-toggle" role="group" aria-label="Exam syllabus era">
        ${join([
          ['all','All years',`All exams organized under the ${e.title}`],
          ['current',e.currentLabel,`${e.currentLabel} syllabus exams only`],
          ['legacy',e.legacyLabel,`${e.legacyLabel} exams categorized under the ${e.title}`],
        ],([v,lbl,tip])=>
          `<button type="button" data-action="era" data-value="${v}" aria-pressed="${era===v}" title="${escape(tip)}">${escape(lbl)}</button>`)}
      </div>` : ''}`;
  }
  function scopeRow(id,symbol,name,detail='') {
    return `<button class="scope" data-action="scope" data-value="${escape(id)}" aria-pressed="${id === scope}">
      ${icon(symbol)}<span>${escape(name)}${detail ? `<small>${escape(detail)}</small>` : ''}</span>
      ${flags[id] ? `<span class="num">${flags[id].size}</span>` : ''}</button>`;
  }
  function savedRow({id,spec}) {
    return `<div class="custom-scope">${scopeRow('custom:'+id,'target',spec.name,
      spec.level.toUpperCase()+' · '+codec.summarize(spec))}
      <div>${join([['copy','Copy share link'],['edit','Edit'],['trash','Delete']],([action,label])=>
        `<button class="icon-btn" data-action="${action}-scope" data-value="${escape(id)}" aria-label="${label} · ${escape(spec.name)}" title="${label}">${icon(action)}</button>`)}</div></div>`;
  }
  function sidebar() {
    const el = $('#syllabus');
    const scroll = el.scrollTop;
    const pool = problems.filter(p => matches(p) && (!filters.archetype || p.archetype === filters.archetype));
    const numbers = new Map();
    for (const p of pool) for (const k of [p.topic,p.subtopic]) numbers.set(k,(numbers.get(k)||0)+1);
    const options = [...new Set(problems.filter(p=>matchesScope(p)&&matchesEra(p)&&inScope(p)).map(p=>p.archetype))].sort((a,b)=>a.localeCompare(b));
    const retiredCount = subject.hasSyllabusToggle && !activeScope ? problems.filter(p=>p.syllabus2025Fit==='retired').length : 0;
    const topicRow = topic => {
      const {topic:t,name,subtopics} = topic;
      const color = topicColor(t);
      const label = topic.numbered===false ? escape(name) : `${t}. ${escape(name)}`;
      return `<button class="topic ${filters.topic === t ? 'active' : ''}" data-action="topic" data-value="${t}" aria-expanded="${expanded === t}">
        <span class="number t${color}">${icon('layers')}</span><span>${label} ${hlBadge(topic)}</span>
        <span class="num">${numbers.get(t)||0}</span>${icon(expanded === t ? 'down' : 'right')}</button>
      ${expanded === t ? `<div class="subs">${join(subtopics, sub =>
        `<button data-action="sub" data-value="${escape(sub.code)}" aria-pressed="${filters.sub === sub.code}"><span>${escape(sub.code)} ${escape(sub.name)} ${hlBadge(sub)}</span><span class="num">${numbers.get(sub.code)||0}</span></button>`)}</div>` : ''}`;
    };
    const retiredTopics = showRetired && era !== 'current' ? legacySyllabus.filter(t => (numbers.get(t.topic) || 0) > 0) : [];
    const e = eraConfig();
    el.innerHTML = `<section><h2>Study scope</h2>${scopeRow('full','layers','Full '+course())}
      <a class="scope mocks-link" href="#/mocks-2027">${icon('cap')}<span>${mockEntries().some(x=>x.spec.subject===subject.id) ? 'All my mocks' : escape(mocks.name)+'<small>Get your topics for the mocks</small>'}</span></a>
      ${flash.subjects.includes(subject.id) ? `<a class="scope mocks-link" href="${flashLink(subject.id,level)}">${icon('bolt')}<span>Flash questions<small>Quick ones, no pen or paper</small></span></a>` : ''}
      ${problems.length ? `<a class="scope mocks-link" href="#/practice/${subject.id}/${level}">${icon('shuffle')}<span>Smart practice<small>Mixed sets and past mistakes</small></span></a>` : ''}
      ${join(subjectScopes(),savedRow)}
      ${button('create-scope','Create study scope','plus','scope create')}
      ${scopeRow('saved','save','Bookmarked / Review')}${scopeRow('done','done','Completed')}
      </section><section><h2>${subject.hasSyllabusToggle ? escape(e.title) : 'Syllabus'}</h2>${join(syllabus, topicRow)}
      ${retiredCount && era !== 'current' ? `<button type="button" class="retired-toggle" data-action="toggle-retired" aria-pressed="${showRetired}">
        <span>${showRetired ? 'Hide' : 'Show'} retired ${escape(e.legacy)}-only topics</span><span class="num">${retiredCount}</span></button>` : ''}
      ${retiredTopics.length ? `<div class="retired-heading">Retired (${escape(e.legacy)}-only)</div>${join(retiredTopics, topicRow)}` : ''}
      </section><section><h2>Exercise archetype</h2>
      ${select('archetype','Exercise archetype',[['','All archetypes'], ...options.map(v=>[v,v])],filters.archetype)}</section>`;
    el.scrollTop = scroll;
    const activeTotal = problems.filter(p => p.syllabus2025Fit !== 'retired').length;
    const total = activeTotal || problems.length, done = flags.done.size;
    const percent = total ? Math.round(done/total*100) : 0;
    $('#progress').innerHTML = `<div><strong>${icon('bars')}Overall progress</strong><b>${percent}%</b></div>
      <progress value="${done}" max="${total||1}"></progress>${done} of ${total} completed
      <button class="btn soft" data-action="backups">Back up &amp; restore</button>`;
    renderMath(el);
  }

  function sectionless(papers) {
    return papers.length > 0 && papers.every(code=>subject.papers.find(p=>p.code===code)?.hasSections===false);
  }
  function multiFilter(key, options) {
    const id = 'choices-'+key;
    return `<div class="select multi">
      <button type="button" data-filter="${key}" aria-expanded="false" aria-controls="${id}" ${options.length===1?'disabled':''}>
        <span></span>${icon('down')}</button>
      <div id="${id}" class="filter-options" role="group" aria-label="${filterLabels[key]}" hidden>
        ${join(options,([value,label])=>`<label><input type="checkbox" value="${escape(value)}"><span>${escape(label)}</span></label>`)}
      </div></div>`;
  }
  function filterSummary(key, selected, full) {
    if (!selected.length) return full;
    if (selected.length===1) return full.split(' (')[0];
    switch (key) {
      case 'paper': return selected.length>3 ? selected.length+' papers' : selected.join(', ');
      case 'section': return 'Sections '+selected.join(', ');
      case 'questionType': return selected.length+' types';
      case 'year': return selected.length>3 ? selected.length+' years' : full;
      case 'difficulty': return selected.length===3 ? 'All difficulties' : full;
      default: return full;
    }
  }
  function syncMulti(button) {
    const key = button.dataset.filter;
    if (key==='section') {
      button.disabled = sectionless(filters.paper);
      if (button.disabled) filters.section = [];
    }
    const selected = filters[key];
    const boxes = [...button.nextElementSibling.querySelectorAll('input')];
    for (const box of boxes) box.checked = box.value ? selected.includes(box.value) : !selected.length;
    const full = boxes.filter(box=>box.checked).map(box=>box.parentElement.textContent).join(', ');
    button.querySelector('span').textContent = filterSummary(key,selected,full);
    button.title = full;
    button.setAttribute('aria-label',filterLabels[key]+': '+full);
    button.classList.toggle('filtered',!!selected.length);
  }
  function closeMulti(outside) {
    const open = $('.multi button[aria-expanded=true]');
    if (!open || open.parentElement.contains(outside)) return;
    open.setAttribute('aria-expanded','false');
    open.nextElementSibling.hidden = true;
    if (!outside) open.focus();
  }
  function filterBar() {
    $('#filters').innerHTML = `<div class="filter-bar panel">
      <div class="search-row"><label class="search">${icon('search')}<input type="search" id="query" aria-label="Search questions" placeholder="Search questions, topics or keywords…" value="${escape(filters.query)}"></label>
      ${select('sort','Sort',sortOptions,filters.sort,'sort')}</div>
      <div class="select-row">${join(Object.entries(filterOptions(level,true)),
        ([k,options])=>multiFilter(k,options))}${sourceLabel}</div></div>`;
    $$('.multi button').forEach(syncMulti);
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

  // A common drafting grid and line weights keep the subject illustrations related.
  const series = (n,draw) => Array.from({length:n},(_,i)=>draw(i)).join('');
  const point = (x,y,r=4) => `<circle cx="${x}" cy="${y}" r="${r}" fill="var(--hero)" stroke-width="2"/>`;
  const graphAxes = `<path opacity=".6" d="M92 18v156h362M87 24l5-6 5 6m351 145 6 5-6 5"/>
    <path opacity=".4" d="${series(12,i=>`M${118+i*27} 174v5`)}${series(5,i=>`M87 ${39+i*27}h5`)}"/>`;

  function regressionArt() {
    // Observations, fitted curve and its uncertainty band.
    const estimate = t => 151-29*t-103*t*t;
    const curve = width => series(33,i=>{
      const t=i/32;
      return `${i?'L':'M'}${103+329*t} ${estimate(t)+width*(.42+2.6*(t-.5)**2)}`;
    });
    const samples = [-5,9,-14,2,-23,14,-6,9,-18,14,0,-13,17,-20,8,-9,16,-7,7,-15,21,-4,8,-12];
    return graphAxes +
      series(19,i=>`<path d="${curve((i-9)*2)}" opacity="${i===9?1:.13}" stroke-width="${i===9?2.8:1}"/>`) +
      join(samples,(dy,i)=>{
        const t=(i+.5)/samples.length,x=103+329*t,y=estimate(t);
        return `<path d="M${x} ${y}v${dy}" opacity=".6" stroke-dasharray="2 3"/>${point(x,y+dy,i%4===0?5:3)}`;
      });
  }
  function atomicArt() {
    return `<g transform="translate(267 100) scale(.93)">
      ${join([-34,0,34],(angle,i)=>`<g transform="rotate(${angle})">
        ${series(5,j=>`<ellipse rx="${146+4*j}" ry="${29+2.5*j}" stroke-width="${j===2?1.9:.8}" opacity="${j===2?.95:.3}"/>`)}
        <g transform="translate(${i===1?-154:154} 0)" stroke="var(--wave-end,var(--highlight))">${point(0,0,9)}<circle r="4" fill="var(--wave-end,var(--highlight))" stroke="none"/></g>
      </g>`)}
      <circle r="25" fill="var(--hero)" stroke-dasharray="2 5"/>
      ${series(6,i=>`<g transform="rotate(${60*i})">${point(0,12,6)}</g>`)}
      <circle r="6" fill="currentColor" stroke="none"/>
    </g>`;
  }
  function moleculeArt() {
    // Dopamine's catechol ring and two-carbon side chain.
    return `<g stroke-width="2.6">
      <path d="M145 100l32-55h64l32 55-32 55h-64zM183 55h52m26 45-26 45m-52 0-26-45"/>
      <path d="M177 45l-37-22M145 100h-41M273 100l51 30 51-30 32 19"/>
      <g fill="currentColor" stroke="none" font-family="Arial,sans-serif" font-weight="600" font-size="23">
        <text x="99" y="29">HO</text><text x="64" y="108">HO</text>
        <text x="412" y="135">NH<tspan dy="6" font-size="15">2</tspan></text>
      </g>
      ${point(324,130,4)}${point(375,100,4)}
      <g stroke-width="1" opacity=".48" stroke-dasharray="3 5">
        <circle cx="209" cy="100" r="79"/><path d="M273 100h102M324 130v-30"/>
      </g>
    </g>`;
  }
  function helixArt() {
    const wave = x => Math.sin(x*Math.PI/96);
    const strand = (sign,offset) => series(97,i=>{
      const x=i*4;
      return `${i?'L':'M'}${x} ${(sign*wave(x)*50+offset).toFixed(2)}`;
    });
    return `<g transform="translate(72 125) rotate(-8)">
      ${series(36,i=>{
        const x=6+i*10.6,y=wave(x)*50;
        return `<path d="M${x} ${-y}V${y}" stroke-width="2.3" opacity=".58"/>
          ${point(x,y,2.4)}${point(x,-y,2.4)}`;
      })}
      ${join([1,-1],sign=>series(7,i=>`<path d="${strand(sign,(i-3)*2.1)}" opacity="${i===3?1:.55}" stroke-width="${i===3?2.6:1}"/>`))}
    </g>`;
  }
  function marketArt() {
    return graphAxes + `<g stroke-width="2.5">
      <path d="M113 37L413 161M113 161L413 37"/>
      <path d="M179 37L448 148.2" stroke-dasharray="5 6" opacity=".7"/>
      <path d="M92 99H263V174M92 85.36H296V174" stroke-width="1.2" opacity=".72" stroke-dasharray="3 5"/>
      ${point(263,99,6)}${point(296,85.36,5)}
      <path d="M207 28h38m-7-6 7 6-7 6" stroke-width="1.7"/>
      <g fill="currentColor" stroke="none" font-size="18" font-family="Georgia,serif" font-style="italic">
        <text x="67" y="31">P</text><text x="457" y="193">Q</text>
        <text x="422" y="40">S</text><text x="418" y="167">D</text>
      </g>
    </g>`;
  }
  function growthArt() {
    const heights=[24,43,35,72,97,128];
    return `<g transform="translate(106 172)">
      <path d="${series(9,i=>`M${-35+i*47} 24l79-40`)}${series(5,i=>`M${-35+i*20} ${24-i*10}h376`)}" opacity=".28"/>
      ${join(heights,(h,i)=>`<g transform="translate(${i*55} 0)" stroke="${i>=3?'var(--wave-end,var(--highlight))':'currentColor'}">
        <path d="M0 0v-${h}h34v${h}z" fill="var(--hero)"/>
        <path d="M34 0l18-9v-${h}l-18 9z" fill="currentColor" fill-opacity=".09"/>
        <path d="M0 -${h}l18-9h34l-18 9z" fill="var(--wave-end,var(--highlight))" fill-opacity=".34"/>
        <path d="${series(Math.floor(h/7),j=>`M0 -${(j+1)*7}h34`)}" opacity=".3"/>
      </g>`)}
      <path d="${heights.map((h,i)=>`${i?'L':'M'}${i*55+26} ${-h-28}`).join(' ')}" stroke-width="2.4"/>
      ${join(heights,(h,i)=>point(i*55+26,-h-28,4.5))}
    </g>`;
  }
  function watershedArt() {
    return `<g stroke-width="2">
      <g transform="translate(343 62)" stroke="var(--wave-end,var(--highlight))">
        <circle r="26" fill="currentColor" fill-opacity=".09"/>
        ${series(24,i=>`<path transform="rotate(${i*15})" d="M0 -33v-7"/>`)}
      </g>
      <path d="M296 86l23-17 40 28 32-19 64 43H296Z" fill="var(--hero)"/>
      <path d="M52 121 148 54l44 32 64-61 106 96Z" fill="var(--hero)"/>
      <path d="m120 74 25-2 8 9 10-7 19 5m33-15 24-5 12 10 15-17 24 4"/>
      <path d="M226 121q75-51 191 0ZM80 121q58-53 164-12l36 12Z" fill="var(--hero)"/>
      <path d="M44 121h424"/>
      <g stroke-width="1.25" opacity=".8">
        ${series(7,i=>`<path d="M${65+i*17} ${130+i*8}H${i<2?207:192}M${i<3?311:343} ${130+i*8}H${449-i*15}"/>`)}
      </g>
      <path d="M253 121c84 12-91 19 7 36s-29 28-29 28h53s92-18 1-31 79-19-22-33Z" fill="currentColor" fill-opacity=".12"/>
    </g>`;
  }
  const courseDrawings = {'math-ai':regressionArt,physics:atomicArt,chemistry:moleculeArt,
    biology:helixArt,ess:watershedArt,economics:marketArt,'business-management':growthArt};
  function courseArt(s,home=false) {
    const draw=courseDrawings[s.id];
    if (!draw) return home ? folioArt() : landscape();
    return `<svg class="${home?'folio-art':'landscape'} course-art" viewBox="0 0 500 200" aria-hidden="true">
      <defs>
        <pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" fill="white" opacity=".23"/></pattern>
        <linearGradient id="diagram-ink" gradientUnits="userSpaceOnUse" x1="${s.id==='physics'?-130:100}" x2="${s.id==='physics'?130:360}">
          <stop stop-color="var(--highlight)"/><stop offset="1" stop-color="var(--wave-end,var(--highlight))"/>
        </linearGradient>
      </defs>
      <rect width="500" height="200" fill="url(#dots)"/>
      <g fill="none" color="var(--highlight)" stroke="url(#diagram-ink)" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.4">${draw()}</g>
    </svg>`;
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
      <defs>
        <pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M16 14v4m-2-2h4" stroke="white" opacity=".25"/></pattern>
        <linearGradient id="course-wave" gradientUnits="userSpaceOnUse" x2="525">
          <stop offset=".26" stop-color="var(--highlight)"/>
          <stop offset=".84" stop-color="var(--wave-end,var(--highlight))"/>
        </linearGradient>
      </defs>
      <rect x="30" width="495" height="144" fill="url(#grid)"/>
      <g fill="none" stroke="url(#course-wave)" stroke-width=".92">${curves}</g>
      <path d="M237 0v144M94 ${68+shift}H525" stroke="var(--lime)" opacity=".44" stroke-dasharray="3 5"/>
      <circle cx="237" cy="${68+shift}" r="8" fill="var(--hero)" stroke="var(--lime)"/>
      <circle cx="237" cy="${68+shift}" r="3.5" fill="var(--lime)"/>
    </svg>`;
  }
  function render() {
    const title = {bank:'Questionbank',guide:'Archetype Guide',mock:'Mock Exams'}[mode];
    document.title = title + ' · ' + course() + ' | IBfolio';
    $$('nav button').forEach(el => el.setAttribute('aria-pressed',el.dataset.value === mode));
    $('#heading').innerHTML = `${courseArt(subject)}<div class="intro"><small>IB ${escape(subject.code)} <i></i> <span>${level.toUpperCase()}</span></small><h1>${title}</h1><p>${{
      bank:level==='hl' ? 'SL core and HL extensions. Filter by level to practise either set.' : 'Practise by topic and question type.',
      guide:'Explore recurring question patterns and work through examples.',
      mock:'Choose a preset or build a timed paper from the questionbank.'
    }[mode]}</p></div>`;
    $('#filters').innerHTML = '';
    if (mode !== 'mock' && !practice) filterBar();
    results();
  }

  function tag(p) {
    return `<span class="pill t${topicColor(p.topic)}">${escape(p.subtopic)} · ${math(p.subtopicName)}</span>`;
  }
  function toggle(p, key, symbol, label) {
    const active = flags[key].has(p.id);
    return `<button class="icon-btn ${key}" data-action="${key}" aria-label="${label}" title="${label}" aria-pressed="${active}">${icon(symbol)}</button>`;
  }
  // The tick counts how many times a question was done. The small buttons take one off or clear it.
  function ticks(p) {
    const n = progress.times(progressId(p)), label = tickLabel(n);
    return `<span class="ticks"><button class="icon-btn done" data-action="done" aria-label="${label}" title="${label}" aria-pressed="${n>0}">${icon('done')}<span class="times" aria-hidden="true">${n || ''}</span></button>
      <button class="icon-btn small" data-action="done-less" aria-label="Take one off" title="Take one off" ${n ? '' : 'hidden'}>${icon('minus')}</button>
      <button class="icon-btn small" data-action="done-reset" aria-label="Reset to zero" title="Reset to zero" ${n>1 ? '' : 'hidden'}>${icon('reset')}</button></span>`;
  }
  const tickLabel = n => n ? `Done ${n===1 ? 'once' : n+' times'}. Add one more` : 'Mark done';
  function refreshTools() {
    for (const article of $$('article[data-id]')) {
      const p = byId.get(article.dataset.id), saved = article.querySelector('.tools .saved'), done = article.querySelector('.tools .done');
      if (!p || !saved || !done) continue;
      saved.setAttribute('aria-pressed',flags.saved.has(p.id));
      const n = progress.times(progressId(p));
      done.setAttribute('aria-pressed',n>0);
      done.title = tickLabel(n);
      done.setAttribute('aria-label',done.title);
      done.querySelector('.times').textContent = n || '';
      const less = article.querySelector('[data-action=done-less]'), reset = article.querySelector('[data-action=done-reset]');
      const focused = document.activeElement;
      less.hidden = !n;
      reset.hidden = n<2;
      if (focused===less && !n || focused===reset && n<2) done.focus({preventScroll:true});
    }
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
  function refreshChoices(article,p) {
    const area = article.querySelector('.options');
    if (!area) return;
    area.outerHTML = choices(p,false);
    renderMath(article.querySelector('.options'));
  }
  function choices(p, printing) {
    if (!p.options?.length) return '';
    const drawer = drawers.get(p.id);
    return `<div class="options">${join(p.options,(option,i)=>{
      const label = option.label || String.fromCharCode(65+i);
      const content = `<b>${escape(label)}</b><span>${inline(option.textLatex ?? option)}</span>`;
      if (printing) return `<div>${content}</div>`;
      const chosen = drawer?.choice===label;
      const correct = p.correctOption && (drawer?.answer || drawer?.choice) && label===p.correctOption;
      const wrong = chosen && p.correctOption && !correct;
      return `<button data-action="option" data-value="${escape(label)}" aria-pressed="${chosen}" class="${correct?'correct':wrong?'wrong':''}">${content}${correct?icon('done'):wrong?icon('x'):''}</button>`;
    })}</div>`;
  }
  function prompt(p, printing = false) {
    return `<div class="statement"><div class="prose">${prose(p.statementLatex)}</div>${figures(p,printing)}${choices(p,printing)}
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
  const ratingNames = {1:'No idea',2:'Lost marks',3:'Got it'};
  // Save how a question went. Changing the answer straight away replaces it instead of counting twice.
  function recordResult(p,{rating,sure=null}) {
    const drawer = drawers.get(p.id) || {shown:0,answer:false};
    const id = progressId(p);
    if (!drawer.rated) drawer.before = review.unpack(progress.getReview(id));
    drawer.rated = review.rate(drawer.before,{rating,sure},id,Date.now(),flashExam(subject.id,level,p.subtopic));
    drawers.set(p.id,drawer);
    progress.setReview(id,review.pack(drawer.rated));
    // One attempt is one tick, unless it was already ticked by hand.
    if (!drawer.ticked) progress.setTimes(id,progress.times(id)+1);
    drawer.ticked = true;
    updateProgress();
    return drawer.rated;
  }
  function resultRow(p) {
    const drawer = drawers.get(p.id), last = drawer?.rated || review.unpack(progress.getReview(progressId(p)));
    const back = last && (last.due<=Date.now() ? 'Ready to try again now.' : `Comes back ${flashWhen(last.due)}.`);
    if (!drawer || !(drawer.shown || drawer.answer || drawer.choice || drawer.rated))
      return last ? `<p class="result-note">Last time: ${ratingNames[last.rating]}. ${back}</p>` : '';
    if (drawer.choice && p.correctOption) return last ? `<p class="result-note" role="status">${back}</p>` : '';
    return `<div class="result-row" role="group" aria-label="How did it go?"><span>How did it go?</span>${join([1,2,3],v=>
      `<button type="button" class="btn" data-action="result" data-value="${v}" aria-pressed="${drawer.rated?.rating===v}">${ratingNames[v]}</button>`)}
      ${drawer.rated ? `<small role="status">${back}</small>` : ''}</div>`;
  }
  const unavailable = '<div class="notice">Official markscheme not included for this paper.</div>';
  function solution(p, printing = false) {
    if (p.msAvailable === false) return unavailable;
    const steps = p.steps || [];
    const n = steps.length;
    const {shown,answer} = printing ? {shown:n,answer:true} : drawers.get(p.id) || {shown:0,answer:false};
    const final = p.finalAnswerLatex || p.correctOption;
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
      </div>` : ''}${printing ? '' : resultRow(p)}`;
  }
  function eraBadge(p) {
    if (!subject?.hasSyllabusToggle) return '';
    const e = eraConfig();
    if (p.syllabus2025Fit === 'retired') {
      return `<span class="pill era-retired" title="Topic removed from the ${escape(e.title)}">Retired · ${escape(e.legacy)}</span>`;
    }
    if (p.syllabus === e.legacy) {
      const orig = p.legacySubtopic && p.legacySubtopic !== p.subtopic ? ` · orig. ${escape(p.legacySubtopic)}` : '';
      return `<span class="pill era-legacy" title="${escape(e.legacyLabel)} exam${orig ? ` (original ${escape(e.legacy)} subtopic ${escape(p.legacySubtopic)})` : ''}">${escape(e.legacyLabel)}${orig}</span>`;
    }
    return '';
  }
  function card(p, index) {
    return `<article class="question panel" data-id="${escape(p.id)}">
      <div class="card-top">
        <span class="index">${String(index+1).padStart(2,'0')}</span>
        <h3>${escape(p.source)}</h3>
        <div class="metadata"><span class="calculator">${icon(subject.hasCalculatorToggle?'calc':'file')}${escape(subjects.badgeFor(subject,p))}</span>
          <b>[${count(p.marks,'mark')}]</b></div>
        <div class="tools">${toggle(p,'saved','save','Bookmark')}${ticks(p)}</div>
      </div>
      <div class="tags">${hlBadge(p)}${tag(p)}<span class="pill pattern">${math(p.archetype)}</span>${eraBadge(p)}</div>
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
    const years = group.map(p=>Number(p.year)).filter(Boolean);
    const paperCounts = subjects.papersFor(subject,level).map(p=>[p.code,group.filter(q=>q.paper===p.code).length]);
    const min = Math.min(...years), max = Math.max(...years);
    const span = years.length ? `${count(years.length,'appearance')} ${min === max ? 'in '+min : 'across '+min+'–'+max}` : '';
    return `<details class="panel group"><summary><div>${tag(first)}<h3>${math(first.archetype)}</h3>
      <p>${span}</p></div>
      <div class="metrics">${join(paperCounts,([code,n])=>`<span><b>${n}</b>Paper ${escape(code.slice(1))}</span>`)}<span><b>${(sum(group)/group.length).toFixed(1)}</b>Avg marks</span></div>${icon('down')}</summary>
      ${join(group,p=>button('practice',`<b>${escape(p.source)}</b><span>${escape(p.paper)} · ${escape(p.difficulty)} · ${count(p.marks,'mark')}</span>${icon('right')}`,'','example',p.id))}</details>`;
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
  function scopeBanner() {
    const shared = scope==='shared';
    $('#scope-banner').innerHTML = activeScope ? `<div class="scope-summary">
      <div>${shared?'Viewing shared scope: ':''}<strong>${escape(activeScope.spec.name)}</strong> · ${escape(codec.summarize(activeScope.spec))}</div>
      ${shared ? button('keep-scope','Save to my scopes','plus','btn primary') : ''}
      ${button('copy-scope','Copy link','copy','btn')}
      ${button('browse','Exit scope','','btn link')}</div>` : '';
  }
  function skeleton() {
    const extras = syllabus.filter(t=>t.short==='Options' || t.numbered===false);
    const onlyHL = level==='hl' && problems.length;
    return `<section class="panel empty syllabus-empty">${icon(subject.icon)}
      <h3>${escape(course())} · ${onlyHL?'HL questions are pending':'Syllabus ready'}</h3>
      <p>${onlyHL?'The SL core is available now. ':'Explore the syllabus and save a study scope while the first questions are being prepared. '}
        ${count(syllabus.length-extras.length,'topic')}${join(extras,t=>' + '+escape(t.short))} · ${escape(subject.dataBooklet || 'No data booklet')}</p>
      <div>${join(subjects.papersFor(subject,level),p=>`<div><b>${escape(p.shortLabel)}</b>
        <span>${p[level+'Marks']} marks · ${p[level+'Minutes']} min</span></div>`)}</div>
      ${onlyHL?button('browse','Browse SL core','library','btn soft'):button('create-scope','Create study scope','plus','btn soft')}
      <p>Contributors can add question batches in <code>compiled_batches/${subject.id}/</code>.</p></section>`;
  }
  function emptyResults() {
    const hlOnly = (filters.levelFilter.length===1 && filters.levelFilter[0]==='hl') || activeScope?.spec.levelFilter==='hl';
    if (!problems.length || (hlOnly && !problems.some(p=>p.level==='HL'))) return skeleton();
    let hint = 'Try a different scope or clear the current filters.';
    if (flags[scope]?.size===0) hint = 'Use the bookmark or check icon on a question to add it here.';
    if (activeScope?.spec.sourceType==='questionbank') hint = 'This scope only includes Questionbank items. Only past papers are currently available.';
    return `<div class="panel empty">${icon('search')}<h3>No matching questions</h3><p>${hint}</p>${button('browse','Browse full syllabus','','btn soft')}</div>`;
  }
  function results() {
    scopeBanner();
    sidebar();
    const el = $('#results');
    el.setAttribute('aria-busy','false');
    if (mode === 'mock') { el.innerHTML = building ? builder() : runner(); syncRunner(); }
    else if (practice) el.innerHTML = button('return','Back to archetypes','back','btn link return') + card(practice,0);
    else {
      const list = filtered();
      const items = mode === 'guide' ? guide(list) : list;
      const pages = Math.ceil(items.length/pageSize);
      page = Math.max(1, Math.min(page,pages));
      const start = (page-1)*pageSize;
      const active = [filters.sub || syllabus.find(t=>t.topic===filters.topic)?.short,filters.archetype].filter(Boolean).join(' · ');
      el.innerHTML = `<div class="results-bar"><span role="status"><strong>${count(list.length)}</strong> <span>·</span> ${mode === 'guide' ? count(items.length,'archetype') : count(sum(list),'mark')}${active ? ' · '+math(active) : ''}</span>
        <button data-action="reset" class="btn link" aria-label="Reset filters">${icon('reset')}<span>Reset filters</span><span class="compact">Reset</span></button>${mode === 'bank' && list.length ? `<button class="btn focus-trigger" data-action="focus" title="Focus mode" aria-label="Focus mode">${icon('focus')}<span>Focus</span></button>${printMenu()}` : ''}</div>
        ${items.length ? join(items.slice(start,start+pageSize),(item,i) => mode === 'guide' ? pattern(item) : card(item,i+start)) : emptyResults()}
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

  let custom, presets;
  function paperSpec(p,l=level) {
    return {target:p[l+'Marks'],minutes:p[l+'Minutes']};
  }
  function builder() {
    const activeEra = eraCode();
    const papers = subjects.papersFor(subject,level,activeEra);
    const pool = problems.filter(p => matchesScope(p) && matchesEra(p));
    presets = papers.map(p=>({
      title:'Full Paper '+p.code.slice(1),desc:course()+' · '+p.badge,...paperSpec(p),
      pool:pool.filter(q=>q.paper===p.code)
    }));
    const saved = subjectScopes();
    if (scope==='shared') saved.unshift(activeScope);
    for (const entry of saved) {
      const {spec} = entry;
      const paper = subjects.papersFor(subject,spec.level).find(p=>p.code===spec.paper);
      const subset = data.problems.filter(p=>eligible(p,spec.level) && codec.matchesProblem(spec,p));
      const target = Math.min(sum(subset),paper?.[spec.level+'Marks']||60);
      presets.push({title:spec.name,desc:spec.level.toUpperCase()+' · '+codec.summarize(spec),target,
        minutes:minutesFor(target,paper,spec.level),pool:subset,entry});
    }
    const marks = [...new Set([30,45,60,80,...papers.map(p=>p[level+'Marks'])])].sort((a,b)=>a-b);
    return `${mock ? button('resume','Return to current exam','back','btn soft return') : ''}
      <div class="preset-grid featured">${join(presets.slice(0,papers.length),presetTile)}</div>
      ${saved.length ? `<h2 class="section-title">Study scope mocks</h2><div class="preset-grid">${join(presets.slice(papers.length),(p,i)=>presetTile(p,papers.length+i))}</div>` : ''}
      <section class="builder panel"><h3>Custom Mock Builder</h3>
        <fieldset><legend>Select topics</legend>${join(syllabus,t=>`<label class="choice"><input type="checkbox" value="${t.topic}" ${custom.topics.has(t.topic)?'checked':''}>${topicLabel(t)}</label>`)}</fieldset>
        <div class="custom-row"><div>Paper${select('customPaper','Mock paper',filterOptions(level).paper,custom.paper)}</div>
        <div>Target marks${select('customMarks','Target marks',marks.map(m=>[m,m]),custom.marks)}</div>
        ${button('generate','Generate Fresh Mock','shuffle','btn primary')}</div><div id="builder-error" role="alert"></div></section>
        ${!problems.length?skeleton():''}`;
  }
  function minutesFor(target,paper,l=level) {
    const refs = paper ? [paper] : subjects.papersFor(subject,l);
    const total = field => refs.reduce((n,p)=>n+p[l+field],0);
    return Math.max(1,Math.round(target*total('Minutes')/total('Marks')));
  }
  function presetTile(p,i) {
    return `<button class="panel preset" data-action="preset" data-value="${i}" ${p.pool.length ? '' : 'disabled'}>
      <div><small>${escape(p.desc)}</small><h3>${escape(p.title)}</h3>
      <span>${p.target ? `${icon('clock')}${p.minutes} min · ${p.target} marks` : ''}</span>${!p.pool.length?'<span>No questions available</span>':''}</div>${icon('right')}</button>`;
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
  function startMock({title,target,minutes,pool}) {
    if (!pool.length) {
      $('#builder-error').textContent = 'No questions match. Choose another topic or paper.';
      return;
    }
    const list = assemble(pool,target);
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
      ${join(m.list,(p,i)=>(p.section && p.section!==m.list[i-1]?.section ? `<h2 class="section-title">Section ${escape(p.section)}</h2>` : '')+card(p,i))}`;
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
    const gradeLevel = 1 + subjects.gradeBoundariesFor(subject,level).filter(t=>pct>=t).length;
    $('#grade').textContent = `${Number(pct.toFixed(1))}% · Est. grade ${gradeLevel}/7`;
  }
  function syncRunner() {
    tick();
    if ($('#grade')) grade();
  }
  const printRoot = $('#printout');
  let printing = false;
  function preparePrint(withSolutions) {
    if (!ready) return false;
    const exam = mode === 'mock' && !building;
    const list = exam ? mock.list : focusRun ? [focusRun.list[focusRun.index]] : practice ? [practice] : filtered();
    if (!list.length) return false;
    const title = exam ? mock.title : activeScope?.spec.name || subject.name;
    const heading = `<div class="print-head"><b>${data.meta?.sample ? 'Sample questions · ' : ''}IB ${escape(course())}</b>
      <h1>${escape(title)}</h1>${count(list.length)} · ${count(sum(list),'mark')}${exam?' · '+mock.minutes+' minutes':''}<p>Name ___________________________________ &nbsp; Date ______________</p></div>`;
    printRoot.innerHTML = heading + join(list,(p,i)=>`<section class="printed">
      <h3>${i+1}. &nbsp; ${escape(p.source)} <span>[${count(p.marks,'mark')}]</span></h3>
      <small>${p.section?'Section '+escape(p.section)+' · ':''}${escape(subjects.badgeFor(subject,p))}${p.level==='HL'?' · HL':''}</small>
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
  function readFlags() {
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
    return changed;
  }
  function updateProgress() {
    refreshMockPlans();
    const entries = Object.entries(progress.getScopes());
    const scopesChanged = entries.length!==savedScopes.length ||
      entries.some(([id,token],i)=>savedScopes[i]?.id!==id || savedScopes[i]?.token!==token);
    if (scopesChanged) savedScopes = entries.map(([id,token])=>({id,token,spec:codec.decode(token)}))
      .filter(x=>codec.isValidId(x.id)&&x.spec);
    $('#progress-warning').textContent = progress.notice();
    if (openPage) {
      readFlags();
      refreshTools();
      openPage.progressChanged?.();
      return;
    }
    if (!subject) {
      $('#backup-hidden').textContent = '';
      updateFeatured();
      renderCatalog();
      renderMocksCard();
      renderTodayCard();
      mocksProgressChanged();
      flashProgressChanged();
      return;
    }
    if (!ready) return;
    if (activeScope) {
      const match = savedScopes.find(x=>x.token===activeScope.token);
      scope = match ? 'custom:'+match.id : 'shared';
    }
    // Counts and filtered lists only include questions in this edition.
    const changed = readFlags();
    const hidden = progress.size('saved') + progress.size('done') - flags.saved.size - flags.done.size;
    $('#backup-hidden').textContent = hidden ? `Backups also include ${count(hidden,'mark')} for questions outside this edition.` : '';
    refreshTools();
    if (!changed.size && !scopesChanged) return;
    if (scopesChanged) {
      scopeBanner();
      if (mode==='mock' && building) {results();return;}
    }
    if (changed.has(scope) && mode !== 'mock' && !practice && !focusRun) results();
    else sidebar();
  }

  function setupProgress() {
    $('#status').insertAdjacentHTML('afterend','<div id="progress-warning" role="alert"></div>');
    document.body.insertAdjacentHTML('beforeend',`
      <dialog id="backups" aria-labelledby="backup-title">
        <form method="dialog"><h2 id="backup-title">Back up &amp; restore</h2>
          <button class="icon-btn" aria-label="Close backup window">${icon('x')}</button></form>
        <p>Bookmarks, completed questions and how many times you did them, question results, flash question progress and study scopes are saved in this browser on this device. Download a copy before clearing site data or switching browsers.</p>
        <p id="backup-hidden"></p>
        <button class="btn primary" data-action="download">Download backup</button>
        <hr>
        <p>Restore an IBfolio or Mathfolio backup to merge your progress and scopes. Your existing marks will stay in place.</p>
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
          (added ? `Added ${count(added,'item')} from the backup.` : 'All items are already here.');
      } catch { status.textContent = 'Could not load this file. Choose a valid IBfolio or Mathfolio JSON backup.'; }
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
    const initialSession = window.setupMathfolioSync?.(guestProgress, store => {
      const signedIn = store!==progress && store!==guestProgress;
      progress = store;
      if (signedIn && ready && subject && !checkingSession) rememberCourse();
      $('#backups p').textContent = store === guestProgress ?
        'Guest bookmarks, completed questions, question results, flash question progress and study scopes are saved in this browser on this device.' :
        'This file includes your signed-in bookmarks, completed questions, question results, flash question progress and study scopes, including changes waiting to sync.';
      updateProgress();
    });
    Promise.resolve(initialSession).then(()=>{
      checkingSession=false;
      if (!pendingCourse) return;
      progress.setLastCourse(pendingCourse);
      pendingCourse='';
      updateFeatured();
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
  let toastTimer;
  function notify(message) {
    clearTimeout(toastTimer);
    $('#toast').textContent = message;
    toastTimer = setTimeout(()=>$('#toast').textContent='',3000);
  }
  async function copyScope(entry) {
    if (!entry) return;
    const url = codec.shareUrl(entry.token,entry.spec);
    try {
      await navigator.clipboard.writeText(url);
      notify('Study scope link copied');
    } catch {
      const text = document.createElement('textarea');
      text.value = url;
      text.style.position = 'fixed';
      document.body.append(text);
      text.select();
      let copied = false;
      try {copied = document.execCommand('copy');} catch {}
      text.remove();
      if (copied) notify('Study scope link copied');
      else window.prompt('Copy this study scope link',url);
    }
  }
  function deleteScope(entry) {
    if (!entry || !confirm('Delete “'+entry.spec.name+'” from your scopes?')) return;
    progress.deleteScope(entry.id);
    $('#scope-dialog').close();
    if (scope==='custom:'+entry.id) changeScope('full');
    updateProgress();
    notify('Study scope deleted');
  }

  const editor = $('#scope-dialog');
  let editing;
  function openEditor(entry) {
    editing = entry;
    const hasEra = Boolean(subject.hasSyllabusToggle);
    const e = eraConfig();
    const spec = entry?.spec || {level,name:'',era:hasEra && era!=='all' ? eraCode() : ''};
    editor.innerHTML = `<form id="scope-form">
      <div class="scope-head"><h2 id="scope-title">${entry?'Edit':'Create'} study scope</h2>
      <button type="button" class="icon-btn" data-action="cancel-scope" aria-label="Close dialog">${icon('x')}</button></div>
      <div class="scope-fields">
        <div class="scope-basics"><label>Scope name<input id="scope-name" required autofocus maxlength="60" placeholder="Mock Exam — Topics 1 &amp; 2" value="${escape(spec.name)}"></label>
          <div>Level${select('scopeLevel','Scope level',[['sl','SL'],['hl','HL']],spec.level)}</div></div>
        <div class="picker-heading"><strong>${escape(subject.shortName)} ${hasEra ? escape(e.title.toLowerCase()) : 'syllabus'}</strong>
          ${button('select-all','Select all','','btn link')}${button('clear-all','Clear all','','btn link')}</div>
        <div id="scope-tree"></div>
        <h3>Optional filters</h3><div id="scope-filters"></div>
        <div id="scope-error" role="alert"></div>
      </div>
      <div class="scope-foot"><output id="scope-count" aria-live="polite"></output>
        ${entry?button('trash-scope','Delete','','btn link danger',entry.id):''}
        ${button('cancel-scope','Cancel','','btn link')}
        <div class="scope-submit">
          <button class="btn" type="submit" value="copy">Save &amp; Copy Link</button>
          <button class="btn primary" type="submit" value="study">Save &amp; Study</button>
        </div>
      </div></form>`;
    // A saved empty list means all topics. Clear all in the live picker means none.
    drawPicker({...spec,subtopics:spec.subtopics?.length ? spec.subtopics : undefined});
    editor.showModal();
  }
  function drawPicker(spec) {
    const selected = spec.subtopics && new Set(spec.subtopics);
    const topics = subjects.topicsFor(subject,spec.level,false);
    const rows = list => join(list,topic=>
      `<div class="picker-topic"><div><input type="checkbox" class="parent-check" aria-label="All of ${escape(topic.name)}">
        <button type="button" data-action="expand-scope" aria-expanded="false">${topicLabel(topic)}${icon('down')}</button></div>
        <div class="picker-subs" hidden>${join(topic.subtopics,sub=>`<label><input type="checkbox" value="${escape(sub.code)}"
          ${!selected || selected.has(sub.code)?'checked':''}><span>${escape(sub.code)} ${escape(sub.name)} ${hlBadge(sub)}</span></label>`)}</div></div>`);
    $('#scope-tree').innerHTML = rows(topics);
    const opts = filterOptions(spec.level);
    if (subject.hasSyllabusToggle) {
      const e = eraConfig();
      opts.era = [['','All years'],[e.current,`${e.currentLabel} exams only`],[e.legacy,`${e.legacyLabel} exams only`]];
    }
    $('#scope-filters').innerHTML = join(Object.entries(opts),([key,options])=>
      select(key,filterLabels[key],options,spec[key] || '')) + sourceLabel;
    updatePicker();
    renderMath($('#scope-tree'));
  }
  function pickerSpec() {
    const spec = {name:$('#scope-name').value.trim(),subject:subject.id,sourceType:'past-paper',
      level:$('#scope-dialog [data-filter=scopeLevel]').value};
    for (const el of $$('#scope-filters select')) spec[el.dataset.filter]=el.value;
    const boxes = $$('.picker-subs input');
    const chosen = boxes.filter(el=>el.checked);
    if (chosen.length!==boxes.length) spec.subtopics = chosen.map(el=>el.value);
    return spec;
  }
  function updatePicker() {
    const section = $('#scope-filters [data-filter=section]');
    if (section) {
      section.disabled = sectionless([$('#scope-filters [data-filter=paper]').value]);
      if (section.disabled) section.value = '';
    }
    for (const el of $$('.picker-topic')) {
      const parent = el.querySelector('.parent-check');
      const n = el.querySelectorAll('.picker-subs input:checked').length;
      parent.checked = n===el.querySelectorAll('.picker-subs input').length;
      parent.indeterminate = n>0 && !parent.checked;
    }
    const spec = pickerSpec();
    const empty = spec.subtopics?.length===0;
    const normalized = codec.normalizeSpec(spec);
    const matches = empty ? [] : data.problems.filter(p=>eligible(p,spec.level)&&codec.matchesProblem(normalized,p));
    $('#scope-count').textContent = count(matches.length);
    $('#scope-error').textContent = empty?'Select at least one subtopic.':'';
    $$('#scope-form [type=submit]').forEach(btn=>btn.disabled=empty);
  }
  editor.addEventListener('submit',event=>{
    event.preventDefault();
    const spec = pickerSpec();
    if (!spec.name) {$('#scope-name').focus();$('#scope-error').textContent='Enter a scope name.';return;}
    if (spec.subtopics?.length===0) return;
    let token;
    try { token = codec.encode(spec); }
    catch {$('#scope-error').textContent='Shorten the name to fit in a share link.';return;}
    // Editing an automatic mock list makes it the student's own, so plan updates leave it alone.
    const mock = editing && mockKey(editing.id);
    const id = mock ? mockScopeId('own',mock.subjectId) : editing?.id || codec.createId();
    progress.setScope(id,token);
    if (mock?.mode==='auto') progress.deleteScope(editing.id);
    editor.close();
    updateProgress();
    if (event.submitter?.value==='copy') copyScope({spec,token});
    else notify('Study scope saved');
    navigateScope({spec,token});
  });
  let openedGroups = [];
  document.addEventListener('focusin',event=>closeMulti(event.target));
  document.addEventListener('click', event=>{
    if (!event.target.closest('.print-menu')) $('.print-menu')?.removeAttribute('open');
    closeMulti(event.target);
    const trigger = event.target.closest('.multi button');
    if (trigger) {
      const choices = trigger.nextElementSibling;
      if (!choices.hidden) return closeMulti();
      const rect = trigger.getBoundingClientRect();
      choices.classList.toggle('align-end',rect.left+rect.width/2 > innerWidth/2);
      choices.hidden = false;
      trigger.setAttribute('aria-expanded','true');
      return;
    }
    if (event.target === $('#viewer')) $('#viewer').close();
    const btn = event.target.closest('[data-action]');
    if (!btn) return;
    const {action,value:v} = btn.dataset;
    const article = btn.closest('article');
    const p = article && byId.get(article.dataset.id);
    const entry = v && savedScopes.find(x=>x.id===v);
    if (openPage && action.startsWith(openPage.name+'-')) {openPage.action?.(action.slice(openPage.name.length+1),v,btn);return;}
    switch(action) {
      case 'create-scope': openEditor(); break;
      case 'edit-scope': if (entry) openEditor(entry); break;
      case 'cancel-scope': editor.close(); break;
      case 'trash-scope': deleteScope(entry); break;
      case 'copy-scope': copyScope(v ? entry : activeScope); break;
      case 'keep-scope':
        progress.setScope(codec.createId(),activeScope.token);
        updateProgress();notify('Saved to my scopes');break;
      case 'expand-scope': {
        const panel = btn.parentElement.nextElementSibling;
        panel.hidden=!panel.hidden;
        btn.setAttribute('aria-expanded',!panel.hidden);
        break;
      }
      case 'select-all': case 'clear-all':
        $$('.picker-subs input').forEach(el=>el.checked=action==='select-all');
        updatePicker();break;
      case 'option': {
        const drawer = drawers.get(p.id) || {shown:0,answer:false};
        const first = !drawer.choice && !drawer.shown && !drawer.answer;
        drawer.choice = v;
        drawers.set(p.id,drawer);
        refreshChoices(article,p);
        // Only the first try counts, before any of the solution is open.
        if (first && p.correctOption && !review.isDisputed(p.id)) {
          recordResult(p,{rating:v===p.correctOption ? 3 : 1});
          const area = article.querySelector('.solution');
          if (area) {area.innerHTML = solution(p);renderMath(area);}
        }
        [...article.querySelectorAll('.options button')].find(el=>el.dataset.value===v)?.focus({preventScroll:true});
        break;
      }
      case 'result': {
        recordResult(p,{rating:+v});
        const row = article.querySelector('.result-row');
        if (row) row.outerHTML = resultRow(p);
        article.querySelector(`[data-action=result][data-value="${v}"]`)?.focus({preventScroll:true});
        break;
      }
      case 'mocks-subjects':
        if (mockDraft) mockDraft.step='subjects';
        else openMockDraft('subjects');
        renderMocks();top();break;
      case 'mocks-topics':
        if (!mockDraft.choices.size) {
          if (confirm('Remove all your '+mocks.name+' subjects?')) saveMocks();
          break;
        }
        mockDraft.step='topics';
        renderMocks();top();break;
      case 'mocks-edit': {
        openMockDraft('topics');
        renderMocks();
        const panel = $(`#mocks [data-subject="${v}"]`);
        panel.scrollIntoView({block:'start'});panel.focus({preventScroll:true});
        break;
      }
      case 'mocks-cancel': mockDraft=null; renderMocks(); top(); break;
      case 'mocks-save': saveMocks(); break;
      case 'mocks-sign-in': $('#account-button').click(); break;
      case 'flash-answer': case 'flash-show': case 'flash-rate': case 'flash-guess': case 'flash-next': case 'flash-more':
      case 'flash-options': case 'flash-all': case 'flash-mocks': case 'flash-none': case 'flash-retry':
        flashAction(action,v); break;
      case 'retry': route(); break;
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
      case 'era':
        if (!['all','current','legacy'].includes(v) || v === era) break;
        era = v;
        if (era === 'current') showRetired = false;
        try { localStorage.setItem('mathfolio.era', era); } catch {}
        filters.paper = []; filters.year = [];
        if (legacySyllabus.some(t => t.topic === filters.topic)) { filters.topic = 0; filters.sub = ''; expanded = 0; }
        switcher();
        refresh(); break;
      case 'toggle-retired':
        showRetired = !showRetired;
        if (!showRetired && legacySyllabus.some(t => t.topic === filters.topic)) {
          filters.topic = 0; filters.sub = ''; expanded = 0;
        }
        refresh(); break;
      case 'mode':
        if (!ready) break;
        mode = v; practice = null; page = 1; render(); top(); break;
      case 'scope': case 'browse': changeScope(v || 'full'); break;
      case 'reset': filters = defaults(); expanded = 0; refresh(); closeSidebar(); break;
      case 'topic':
        expanded = expanded===+v ? 0 : +v;
        Object.assign(filters,{topic:expanded,sub:'',archetype:''});
        refresh(); break;
      case 'sub':
        filters.sub = filters.sub === v ? '' : v;
        filters.archetype = '';
        refresh(); closeSidebar(); break;
      case 'page': page = +v; results(); top(); break;
      case 'saved':
        progress.set('saved',progressId(p),!flags.saved.has(p.id));
        updateProgress(); break;
      case 'done': case 'done-less': case 'done-reset': {
        const id = progressId(p), n = progress.times(id);
        if (action==='done-reset' && !confirm(`Reset this question from ${n} times done to zero?`)) break;
        const drawer = drawers.get(p.id) || {shown:0,answer:false};
        // After a tick by hand, rating the same attempt does not count it again.
        if (!drawer.rated) drawer.ticked = action==='done';
        drawers.set(p.id,drawer);
        progress.setTimes(id,action==='done' ? n+1 : action==='done-less' ? n-1 : 0);
        updateProgress(); break;
      }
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
        if (action==='answer') refreshChoices(article,p);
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
      case 'preset': {
        const preset = presets[+v];
        if (preset.entry && preset.entry.token!==activeScope?.token) {
          history.pushState(null,'',scopeLink(preset.entry));
          configure(data,preset.entry.spec.level,preset.entry,'mock');
        }
        startMock(preset);
        break;
      }
      case 'generate': {
        const paper = subject.papers.find(p=>p.code===custom.paper);
        startMock({title:'Custom '+course()+' Mock',target:custom.marks,minutes:minutesFor(custom.marks,paper),
          pool:problems.filter(p=>matchesScope(p) && matchesEra(p) && custom.topics.has(p.topic) && (!paper || p.paper===custom.paper))});
        break;
      }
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
    if ($('dialog[open]')) return;
    if (flashRun) {flashKey(e);return;}
    if (openPage && !$('#viewer').open) {openPage.key?.(e);return;}
    if (focusRun && !$('#viewer').open && !e.metaKey && !e.altKey && !e.ctrlKey) {
      if (e.key==='Escape') exitFocus();
      if (e.key==='ArrowRight') moveFocus(1);
      if (e.key==='ArrowLeft') moveFocus(-1);
      if (e.key.toLowerCase()==='s' && !e.repeat) $('article [data-action=next]')?.click();
      return;
    }
    if (e.key==='Escape' && !$('#backups')?.open) {
      closeMulti();
      closeSidebar();
      $('.print-menu')?.removeAttribute('open');
    }
  });
  document.addEventListener('change',({target:el})=>{
    if (el.id==='subject-switcher') {location.hash='#/'+el.value+'/'+level;return;}
    if (openPage && el.closest('#landing')) {openPage.change?.(el);return;}
    if (el.closest('#mocks')) {mocksChange(el);return;}
    if (el.closest('#flash')) {setFlashLevel(el.dataset.flashLevel,el.value);return;}
    if (el.closest('#flash-form')) {flashFormChange(el);return;}
    if (editor.contains(el)) {
      if (el.dataset.filter==='scopeLevel') drawPicker(pickerSpec());
      else {
        if (el.matches('.parent-check')) el.closest('.picker-topic').querySelectorAll('.picker-subs input').forEach(box=>box.checked=el.checked);
        updatePicker();
      }
      return;
    }
    if (el.matches('.builder input')) {
      if (el.checked) custom.topics.add(+el.value);
      else custom.topics.delete(+el.value);
    }
    if (el.matches('.filter-options input')) {
      const group = el.closest('.filter-options');
      const button = group.previousElementSibling;
      const key = button.dataset.filter;
      filters[key] = el.value ? [...group.querySelectorAll('input:checked')].map(box=>box.value).filter(Boolean) : [];
      syncMulti(button);
      const section = $('#filters [data-filter=section]');
      if (key==='paper' && section) syncMulti(section);
      page=1; results();
      return;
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
    if (openPage && el.closest('#landing')) {openPage.input?.(el);return;}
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
  // Mocks 2027: a guided way to create one ordinary, synced study scope per subject.
  // The scope ID records the subject and whether its topics follow the shared plan (auto) or are the student's own.
  const mocks = window.IBFOLIO_MOCKS;
  const mockSources = {
    class:['From class work','These match class tests and lessons since September.'],
    level:['Same class, other level','Based on the units covered in class, adjusted for this level.'],
    guess:['Best guess','Estimated from typical first-term teaching. Check it against what your teacher covered.']
  };
  const refreshedMocks = new Set();
  let mockDraft = null, mocksOpen = false;
  function mockKey(id) {
    const [prefix,mode,subjectId] = id.split('.');
    return prefix===mocks.id && ['auto','own'].includes(mode) && subjects.get(subjectId) ? {mode,subjectId} : null;
  }
  const mockScopeId = (mode,subjectId) => [mocks.id,mode,subjectId].join('.');
  const mockToken = (subjectId,l,subtopics) =>
    codec.encode({subject:subjectId,level:l,name:mocks.name,subtopics,sourceType:'past-paper'});
  const mockPlan = (subjectId,l) => mocks.plans[subjectId+'/'+l];
  const mockCodes = (subjectId,l) => subjects.topicsFor(subjects.get(subjectId),l).flatMap(t=>t.subtopics.map(x=>x.code));
  // Two devices can each save a different mode. The student's own choice wins.
  function mockEntries() {
    const found = new Map();
    for (const entry of savedScopes) {
      const key = mockKey(entry.id);
      if (key && key.subjectId===entry.spec.subject && (key.mode==='own' || !found.has(key.subjectId)))
        found.set(key.subjectId,{...entry,mode:key.mode});
    }
    return subjects.all().filter(s=>found.has(s.id)).map(s=>found.get(s.id));
  }
  // Corrections to a shared plan reach people who chose auto select. Once per page load, so that
  // an older open tab and a newer one cannot keep overwriting each other.
  function refreshMockPlans() {
    for (const [id,token] of Object.entries(progress.getScopes())) {
      if (mockKey(id)?.mode!=='auto' || refreshedMocks.has(id)) continue;
      refreshedMocks.add(id);
      const spec = codec.decode(token), plan = spec && mockPlan(spec.subject,spec.level);
      if (!plan) continue;
      const latest = mockToken(spec.subject,spec.level,plan.topics);
      if (latest!==token) progress.setScope(id,latest);
    }
  }
  function openMockDraft(step) {
    const choices = new Map(mockEntries().map(({mode,spec})=>[spec.subject,{level:spec.level,mode,
      picks:new Set(spec.subtopics.length ? spec.subtopics : mockCodes(spec.subject,spec.level))}]));
    mockDraft = {step,choices,store:progress,touched:false,hadMocks:choices.size>0};
  }
  function mockPicks(subjectId,l) {
    return new Set(mockPlan(subjectId,l)?.topics || []);
  }
  function setMockLevel(subjectId,l) {
    const {choices} = mockDraft;
    mockDraft.touched = true;
    if (!l) {choices.delete(subjectId);return;}
    // The IB allows one mathematics course, so choosing one clears the other.
    if (subjects.get(subjectId).groupNum===5) for (const id of [...choices.keys()])
      if (id!==subjectId && subjects.get(id).groupNum===5) choices.delete(id);
    const old = choices.get(subjectId);
    if (old?.level===l) return;
    const valid = new Set(mockCodes(subjectId,l));
    const kept = old?.mode==='own' ? [...old.picks].filter(code=>valid.has(code)) : [];
    choices.set(subjectId,{level:l,mode:kept.length || !mockPlan(subjectId,l) ? 'own' : 'auto',
      picks:kept.length ? new Set(kept) : mockPicks(subjectId,l)});
  }
  function saveMocks() {
    const {choices} = mockDraft, current = progress.getScopes();
    const wanted = new Map();
    for (const [subjectId,{level:l,mode,picks}] of choices) {
      const all = mockCodes(subjectId,l);
      const topics = mode==='auto' ? mockPlan(subjectId,l).topics : all.filter(code=>picks.has(code));
      // An empty list means the whole syllabus in a saved scope.
      wanted.set(mockScopeId(mode,subjectId),mockToken(subjectId,l,mode==='own' && topics.length===all.length ? [] : topics));
    }
    for (const [id,token] of wanted) if (current[id]!==token) progress.setScope(id,token);
    for (const id of Object.keys(current)) if (mockKey(id) && !wanted.has(id)) progress.deleteScope(id);
    mockDraft = null;
    updateProgress();
    renderMocks();
    top();
    notify(wanted.size ? mocks.name+' saved' : mocks.name+' cleared');
  }
  function topicNames(subjectId,l,codes) {
    const chosen = new Set(codes);
    return join(subjects.topicsFor(subjects.get(subjectId),l).map(t=>({...t,subtopics:t.subtopics.filter(x=>chosen.has(x.code))}))
      .filter(t=>t.subtopics.length),t=>`<li><b>${escape(t.name)}</b><ul>${join(t.subtopics,x=>
        `<li>${escape(x.code)} ${escape(x.name)} ${hlBadge(x)}</li>`)}</ul></li>`);
  }
  const sourcePill = source => `<span class="pill ${source==='guess'?'t3':'t4'}">${mockSources[source][0]}</span>`;
  const levelPill = l => `<span class="pill ${l==='hl'?'hl-badge':'pattern'}">${l.toUpperCase()}</span>`;
  function mockSubjectsStep() {
    const groups = new Map();
    for (const s of subjects.all()) groups.set(s.group,[...(groups.get(s.group)||[]),s]);
    const n = mockDraft.choices.size;
    return `<div class="mocks-head"><h1>Which subjects do you take?</h1>
      <p>Choose SL or HL for each one. You will pick the topics next.</p></div>
      ${join([...groups],([label,items])=>`<section class="subject-group"><h3>${escape(label)}</h3>
        <div class="panel mock-list">${join(items,s=>{
          const chosen = mockDraft.choices.get(s.id)?.level || '';
          return `<fieldset data-accent="${s.accent}"><legend class="sr-only">${escape(s.name)}</legend>
            <span class="subject-icon">${icon(s.icon)}</span>
            <div><strong>${escape(s.name)}</strong>${catalog[s.id].pastPaperCount ? '' : '<small>No questions in the app yet. You still get the topic list.</small>'}</div>
            <div class="segments">${join([['','No'],['sl','SL'],['hl','HL']],([v,text])=>
              `<label><input type="radio" name="mock-${s.id}" data-mock-level="${s.id}" value="${v}" ${chosen===v?'checked':''}><span>${text}</span></label>`)}</div></fieldset>`;
        })}</div></section>`)}
      <div class="mocks-foot"><span role="status" id="mock-count">${count(n,'subject')} selected</span>
        ${mockEntries().length ? button('mocks-cancel','Cancel','','btn link') : '<a class="btn link" href="#/">Cancel</a>'}
        <button type="button" class="btn primary" data-action="mocks-topics" ${n || mockEntries().length ? '' : 'disabled'}>${n || !mockEntries().length ? 'Next: topics' : 'Remove all'}</button></div>`;
  }
  function mockTopicPanel(s) {
    const {level:l,mode,picks} = mockDraft.choices.get(s.id);
    const plan = mockPlan(s.id,l);
    const option = (value,title,text) => `<label class="mock-mode"><input type="radio" name="mode-${s.id}" data-mock-mode="${s.id}" value="${value}" ${mode===value?'checked':''}>
      <span><strong>${title}</strong><small>${text}</small></span></label>`;
    const tree = () => join(subjects.topicsFor(s,l),topic=>{
      const chosen = topic.subtopics.filter(x=>picks.has(x.code)).length;
      return `<div class="picker-topic"><div><input type="checkbox" class="parent-check" aria-label="All of ${escape(topic.name)}">
        <button type="button" data-action="expand-scope" aria-expanded="${chosen>0}">${topicLabel(topic)}${icon('down')}</button></div>
        <div class="picker-subs" ${chosen?'':'hidden'}>${join(topic.subtopics,x=>`<label><input type="checkbox" data-mock-topic="${s.id}" value="${escape(x.code)}"
          ${picks.has(x.code)?'checked':''}><span>${escape(x.code)} ${escape(x.name)} ${hlBadge(x)}</span></label>`)}</div></div>`;
    });
    return `<section class="panel mock-topics" data-accent="${s.accent}" data-subject="${s.id}" tabindex="-1">
      <div class="mock-title"><h2>${escape(s.shortName)}</h2>${levelPill(l)}</div>
      <div role="radiogroup" aria-label="How to choose ${escape(s.shortName)} topics">
        ${plan ? option('auto','Auto select',`${count(plan.topics.length,'topic')} likely in the mocks`) : ''}
        ${option('own','Choose myself','Tick the topics you have studied')}</div>
      ${mode==='auto' ? `<div class="mock-plan">${sourcePill(plan.source)}<p>${mockSources[plan.source][1]} ${escape(plan.note||'')}</p>
        <details><summary>${icon('right')}See the ${plan.topics.length} topics</summary><ul class="mock-names">${topicNames(s.id,l,plan.topics)}</ul></details></div>` :
        `<div class="mock-tree">${tree()}</div><p class="mock-error" role="alert"></p>`}</section>`;
  }
  function mockTopicsStep() {
    return `<div class="mocks-head"><h1>What have you studied?</h1>
      <p>Use the suggested topics or choose your own for each subject. You can change them at any time.</p></div>
      <div class="mock-panels">${join(subjects.all().filter(s=>mockDraft.choices.has(s.id)),mockTopicPanel)}</div>
      <div class="mocks-foot">${button('mocks-subjects','Back','back','btn link')}
        ${button('mocks-save','Save my mocks','','btn primary')}</div>`;
  }
  function mockTimetable() {
    const levels = new Map(mockEntries().map(e=>[e.spec.subject,e.spec.level]));
    const days = new Map();
    for (const [date,start,subjectId,paper,hl,sl] of mocks.exams.rows) {
      const l = levels.get(subjectId), minutes = l==='hl' ? hl : l==='sl' ? sl : 0;
      if (!minutes) continue;
      const [h,m] = start.split(':').map(Number), end = h*60+m+minutes;
      const finish = String(Math.floor(end/60)).padStart(2,'0')+':'+String(end%60).padStart(2,'0');
      const s = subjects.get(subjectId);
      days.set(date,[...(days.get(date)||[]),`<li data-accent="${s.accent}"><time datetime="${date}T${start}">${start}–${finish}</time>
        <strong>${escape(s.shortName)} ${l.toUpperCase()}</strong><span>${escape(paper)} · ${minutes} min</span></li>`]);
    }
    if (!days.size) return '';
    // Dates are plain calendar days, so format them in UTC to keep them the same in every time zone.
    const dayName = date => new Intl.DateTimeFormat('en-GB',{weekday:'long',day:'numeric',month:'long',timeZone:'UTC'}).format(new Date(date+'T00:00:00Z'));
    return `<section class="panel mock-exams" aria-labelledby="mock-exams-title"><div class="mock-title"><h2 id="mock-exams-title">Your exams</h2>
      ${mocks.exams.draft ? '<span class="pill t3">Draft timetable</span>' : ''}</div>
      ${mocks.exams.draft ? '<p>Times can still change. Check them against the final timetable from your school.</p>' : ''}
      <div>${join([...days].sort(([a],[b])=>a.localeCompare(b)),([date,rows])=>`<section><h3>${dayName(date)}</h3><ul>${rows.join('')}</ul></section>`)}</div></section>`;
  }
  function mockOverview() {
    const signedIn = progress!==guestProgress;
    return `<div class="mocks-head"><h1>${escape(mocks.name)}</h1>
      <p>Your topics for the ${escape(mocks.when)} mocks, ready to practise with real past-paper questions.</p>
      ${button('mocks-subjects','Change subjects','edit')} <a class="btn" href="#/flash">${icon('bolt')}Flash questions</a></div>
      ${signedIn || checkingSession ? '' : `<div class="notice mock-guest">You are not signed in, so your mocks are saved only in this browser.
        ${$('#account-button') ? button('mocks-sign-in','Sign in to sync','','btn soft') : ''}</div>`}
      ${mockTimetable()}
      <div class="mock-panels">${join(mockEntries(),entry=>{
        const {spec,mode} = entry, s = subjects.get(spec.subject), plan = mockPlan(s.id,spec.level);
        const bank = banks.get(s.id);
        const live = bank && bank.problems.filter(p=>eligible(p,spec.level) && codec.matchesProblem(spec,p));
        const done = live && live.filter(p=>progress.has('done',progressId(p))).length;
        const codes = spec.subtopics.length ? spec.subtopics : mockCodes(s.id,spec.level);
        const stats = catalog[s.id], hasQuestions = spec.level==='hl' ? stats.pastPaperCount : stats.pastPaperSlCount;
        return `<section class="panel mock-topics" data-accent="${s.accent}" data-subject="${s.id}">
          <div class="mock-title"><h2>${escape(s.shortName)}</h2>${levelPill(spec.level)}
            ${mode==='auto' && plan ? sourcePill(plan.source) : '<span class="pill pattern">Chosen by you</span>'}</div>
          ${mode==='auto' && plan?.note ? `<p>${escape(plan.note)}</p>` : ''}
          <ul class="mock-names">${topicNames(s.id,spec.level,codes)}</ul>
          ${live?.length ? `<small>${done} of ${count(live.length)} completed</small><progress value="${done}" max="${live.length}"></progress>` : ''}
          ${hasQuestions && (!live || live.length) ? '' : '<small>No questions for these topics in the app yet. Use this list as a checklist.</small>'}
          <div class="mock-actions">${hasQuestions && (!live || live.length) ? `<a class="btn primary" href="${scopeLink(entry)}">Practise</a>` : ''}
            ${button('mocks-edit','Change topics','','btn',s.id)}</div></section>`;
      })}</div>`;
  }
  function renderMocks() {
    if (!mocksOpen) return;
    if (!mockDraft && !mockEntries().length) openMockDraft('subjects');
    const html = `<div id="mocks">${!mockDraft ? mockOverview() : mockDraft.step==='topics' ? mockTopicsStep() : mockSubjectsStep()}</div>`;
    $('#landing').innerHTML = html;
    updateMockTree();
    renderMath($('#landing'));
  }
  function updateMockTree() {
    for (const el of $$('#mocks .picker-topic')) {
      const parent = el.querySelector('.parent-check'), boxes = [...el.querySelectorAll('.picker-subs input')];
      const n = boxes.filter(box=>box.checked).length;
      parent.checked = n===boxes.length;
      parent.indeterminate = n>0 && !parent.checked;
    }
    if (mockDraft?.step!=='topics') return;
    let missing = false;
    for (const el of $$('#mocks .mock-topics')) {
      const choice = mockDraft.choices.get(el.dataset.subject);
      const empty = choice.mode==='own' && !choice.picks.size;
      if (choice.mode==='own') el.querySelector('.mock-error').textContent = empty ? 'Select at least one topic.' : '';
      missing ||= empty;
    }
    $('#mocks [data-action=mocks-save]').disabled = missing;
  }
  function mocksChange(el) {
    const {mockLevel,mockMode,mockTopic} = el.dataset;
    if (mockLevel) {
      setMockLevel(mockLevel,el.value);
      renderMocks();
      $(`#mocks [data-mock-level="${mockLevel}"][value="${el.value}"]`).focus({preventScroll:true});
      return;
    }
    mockDraft.touched = true;
    if (mockMode) {
      mockDraft.choices.get(mockMode).mode = el.value;
      renderMocks();
      $(`#mocks [data-mock-mode="${mockMode}"][value="${el.value}"]`).focus({preventScroll:true});
      return;
    }
    const boxes = el.matches('.parent-check') ? [...el.closest('.picker-topic').querySelectorAll('.picker-subs input')] : mockTopic ? [el] : [];
    for (const box of boxes) {
      box.checked = el.checked;
      const {picks} = mockDraft.choices.get(box.dataset.mockTopic);
      if (el.checked) picks.add(box.value);
      else picks.delete(box.value);
    }
    updateMockTree();
  }
  // Signing in or another device can change the saved mocks while this page is open.
  function mocksProgressChanged() {
    if (!mocksOpen) return;
    const existing = mockEntries().length;
    // Keep an open form unless it would overwrite mocks that this account or device already has.
    if (mockDraft && (mockDraft.touched ? mockDraft.store===progress || !existing : !existing)) {
      mockDraft.store = progress;
      return;
    }
    if (mockDraft && mockDraft.store===progress && mockDraft.hadMocks) return;
    mockDraft = null;
    renderMocks();
  }
  function mocksPage() {
    document.title = mocks.name+' · IBfolio';
    mockDraft = null;
    mocksOpen = true;
    renderMocks();
  }
  function renderMocksCard() {
    const el = $('#mocks-card');
    if (!el) return;
    const entries = mockEntries();
    const inviting = new Date() < new Date(mocks.inviteUntil+'T00:00:00');
    el.innerHTML = entries.length ? `<div class="panel mocks-card"><div><h2>${escape(mocks.name)}</h2>
        <p>Practise the topics you need for the ${escape(mocks.when)} mocks.</p></div>
        <div class="mock-links">${join(entries,e=>`<a class="btn soft" data-accent="${subjects.get(e.spec.subject).accent}" href="${scopeLink(e)}">${escape(subjects.get(e.spec.subject).shortName)} ${e.spec.level.toUpperCase()}</a>`)}
        <a class="btn" href="#/mocks-2027">View all</a></div></div>` :
      inviting ? `<div class="panel mocks-card"><div><span class="pill t1">New</span><h2>${escape(mocks.name)}</h2>
        <p>Tell us which subjects you take and get the topics to study for the ${escape(mocks.when)} mocks.</p></div>
        <a class="btn primary" href="#/mocks-2027">Choose my subjects ${icon('right')}</a></div>` : '';
  }

  // Flash questions: one short question at a time, scheduled by flash.js.
  // Topic, difficulty and level choices stay in this browser. Answers sync with the account.
  const flashBanks = new Map(), flashLevels = {1:'Easy',2:'Medium',3:'Hard'};
  let flashRun = null;
  const flashLink = (subjectId,l) => `#/flash/${subjectId}/${l}`;
  function flashSettings() {
    try {
      const saved = JSON.parse(localStorage.getItem('mathfolio.flash'));
      if (saved && typeof saved==='object' && !Array.isArray(saved)) return {levels:{},courses:{},...saved};
    } catch {}
    return {levels:{},courses:{}};
  }
  function saveFlashSettings(change) {
    const settings = flashSettings();
    change(settings);
    try { localStorage.setItem('mathfolio.flash',JSON.stringify(settings)); } catch {}
  }
  function flashChoice(subjectId,l) {
    const {topics,difficulty} = flashSettings().courses[subjectId+'/'+l] || {};
    const levels = Array.isArray(difficulty) ? difficulty.filter(d=>flashLevels[d]) : [];
    // No list means every subtopic, including ones added later.
    return {topics:Array.isArray(topics) && topics.length ? topics : null,difficulty:levels.length ? levels : [1,2,3]};
  }
  function flashLevel(subjectId) {
    const chosen = flashSettings().levels[subjectId] || mockEntries().find(e=>e.spec.subject===subjectId)?.spec.level;
    if (chosen) return chosen==='hl' ? 'hl' : 'sl';
    const [id,l] = (progress.lastCourse() || '').split('/');
    return id===subjectId && l==='hl' ? 'hl' : 'sl';
  }
  function setFlashLevel(subjectId,l) {
    saveFlashSettings(s=>{s.levels[subjectId]=l;});
    renderFlashHome();
    $(`#flash [data-flash-level="${subjectId}"][value="${l}"]`)?.focus({preventScroll:true});
  }
  async function loadFlash(subjectId) {
    if (!flashBanks.has(subjectId)) {
      const response = await fetch(`data/flash/${subjectId}.json`);
      if (!response.ok) throw Error('Missing flash questions');
      const {topics} = await response.json();
      flashBanks.set(subjectId,Object.entries(topics).flatMap(([code,cards])=>cards.map(c=>({...c,code,id:code+'#'+c.n}))));
    }
    return flashBanks.get(subjectId);
  }
  // Every question for this course, before the student's own topic and difficulty choices.
  function flashCourse(subjectId,l) {
    const codes = new Set(mockCodes(subjectId,l));
    return (flashBanks.get(subjectId) || []).filter(c=>codes.has(c.code) && (l==='hl' || c.l==='SL'));
  }
  function flashCards(subjectId,l) {
    const {topics,difficulty} = flashChoice(subjectId,l);
    const course = flashCourse(subjectId,l), codes = topics && new Set(topics);
    return course.filter(c=>(!codes || codes.has(c.code)) && difficulty.includes(c.d));
  }
  function flashStates(subjectId) {
    const states = new Map(), saved = progress.getFlash();
    for (const code of new Set((flashBanks.get(subjectId) || []).map(c=>c.code)))
      for (const [n,state] of flash.unpack(saved[flash.key(subjectId,code)])) states.set(code+'#'+n,state);
    return states;
  }
  function mockTopics(subjectId,l) {
    const own = mockEntries().find(e=>e.spec.subject===subjectId && e.spec.level===l);
    return own ? (own.spec.subtopics.length ? own.spec.subtopics : mockCodes(subjectId,l)) : mockPlan(subjectId,l)?.topics || [];
  }
  function flashExam(subjectId,l,code) {
    if (!mockTopics(subjectId,l).includes(code)) return 0;
    const row = mocks.exams.rows.find(([,,id,,hl,sl])=>id===subjectId && (l==='hl' ? hl : sl));
    return row ? new Date(row[0]+'T'+row[1]).getTime() : 0;
  }
  function flashSummary(subjectId,l) {
    const {topics,difficulty} = flashChoice(subjectId,l);
    return [topics ? count(topics.length,'topic') : 'All topics',
      difficulty.length===3 ? 'all difficulties' : difficulty.map(d=>flashLevels[d].toLowerCase()).join(' and ')].join(', ');
  }
  function flashWhen(time) {
    const days = flash.daysBetween(Date.now(),time);
    if (days<=0) return 'in a few minutes';
    return days===1 ? 'tomorrow' : `in ${days} days`;
  }

  async function flashPage(subjectId,l,version) {
    document.body.classList.add('home');
    const s = flash.subjects.includes(subjectId) && subjects.get(subjectId);
    if (!s) {
      document.title = 'Flash questions · IBfolio';
      if (location.hash!=='#/flash') history.replaceState(null,'','#/flash');
      renderFlashHome();
      await Promise.allSettled(flash.subjects.map(loadFlash));
      if (version===routeVersion) renderFlashHome();
      return;
    }
    l = l==='hl' ? 'hl' : 'sl';
    if (location.hash!==flashLink(s.id,l)) history.replaceState(null,'',flashLink(s.id,l));
    document.title = `${s.shortName} flash questions · IBfolio`;
    document.documentElement.dataset.accent = s.accent;
    document.body.classList.add('flashing');
    $('#landing').innerHTML = `<p role="status">Loading ${escape(s.shortName)}…</p>`;
    try { await loadFlash(s.id); }
    catch {
      if (version===routeVersion) $('#landing').innerHTML = `<div class="notice">Could not load the questions. Check your connection. ${button('flash-retry','Try again','reset')} <a href="#/flash">All subjects</a></div>`;
      return;
    }
    if (version!==routeVersion) return;
    flashRun = {subject:s,level:l,recent:[],sinceNew:0,extra:false,card:null,phase:''};
    nextFlash();
  }
  function renderFlashHome() {
    if (!$('#landing')) return;
    $('#landing').innerHTML = `<div id="flash"><div class="mocks-head"><h1>Flash questions</h1>
      <p>Short questions for a spare minute, with no pen, paper or calculator. The ones you miss come back soon. The ones you know come back days later.</p></div>
      <div class="flash-subjects">${join(flash.subjects,id=>{
        const s = subjects.get(id), l = flashLevel(id), ready = flashBanks.has(id);
        const cards = flashCards(id,l), n = flash.counts(cards,flashStates(id),Date.now());
        return `<section class="panel" data-accent="${s.accent}" data-subject="${id}">
          <div class="flash-subject"><span class="subject-icon">${icon(s.icon)}</span><h2>${escape(s.shortName)}</h2>
            <div class="segments" role="radiogroup" aria-label="${escape(s.shortName)} level">${join(['sl','hl'],v=>
              `<label><input type="radio" name="flash-${id}" data-flash-level="${id}" value="${v}" ${l===v?'checked':''}><span>${v.toUpperCase()}</span></label>`)}</div></div>
          <p>${ready ? `<strong>${n.due} to review</strong>, ${n.fresh} new` : 'Loading…'}</p>
          <progress value="${n.seen}" max="${cards.length||1}" aria-label="Questions seen"></progress>
          <small>${ready ? `${n.seen} of ${count(cards.length)} seen. ${flashSummary(id,l)}.` : '&nbsp;'}</small>
          <div class="mock-actions"><a class="btn primary" href="${flashLink(id,l)}">${n.seen ? 'Continue' : 'Start'}</a>
            ${ready ? button('flash-options','Topics and difficulty','sliders','btn',id) : ''}</div></section>`;
      })}</div>
      <p class="flash-note">These cover the topics in the ${escape(mocks.name)} lists for these subjects. More subjects and topics will be added later.</p></div>`;
  }
  function renderFlashCard() {
    const el = $('#flash-card');
    if (el) el.innerHTML = `<div class="panel mocks-card"><div><span class="pill t1">New</span><h2>Flash questions</h2>
      <p>Quick questions for your phone when you have a spare minute. No pen or paper.</p></div>
      <a class="btn primary" href="#/flash">Start ${icon('right')}</a></div>`;
  }

  function nextFlash() {
    const run = flashRun, now = Date.now();
    run.cards = flashCards(run.subject.id,run.level);
    const states = flashStates(run.subject.id);
    run.card = flash.pick(run.cards,states,{now,...run});
    run.phase = run.card ? 'ask' : 'finished';
    run.picked = run.rated = null;
    if (run.card) {
      run.before = states.get(run.card.id);
      run.sinceNew = run.before ? run.sinceNew+1 : 0;
      run.recent = [...run.recent,run.card].slice(-5);
      const options = run.card.o || [];
      run.options = options.length===2 ? ['True','False'] : options.map(text=>({text,at:Math.random()})).sort((a,b)=>a.at-b.at).map(x=>x.text);
    }
    renderFlash();
    top();
    $('#flash-question')?.focus({preventScroll:true});
  }
  // now is a minute later when a rating is corrected, so the correction wins when devices are merged.
  function rateFlash(rating,now=Date.now()) {
    const {subject:s,level:l,card,before} = flashRun;
    flashRun.rated = {rating,now,...flash.review(before,rating,card.n,now,flashExam(s.id,l,card.code))};
    progress.setFlash(flash.key(s.id,card.code),flash.pack(card.n,flashRun.rated));
    $('#progress-warning').textContent = progress.notice();
  }
  function flashAction(action,v) {
    const run = flashRun;
    if (action==='flash-retry') {route();return;}
    if (action==='flash-options') {openFlashOptions(v);return;}
    if (['flash-all','flash-mocks','flash-none'].includes(action)) {
      const {id,l} = $('#flash-form').dataset;
      const codes = new Set(action==='flash-mocks' ? mockTopics(id,l) : []);
      $$('#flash-form .picker-subs input').forEach(box=>{box.checked = action==='flash-all' || codes.has(box.value);});
      updateFlashForm();
      return;
    }
    if (!run) return;
    if (action==='flash-more') {run.extra=true;nextFlash();return;}
    if (action==='flash-answer' && run.phase==='ask') {
      run.picked = v;
      run.phase = 'done';
      rateFlash(v===run.card.o[0] ? 3 : 1);
    } else if (action==='flash-show' && run.phase==='ask') run.phase = 'shown';
    else if (action==='flash-rate' && run.phase==='shown') {rateFlash(+v);nextFlash();return;}
    else if (action==='flash-guess' && run.phase==='done') {rateFlash(2,run.rated.now+60000);nextFlash();return;}
    else if (action==='flash-next' && run.phase==='done') {nextFlash();return;}
    else return;
    renderFlash();
    $('.flash-actions .primary')?.focus({preventScroll:true});
    $('.flash-answer')?.scrollIntoView({block:'nearest'});
  }
  function flashKey(e) {
    if (e.metaKey || e.altKey || e.ctrlKey || e.repeat) return;
    const number = /^[1-4]$/.test(e.key) && $$('#flash-card-view [data-key]')[e.key-1];
    // Enter and Space already press a focused button.
    const go = ['Enter',' '].includes(e.key) && !e.target.closest('button,a') && $('.flash-actions .primary');
    if (!number && !go) return;
    e.preventDefault();
    (number || go).click();
  }
  // Keep a full stop or comma on the same line as the short formula before it.
  const flashText = text => inline(text).replace(/(\$(?:\\.|[^$\\]){1,24}\$)([.,;:?!)]+)/g,'<span class="flash-keep">$1$2</span>');
  function renderFlash() {
    const {subject:s,level:l,card,phase,options,picked,rated,cards} = flashRun;
    const states = flashStates(s.id), n = flash.counts(cards,states,Date.now());
    const head = `<div class="flash-head"><a class="icon-btn" href="#/flash" aria-label="Stop and see all subjects" title="Stop">${icon('x')}</a>
      <div><strong>${escape(s.shortName)} ${l.toUpperCase()}</strong><small>${n.due} to review, ${n.fresh} new, ${n.today} done today</small></div>
      <button type="button" class="icon-btn" data-action="flash-options" data-value="${s.id}" aria-label="Topics and difficulty" title="Topics and difficulty">${icon('sliders')}</button></div>`;
    let body;
    if (phase==='finished') {
      body = `<div class="flash-body flash-finished"><h1 id="flash-question" tabindex="-1">${cards.length ? 'You’re up to date' : 'No questions here yet'}</h1>
        <p>${cards.length ? `You have answered all ${count(cards.length)} you chose. The next one is due ${flashWhen(n.next)}.` : 'Choose more topics or another difficulty.'}</p></div>
        <div class="flash-actions">${cards.length ? button('flash-more','Keep practising','','btn primary') : ''}
          ${button('flash-options','Topics and difficulty','','btn'+(cards.length ? '' : ' primary'),s.id)}</div>`;
    } else {
      const name = subjects.topicsFor(s,l).flatMap(t=>t.subtopics).find(x=>x.code===card.code)?.name || card.code;
      const right = phase==='done' && picked===card.o[0];
      const known = phase!=='ask';
      body = `<div class="flash-body"><div class="tags"><span class="pill t1">${escape(name)}</span><span class="pill pattern">${flashLevels[card.d]}</span>${card.l==='HL' ? '<span class="pill hl-badge">HL</span>' : ''}</div>
        <h1 id="flash-question" tabindex="-1">${flashText(card.q)}</h1>
        ${known ? `<div class="flash-answer" role="status">${phase==='done' ? `<strong class="${right?'right':'missed'}">${right ? 'Correct' : 'Not quite'}</strong>` : `<div class="flash-model">${flashText(card.a)}</div>`}
          <p>${flashText(card.e)}</p>${phase==='done' ? `<small>${rated.rating===1 ? 'You will see this again in a few minutes.' : `Back ${flashWhen(rated.due)}.`}</small>` : ''}</div>` : ''}</div>
        ${card.t==='choice' ? `<div class="options flash-options">${join(options,o=>{
            const cls = !known ? '' : o===card.o[0] ? 'correct' : o===picked ? 'wrong' : 'other';
            return `<button type="button" data-key data-action="flash-answer" data-value="${escape(o)}" class="${cls}" ${known?'disabled':''}><span>${inline(o)}</span>${cls==='correct'?icon('done'):cls==='wrong'?icon('x'):''}</button>`;
          })}</div>` : ''}
        <div class="flash-actions">${phase==='ask' && card.t==='recall' ? `<p>Think of the answer, then check it.</p>${button('flash-show','Show answer','','btn primary')}` : ''}
          ${phase==='shown' ? `<div class="flash-rate">${join([[1,'Missed it'],[2,'Nearly'],[3,'Knew it']],([v,text])=>
            `<button type="button" class="btn${v===3?' primary':''}" data-key data-action="flash-rate" data-value="${v}">${text}</button>`)}</div>` : ''}
          ${phase==='done' ? `<div class="flash-rate">${right ? button('flash-guess','I guessed','','btn') : ''}${button('flash-next','Next','','btn primary')}</div>` : ''}</div>`;
    }
    $('#landing').innerHTML = `<div id="flash-card-view">${head}${body}</div>`;
    renderMath($('#landing'));
  }
  // Signing in or another device can change the schedule. Never swap the question being answered.
  function flashProgressChanged() {
    if ($('#flash')) renderFlashHome();
    else if (flashRun?.phase==='finished' && !$('#flash-dialog').open) nextFlash();
  }

  const flashDialog = $('#flash-dialog');
  function openFlashOptions(subjectId) {
    const s = subjects.get(subjectId), l = flashRun?.level || flashLevel(subjectId);
    const course = flashCourse(subjectId,l), {topics,difficulty} = flashChoice(subjectId,l);
    const numbers = new Map();
    for (const c of course) numbers.set(c.code,(numbers.get(c.code)||0)+1);
    const exam = mockTopics(subjectId,l);
    const partOfMocks = [...numbers.keys()].filter(code=>exam.includes(code)).length;
    const about = {1:'Core facts',2:'Connecting ideas',3:'Deeper theory and tougher reasoning'};
    flashDialog.innerHTML = `<form id="flash-form" method="dialog" data-id="${subjectId}" data-l="${l}">
      <div class="scope-head"><h2 id="flash-title">${escape(s.shortName)} ${l.toUpperCase()}</h2>
        <button type="submit" class="icon-btn" value="cancel" formnovalidate aria-label="Close dialog">${icon('x')}</button></div>
      <div class="scope-fields"><fieldset class="flash-difficulty"><legend>Difficulty</legend>${join([1,2,3],d=>
        `<label class="mock-mode"><input type="checkbox" name="difficulty" value="${d}" ${difficulty.includes(d)?'checked':''}><span><strong>${flashLevels[d]}</strong><small>${about[d]}</small></span></label>`)}</fieldset>
        <div class="picker-heading"><strong>Topics</strong>${button('flash-all','Select all','','btn link')}
          ${partOfMocks && partOfMocks<numbers.size ? button('flash-mocks','Only my mocks','','btn link') : ''}${button('flash-none','Clear all','','btn link')}</div>
        <div class="mock-tree">${join(subjects.topicsFor(s,l).map(t=>({...t,subtopics:t.subtopics.filter(x=>numbers.has(x.code))})).filter(t=>t.subtopics.length),topic=>
          `<div class="picker-topic"><div><input type="checkbox" class="parent-check" aria-label="All of ${escape(topic.name)}">
            <button type="button" data-action="expand-scope" aria-expanded="true">${topicLabel(topic)}${icon('down')}</button></div>
            <div class="picker-subs">${join(topic.subtopics,x=>`<label><input type="checkbox" value="${escape(x.code)}" ${!topics || topics.includes(x.code)?'checked':''}>
              <span>${escape(x.code)} ${escape(x.name)} ${hlBadge(x)}</span></label>`)}</div></div>`)}</div></div>
      <div class="scope-foot"><output id="flash-count" aria-live="polite"></output><button type="submit" class="btn primary" value="save">Save</button></div></form>`;
    updateFlashForm();
    flashDialog.showModal();
  }
  function flashFormPicks() {
    const boxes = $$('#flash-form .picker-subs input'), chosen = boxes.filter(box=>box.checked).map(box=>box.value);
    return {topics:chosen.length===boxes.length ? null : chosen,difficulty:$$('#flash-form [name=difficulty]:checked').map(box=>+box.value)};
  }
  function flashFormChange(el) {
    if (el.matches('.parent-check')) el.closest('.picker-topic').querySelectorAll('.picker-subs input').forEach(box=>{box.checked=el.checked;});
    updateFlashForm();
  }
  function updateFlashForm() {
    for (const el of $$('#flash-form .picker-topic')) {
      const boxes = [...el.querySelectorAll('.picker-subs input')], n = boxes.filter(box=>box.checked).length;
      const parent = el.querySelector('.parent-check');
      parent.checked = n===boxes.length;
      parent.indeterminate = n>0 && !parent.checked;
    }
    const {id,l} = $('#flash-form').dataset, {topics,difficulty} = flashFormPicks();
    const n = flashCourse(id,l).filter(c=>(!topics || topics.includes(c.code)) && difficulty.includes(c.d)).length;
    $('#flash-count').textContent = n ? count(n) : 'Choose a topic and a difficulty';
    $('#flash-form [value=save]').disabled = !n;
  }
  // Focus would return to the options button, where Enter reopens the dialog instead of showing the answer.
  flashDialog.addEventListener('close',()=>$('#flash-card-view #flash-question')?.focus({preventScroll:true}));
  flashDialog.addEventListener('submit',event=>{
    if (event.submitter?.value!=='save') return;
    const {id,l} = $('#flash-form').dataset, picks = flashFormPicks();
    saveFlashSettings(s=>{s.courses[id+'/'+l]=picks;});
    if ($('#flash')) renderFlashHome();
    else if (flashRun) {
      const allowed = flashCards(id,l);
      // Stay on the current question if it still belongs to the new choice.
      if (flashRun.phase==='finished' || !allowed.some(c=>c.id===flashRun.card.id)) {flashRun.extra=false;nextFlash();}
      else {flashRun.cards=allowed;renderFlash();}
    }
  });

  // A ruled surface between two turning pages, drawn without an image request.
  function folioArt() {
    const lines = Array.from({length:51},(_,i)=>{
      const u=i/50;
      return `<path d="M${24+167*u} ${324-149*u}
        C${200+56*u} ${292-340*u} ${208+137*u} ${-197+641*u} ${363+87*u} ${126+47*u}
        S${481+97*u} ${330-434*u} 678 ${5+221*u}" opacity="${.36+u*.62}"/>`;
    });
    return `<svg viewBox="0 0 620 310" class="folio-art" aria-hidden="true" preserveAspectRatio="xMidYMid slice">
      <defs><pattern id="points" width="31" height="31" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r="1" fill="white" opacity=".34"/></pattern></defs>
      <rect width="620" height="310" fill="url(#points)"/>
      <defs><linearGradient id="folio-wave" gradientUnits="userSpaceOnUse" x1="180" x2="585">
        <stop stop-color="var(--highlight)"/><stop offset="1" stop-color="var(--wave-end,var(--highlight))"/>
      </linearGradient></defs>
      <g fill="none" stroke="url(#folio-wave)" stroke-width="1.15">${lines.join('')}</g>
      <path d="M363 0v310M54 126h566" stroke="white" stroke-dasharray="3 6" opacity=".55"/>
      <circle cx="363" cy="126" r="9" stroke="var(--lime)" fill="var(--hero)"/><circle cx="363" cy="126" r="4" fill="var(--lime)"/>
    </svg>`;
  }
  function updateFeatured() {
    const hero = $('.home-hero');
    if (!hero) return;
    const [id,l] = (pendingCourse || progress.lastCourse() || '').split('/');
    const s = subjects.get(id) || subjects.get('math-aa');
    const courseLevel = s.id===id && l==='hl' ? 'hl' : 'sl';
    const key = s.id+'/'+courseLevel;
    if (hero.dataset.course===key) return;
    const stats = catalog[s.id];
    const live = courseLevel==='hl' ? stats.pastPaperCount : stats.pastPaperSlCount;
    hero.dataset.course=key;
    hero.dataset.accent=s.accent;
    hero.dataset.level=courseLevel;
    hero.innerHTML = `${courseArt(s,true)}
      <div><h1>IB Diploma practice</h1>
      <p>Practise with real IB past papers. Plan your revision across ${subjects.all().length} subjects at SL and HL.</p>
      <a class="btn" href="#/${key}">Open ${escape(s.shortName)} ${courseLevel.toUpperCase()} ${icon('right')}</a>
      <span>${live ? count(live)+' live' : 'Syllabus ready'}</span></div>`;
  }
  function renderTodayCard() {
    const el = $('#today-card');
    if (el) pages.today?.card?.(el);
  }
  function landing() {
    document.title = 'IBfolio · IB Diploma practice';
    $('#landing').innerHTML = `<section class="home-hero"></section>
      <section id="today-card"></section>
      <section id="mocks-card"></section>
      <section id="flash-card"></section>
      <section id="my-scopes"></section>
      <div class="catalog-title"><h2>Subjects</h2><label class="search">${icon('search')}<input type="search" id="subject-search" placeholder="Find a subject…" aria-label="Find a subject"></label></div>
      <div id="catalog"></div>`;
    $('#subject-search').oninput = renderCatalog;
    updateFeatured();
    renderTodayCard();
    renderMocksCard();
    renderFlashCard();
    renderCatalog();
  }
  function renderCatalog() {
    if (!$('#catalog')) return;
    const query = $('#subject-search').value.toLowerCase().trim();
    const groups = new Map();
    // An exact course code takes priority over substrings such as the "ess" in Business.
    const exact = subjects.all().find(s=>s.code.toLowerCase()===query);
    for (const s of exact ? [exact] : subjects.all()) {
      const primary = [s.name,s.shortName,s.code,s.group,s.id].join(' ').toLowerCase().includes(query);
      const group = primary ? s.group : s.alsoIn;
      if (!primary && !group?.toLowerCase().includes(query)) continue;
      if (!groups.has(group)) groups.set(group,[]);
      groups.get(group).push(s);
    }
    const ownScopes = savedScopes.filter(x=>!mockKey(x.id));
    $('#my-scopes').innerHTML = ownScopes.length ? `<h2>My study scopes</h2>
      <div class="saved-grid">${join(ownScopes,entry=>{
        const {id,spec} = entry;
        const s = subjects.get(spec.subject);
        return `<div class="panel saved-tile" data-accent="${s.accent}"><div><span class="pill t1">${escape(s.shortName)}</span> <span class="pill ${spec.level==='hl'?'hl-badge':'pattern'}">${spec.level.toUpperCase()}</span></div>
          <h3>${escape(spec.name)}</h3><p>${escape(codec.summarize(spec))}</p>
          <div><a class="btn soft" href="${scopeLink(entry)}">Open</a>${button('copy-scope','Copy share link','copy','btn link',id)}</div></div>`;
      })}</div>` : '';
    $('#catalog').innerHTML = join([...groups],([label,items])=>`<section class="subject-group">
      <h3>${escape(label)}</h3><div class="subject-grid">${join(items,subjectCard)}</div></section>`) ||
      '<p role="status">No subjects found. Try a subject name or group number.</p>';
  }
  function subjectCard(s) {
    const {pastPaperSlCount:slCount,pastPaperCount:totalProblems} = catalog[s.id];
    const hlOnlyCount = totalProblems - slCount;
    const status = totalProblems ? [slCount && slCount+' SL',hlOnlyCount && hlOnlyCount+' HL'].filter(Boolean).join(' + ')+' questions' : 'Skeleton ready · Awaiting batches';
    const tagline = s.tagline.replace('(Topics','(Pre-2025 Topics');
    // Before the first visit only the catalog is loaded. Legacy Math AA IDs are unprefixed.
    const loaded = banks.get(s.id);
    let done = 0;
    if (totalProblems && progress.size('done')) {
      done = loaded ? loaded.problems.filter(p=>progress.has('done',progressId(p))).length :
        progress.backup().done.filter(id=>s.id==='math-aa' ? /^(?:\d{4}-|math-aa-)/i.test(id) :
          id.startsWith(({physics:'phys',chemistry:'chem',biology:'bio',economics:'econ','business-management':'bm'}[s.id]||s.id)+'-')).length;
    }
    return `<section class="panel subject-card" data-subject="${s.id}" data-accent="${s.accent}">
      <div class="subject-top"><span class="subject-icon">${icon(s.icon)}</span><span class="availability ${totalProblems?'live':''}">${status}</span></div>
      <h4>${escape(s.name)}</h4><p>${escape(tagline)}</p>
      <div class="papers">${join(s.papers,p=>`<span class="pill pattern" title="${escape(p.label)}">${escape(p.shortLabel)}${p.hlOnly?' · HL':''}</span>`)}</div>
      ${done?`<small>${Math.min(done,totalProblems)} of ${totalProblems} completed</small><progress value="${done}" max="${totalProblems}"></progress>`:''}
      <div class="launch"><a class="btn ${slCount?'primary':'soft'}" href="#/${s.id}/sl">Open SL</a><a class="btn" href="#/${s.id}/hl">Open HL</a></div></section>`;
  }

  const banks = new Map(), pendingBanks = new Map();
  function loadScript(path) {
    return new Promise((resolve,reject)=>{
      const script = document.createElement('script');
      script.src = path;
      script.onload = resolve;
      script.onerror = ()=>{script.remove();reject(Error('Missing '+path));};
      document.head.append(script);
    });
  }
  async function loadBank(s) {
    const bundles = window.IBFOLIO_BUNDLES;
    const current = ()=>bundles[s.id] || (s.id==='math-aa' && window.IB_MATH_PLATFORM_DATA);
    let raw = current();
    if (!raw) {
      for (const path of [s.bundlePath,s.legacyBundlePath].filter(Boolean)) {
        try {await loadScript(path);} catch {continue;}
        raw=current();
        if (raw) break;
      }
    }
    if (!raw) {
      const response = await fetch(s.legacyJsonPath || s.jsonPath);
      if (!response.ok) throw Error('Missing dataset');
      raw = await response.json();
    }
    if (Array.isArray(raw)) raw={problems:raw};
    const bank = {meta:raw.meta, problems:raw.problems.filter(p=>p.sourceType==='past-paper').map(p=>{
      const parts = p.parts || [];
      return {...p,parts,steps:p.steps||[],section:p.section||'',level:p.level==='HL'?'HL':'SL',
        archetype:p.archetype || p.subtopicName || p.subtopic || 'Other',
        search:[p.id,p.source,p.topicName,p.subtopic,p.subtopicName,p.legacySubtopic,p.legacyArchetype,
          ...(p.secondarySubtopics||[]),p.archetype,p.statementLatex,p.questionType,
          ...parts.map(part=>part.promptLatex),...(p.options||[]).map(o=>o.textLatex??o)].join(' ').toLowerCase()};
    })};
    banks.set(s.id,bank);
    return bank;
  }
  async function bankFor(s) {
    if (!banks.has(s.id) && !pendingBanks.has(s.id)) pendingBanks.set(s.id,loadBank(s).finally(()=>pendingBanks.delete(s.id)));
    return banks.get(s.id) || pendingBanks.get(s.id);
  }
  function configure(bank,l,entry,initialMode='bank') {
    data=bank;
    level=l;
    document.documentElement.dataset.level=level;
    problems=data.problems.filter(p=>eligible(p,level));
    byId=new Map(problems.map(p=>[p.id,p]));
    syllabus=subjects.topicsFor(subject,level,false);
    legacySyllabus=subjects.topicsFor(subject,level,true).filter(t=>t.legacy);
    if (subject.hasSyllabusToggle) {
      let savedEra = 'all';
      try { savedEra = localStorage.getItem('mathfolio.era') || 'all'; } catch {}
      era = ['all','current','legacy'].includes(savedEra) ? savedEra : 'all';
    } else era = 'all';
    showRetired = false;
    activeScope=entry;
    scope=entry?'shared':'full';
    filters=defaults();
    expanded=0;page=1;mode=initialMode;
    practice=mock=focusRun=null;building=true;
    drawers.clear();
    flags.saved.clear(); flags.done.clear();
    const firstPaper=subjects.papersFor(subject,level,eraCode())[0] || subjects.papersFor(subject,level)[0];
    custom={topics:new Set(syllabus.map(t=>t.topic)),paper:entry?.spec.paper||'',marks:firstPaper[level+'Marks']};
    switcher();
    ready=true;
    rememberCourse();
    updateProgress();
    $('#status').textContent = '';
    if (bank.meta?.sample) $('#status').textContent='Sample edition · Original questions with illustrative paper labels.';
    if (problems.length && !window.renderMathInElement) $('#status').textContent+=' Connect to the internet and reload to typeset formulas.';
    render();
  }
  function changeScope(next) {
    if (next.startsWith('custom:')) {
      const entry = savedScopes.find(x=>'custom:'+x.id===next);
      if (entry) navigateScope(entry);
      return;
    }
    if (activeScope) history.pushState(null,'','#/'+subject.id+'/'+level);
    activeScope=null;
    scope=next;filters=defaults();expanded=0;
    mock=null;building=true;
    refresh();closeSidebar();
  }
  function navigateScope(entry) {
    const link=scopeLink(entry);
    if (link===location.hash) route();
    else location.hash=link;
  }
  async function route() {
    const version=++routeVersion;
    const [path,query] = location.hash.slice(1).split('?');
    const [,id,l] = path.split('/');
    const token = new URLSearchParams(query).get('scope');
    const spec = codec.decode(token);
    const entry = spec ? {spec,token} : null;
    subject = subjects.get(spec?.subject || id);
    level = spec?.level || (l==='hl'?'hl':'sl');
    ready=false;
    document.body.classList.remove('open','focusing','collapsed','flashing');
    document.body.classList.toggle('home',!subject);
    if (subject) document.documentElement.dataset.accent=subject.accent;
    else delete document.documentElement.dataset.accent;
    document.documentElement.dataset.level=subject?level:'sl';
    for (const dialog of $$('#viewer[open],#scope-dialog[open],#flash-dialog[open]')) dialog.close();
    practice=mock=focusRun=activeScope=null;
    problems=[];data=null;
    for (const id of ['landing','heading','switcher','syllabus','progress','scope-banner','filters','results']) $('#'+id).replaceChildren();
    $('#status').textContent = '';
    $('#syllabus').scrollTop = 0;
    top();
    mocksOpen=false;
    flashRun=null;
    openPage?.close?.();
    openPage=null;
    if (Object.hasOwn(pages,id)) {
      openPage=pages[id];
      document.body.classList.add('home');
      document.title = openPage.title+' · IBfolio';
      openPage.open(path.split('/').slice(2),new URLSearchParams(query),()=>version===routeVersion);
      return;
    }
    if (id==='flash') {flashPage(l,path.split('/')[3],version);return;}
    if (!subject) {
      if (id==='mocks-2027') mocksPage();
      else landing();
      return;
    }
    const link=entry?scopeLink(entry):'#/'+subject.id+'/'+level;
    if (location.hash!==link) history.replaceState(null,'',link);
    switcher();
    $('#results').setAttribute('aria-busy','true');
    $('#results').textContent='Loading '+course()+'…';
    try {
      const bank=await bankFor(subject);
      if (version!==routeVersion) return;
      configure(bank,level,entry);
      if (token && !spec) $('#status').textContent='This scope link is invalid. Showing the full syllabus. '+$('#status').textContent;
    } catch (error) {
      if (version!==routeVersion) return;
      ready=false;
      $('#results').setAttribute('aria-busy','false');
      $('#results').innerHTML=`<div class="notice">Could not load ${escape(course())}. ${button('retry','Try again','reset')} <a href="#/">All subjects</a></div>`;
      console.error(error);
    }
  }
  // Everything a page in study/ may use. SCHEMA.md lists what each page must provide.
  const kit = {
    $,$$,escape,inline,prose,math,join,count,icon,button,topicLabel,hlBadge,renderMath,top,notify,
    subjects,catalog,flash,review,mocks,levelPill,ratingNames,
    progress:()=>progress, progressId, signedIn:()=>progress!==guestProgress, checkingSession:()=>checkingSession,
    // Draw the whole page. focus hides the site header, as the flash questions do.
    show(html,{focus=false,accent=''}={}) {
      document.body.classList.toggle('flashing',focus);
      if (accent) document.documentElement.dataset.accent = accent;
      else delete document.documentElement.dataset.accent;
      $('#landing').innerHTML = html;
      renderMath($('#landing'));
    },
    // The level the student takes a subject at: 'sl' or 'hl'.
    levelFor:flashLevel,
    setLevel:(subjectId,l)=>saveFlashSettings(s=>{s.levels[subjectId]=l;}),
    mockEntries,mockTopics,codesFor:mockCodes,
    topicName:(subjectId,l,code)=>subjects.topicsFor(subjects.get(subjectId),l).flatMap(t=>t.subtopics).find(x=>x.code===code)?.name || code,
    // First exam that could use this subtopic, in milliseconds, or 0.
    examFor:flashExam,
    examsFor:(subjectId,l)=>mocks.exams.rows.filter(([,,id,,hl,sl])=>id===subjectId && (l==='hl' ? hl : sl))
      .map(([date,start,,paper,hl,sl])=>({date,start,paper,minutes:l==='hl' ? hl : sl,time:new Date(date+'T'+start).getTime()})),
    when:flashWhen,loadFlash,flashCards,flashStates,flashLink,
    // Load real exam questions. Returned questions work with card, prompt, choices, solution and record.
    async openBank(subjectId,l,current=()=>true) {
      const s = subjects.get(subjectId), bank = await bankFor(s);
      if (!current()) return [];
      subject=s; level=l; data=bank;
      problems=bank.problems.filter(p=>eligible(p,l) && p.syllabus2025Fit!=='retired');
      byId=new Map(problems.map(p=>[p.id,p]));
      syllabus=subjects.topicsFor(s,l,false);
      legacySyllabus=subjects.topicsFor(s,l,true).filter(t=>t.legacy);
      activeScope=null; era='all';
      drawers.clear(); flags.saved.clear(); flags.done.clear();
      readFlags();
      return problems;
    },
    card,prompt,choices,solution,step,figures,
    drawer(p) {
      if (!drawers.has(p.id)) drawers.set(p.id,{shown:0,answer:false});
      return drawers.get(p.id);
    },
    record:recordResult,
    resultFor:p=>review.unpack(progress.getReview(progressId(p)))
  };
  for (const [name,item] of Object.entries(pages)) {item.name = name;item.init?.(kit);}
  themeButton();
  $$('[data-icon]').forEach(el=>el.insertAdjacentHTML('afterbegin',icon(el.dataset.icon)));
  if (location.protocol==='file:') $('footer a[href="/privacy"]').href='privacy.html';
  setupProgress();
  window.addEventListener('hashchange',route);
  route();
  setInterval(tick,250);
})();
