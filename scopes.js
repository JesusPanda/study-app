// IBfolio Custom Study Scopes: compact shareable link codec + local/synced persistence.
// A scope is stored locally and synced to Cloudflare D1 ONLY as its tiny compact spec string
// (never duplicating problem payloads), and the exact same string powers shareable URL links.
window.IBfolioScopes = (() => {
  'use strict';

  const MAX_TOKEN_LENGTH = 512;
  const VALID_ID = /^[A-Za-z0-9._-]{1,64}$/;
  const utf8Encoder = new TextEncoder();
  const utf8Decoder = new TextDecoder();

  function toBase64Url(bytes) {
    let bin = '';
    for (let i = 0; i < bytes.length; i++) bin += String.fromCharCode(bytes[i]);
    return btoa(bin).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
  }

  function fromBase64Url(str) {
    const pad = (4 - (str.length % 4)) % 4;
    const base64 = str.replace(/-/g, '+').replace(/_/g, '/') + '='.repeat(pad);
    const bin = atob(base64);
    const out = new Uint8Array(bin.length);
    for (let i = 0; i < bin.length; i++) out[i] = bin.charCodeAt(i);
    return out;
  }

  function getSubject(subjectId) {
    return window.IBFOLIO_SUBJECT_MAP?.get(subjectId) || null;
  }

  function getAllSubtopics(subject, level, includeLegacy = true) {
    if (!subject) return [];
    const includeHL = level === 'hl';
    const list = [];
    for (const topic of subject.topics) {
      if (!includeLegacy && topic.legacy) continue;
      if (!includeHL && topic.level === 'HL') continue;
      for (const sub of topic.subtopics) {
        if (!includeHL && sub.level === 'HL') continue;
        list.push(sub.code);
      }
    }
    return list;
  }

  // Pack selected subtopic codes into a compact bitset hex string relative to the subject's
  // canonical ordered subtopic list so even 40+ selected subtopics fit in ~14 chars.
  function packSubtopics(subject, subtopics) {
    const selected = new Set(subtopics || []);
    if (!subject || !selected.size) return '';
    const ordered = getAllSubtopics(subject, 'hl');
    const bytes = new Uint8Array(Math.ceil(ordered.length / 8));
    let any = false;
    ordered.forEach((code, idx) => {
      if (selected.has(code)) {
        bytes[idx >> 3] |= (1 << (idx & 7));
        any = true;
      }
    });
    if (!any) return '';
    return toBase64Url(bytes);
  }

  function unpackSubtopics(subject, packed) {
    if (!subject || !packed || typeof packed !== 'string') return [];
    try {
      const bytes = fromBase64Url(packed);
      const ordered = getAllSubtopics(subject, 'hl');
      const result = [];
      ordered.forEach((code, idx) => {
        if (bytes[idx >> 3] & (1 << (idx & 7))) result.push(code);
      });
      return result;
    } catch {
      return [];
    }
  }

  function earlierRulesFor(subjectId) {
    if (subjectId === 'physics') return window.IBfolioPhysicsMatches || null;
    if (subjectId === 'chemistry') return window.IBfolioChemistryMatches || null;
    if (subjectId === 'biology') return window.IBfolioBiologyMatches || null;
    return null;
  }

  function normalizeSpec(input) {
    const subjectId = String(input?.subject || 'math-aa');
    const subject = getSubject(subjectId);
    if (!subject) return null;
    const level = input?.level === 'hl' ? 'hl' : 'sl';
    const name = String(input?.name || 'Custom Study Scope').trim().slice(0, 60) || 'Custom Study Scope';
    const validSubs = new Set(getAllSubtopics(subject, level, true));
    const subtopics = [...new Set((input?.subtopics || []).filter(c => validSubs.has(c)))];
    const hasEra = Boolean(subject.hasSyllabusToggle);
    const eras = subject.syllabusEras;
    const validEras = eras ? [eras.current, eras.legacy] : ['2025', '2016'];
    const era = hasEra && validEras.includes(input?.era) ? input.era : '';
    const includeRetired = hasEra && input?.includeRetired === true;
    const paper = String(input?.paper || '').slice(0, 16);
    const section = String(input?.section || '').slice(0, 8);
    const difficulty = ['Easy', 'Medium', 'Hard'].includes(input?.difficulty) ? input.difficulty : '';
    const sourceType = ['past-paper', 'questionbank'].includes(input?.sourceType) ? input.sourceType : '';
    const questionType = String(input?.questionType || '').slice(0, 24);
    const levelFilter = level === 'hl' && ['sl', 'hl'].includes(input?.levelFilter) ? input.levelFilter : '';
    return {
      subject: subjectId,
      level,
      name,
      subtopics,
      era,
      includeRetired,
      includeEarlier: hasEra && input?.includeEarlier === true,
      paper,
      section,
      difficulty,
      sourceType,
      questionType,
      levelFilter,
    };
  }

  function encode(rawSpec) {
    const spec = normalizeSpec(rawSpec);
    if (!spec) throw new Error('Invalid custom study scope');
    const subject = getSubject(spec.subject);
    const payload = {
      v: 1,
      s: spec.subject,
      l: spec.level,
      n: spec.name,
    };
    const bits = packSubtopics(subject, spec.subtopics);
    if (bits) payload.b = bits;
    if (spec.era) payload.era = spec.era;
    if (spec.includeRetired) payload.ret = true;
    if (spec.includeEarlier) payload.earlier = true;
    if (spec.paper) payload.p = spec.paper;
    if (spec.section) payload.sec = spec.section;
    if (spec.difficulty) payload.d = spec.difficulty;
    if (spec.sourceType) payload.src = spec.sourceType;
    if (spec.questionType) payload.qt = spec.questionType;
    if (spec.levelFilter) payload.lf = spec.levelFilter;
    const token = 's1.' + toBase64Url(utf8Encoder.encode(JSON.stringify(payload)));
    if (token.length > MAX_TOKEN_LENGTH) {
      throw new Error('Custom scope token exceeds maximum length');
    }
    return token;
  }

  function decode(token) {
    if (typeof token !== 'string' || !token.startsWith('s1.') || token.length > MAX_TOKEN_LENGTH) {
      return null;
    }
    try {
      const json = utf8Decoder.decode(fromBase64Url(token.slice(3)));
      const payload = JSON.parse(json);
      if (!payload || payload.v !== 1 || typeof payload.s !== 'string') return null;
      const subject = getSubject(payload.s);
      if (!subject) return null;
      const subtopics = payload.b
        ? unpackSubtopics(subject, payload.b)
        : Array.isArray(payload.t) ? payload.t : [];
      return normalizeSpec({
        subject: payload.s,
        level: payload.l,
        name: payload.n,
        subtopics,
        era: payload.era,
        includeRetired: payload.ret,
        includeEarlier: payload.earlier,
        paper: payload.p,
        section: payload.sec,
        difficulty: payload.d,
        sourceType: payload.src,
        questionType: payload.qt,
        levelFilter: payload.lf,
      });
    } catch {
      return null;
    }
  }

  function createId() {
    if (window.crypto?.randomUUID) return 'sc_' + crypto.randomUUID().replace(/-/g, '').slice(0, 12);
    return 'sc_' + Date.now().toString(36) + Math.random().toString(36).slice(2, 8);
  }

  function isValidId(id) {
    return typeof id === 'string' && VALID_ID.test(id);
  }

  function shareUrl(token, spec) {
    const resolved = spec || decode(token);
    if (!resolved) return location.href;
    const base = location.origin === 'null'
      ? location.href.split('#')[0]
      : location.origin + location.pathname;
    return `${base}#/${encodeURIComponent(resolved.subject)}/${resolved.level}?scope=${encodeURIComponent(token)}`;
  }

  function matchesEarlier(spec, problem) {
    const rules = earlierRulesFor(spec.subject);
    if (!spec.includeEarlier || !rules || problem.syllabus !== '2016') return false;
    return spec.subtopics.some(code => {
      const rule = rules[code];
      // Multi-part questions can also cover a directly equivalent secondary topic.
      return rule?.subtopics?.some(old=>old===problem.subtopic || problem.secondarySubtopics?.includes(old)) ||
        rule?.archetypes?.includes(problem.archetype) || rule?.questions?.includes(problem.id);
    });
  }

  function matchesProblem(spec, problem) {
    if (!spec || !problem) return false;
    const isRetired = problem.syllabus2025Fit === 'retired';
    const matchesSub = !spec.subtopics.length
      || spec.subtopics.includes(problem.subtopic)
      || (problem.legacySubtopic && spec.subtopics.includes(problem.legacySubtopic))
      || matchesEarlier(spec, problem);
    if (!matchesSub) return false;
    if (isRetired && !spec.includeRetired && !(spec.subtopics.length && spec.subtopics.includes(problem.subtopic))) return false;
    if (spec.era && problem.syllabus && problem.syllabus !== spec.era) return false;
    if (spec.paper && problem.paper !== spec.paper) return false;
    if (spec.section && problem.section !== spec.section) return false;
    if (spec.difficulty && problem.difficulty !== spec.difficulty) return false;
    if (spec.sourceType && problem.sourceType !== spec.sourceType) return false;
    if (spec.questionType && problem.questionType !== spec.questionType) return false;
    if (spec.levelFilter === 'sl' && problem.level === 'HL') return false;
    if (spec.levelFilter === 'hl' && problem.level !== 'HL') return false;
    return true;
  }

  function summarize(spec) {
    if (!spec) return '';
    const bits = [];
    const eras = getSubject(spec.subject)?.syllabusEras;
    if (spec.subtopics.length) {
      bits.push(`${spec.subtopics.length} subtopic${spec.subtopics.length === 1 ? '' : 's'}`);
    } else {
      bits.push('All topics');
    }
    if (spec.era && eras) {
      if (spec.era === eras.current) bits.push(`${eras.currentLabel} only`);
      else if (spec.era === eras.legacy) bits.push(`${eras.legacyLabel} only`);
    } else if (spec.era === '2025') bits.push('2025+ only');
    else if (spec.era === '2016') bits.push('Pre-2025 only');
    if (spec.includeRetired) bits.push('Incl. retired');
    if (spec.paper) bits.push(spec.paper);
    if (spec.section) bits.push(`Sec ${spec.section}`);
    if (spec.difficulty) bits.push(spec.difficulty);
    if (spec.levelFilter) bits.push(`${spec.levelFilter.toUpperCase()} only`);
    return bits.join(' · ');
  }

  return {
    MAX_TOKEN_LENGTH,
    encode,
    decode,
    normalizeSpec,
    createId,
    isValidId,
    shareUrl,
    matchesProblem,
    summarize,
    getAllSubtopics,
  };
})();
