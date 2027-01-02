// The search page (topic-finder.html): jobs, majors, episodes and other pages first, then what guests said. Everything runs in the browser: what someone types is never sent,
// counted or saved. It is kept only after the # in the page address, which browsers do not send to any website,
// so that the Back button works.
(function () {
  var form = document.getElementById('tf-form'), input = document.getElementById('tf-q');
  var box = document.getElementById('tf-results'), head = document.getElementById('tf-count'), out = document.getElementById('tf-out');
  if (!form || !window.fetch) return;
  form.hidden = false;

  var MAX_GUESTS = 10;
  var STOP = {};
  ('a about after ai all also am an and any anyone are artificial as at be because been before being but by can change changed changes changing could did do does doing dont for from get give go going got ' +
   'had has have having he her here him his how i if in intelligence into is it its just know let like make makes making many may me might more most much my no not of on one or our out over ' +
   'people really said say says she should so some something such tell than that the their them then there these they thing things this those to too up us use used using very was way we well were what when ' +
   'where which while who why will with would you your').split(' ').forEach(function (w) { STOP[w] = 1; });
  // Words that mean nearly the same thing in our interviews. A match on a related word counts for less than the word typed.
  var ALIKE = ['fair unfair fairness bias biased equity equal discrimination racist racism justice',
    'job work career employment occupation profession', 'replace automate automation displacement layoff unemployment',
    'school homework class student assignment classroom', 'teacher professor teach tutor', 'cheat homework plagiarism essay',
    'doctor physician clinician nurse', 'health healthcare medicine medical hospital patient', 'lawyer attorney law legal', 'court judge judicial justice',
    'privacy private surveillance tracking personal', 'police policing officer', 'camera facial recognition surveillance', 'law rule regulation regulate policy governance',
    'code coding programming programmer software', 'math mathematics calculus', 'college university undergraduate major degree', 'space universe astronomy galaxy star cosmos',
    'alien extraterrestrial life', 'wrong mistake error incorrect hallucination', 'trust reliable believe', 'fake deepfake synthetic', 'social media instagram tiktok facebook feed',
    'addict addictive scroll attention', 'money pay wage income salary price', 'rich wealth power', 'poor poverty inequality', 'climate carbon footprint', 'art artist creative creativity music',
    'write writing essay', 'read reading book', 'scared afraid fear worry anxious', 'fail failure setback rejection', 'quantum qubit', 'physics physicist particle', 'chatgpt chatbot claude llm language',
    'car driver driving uber', 'woman women girl female', 'kid child children teenager', 'volunteer internship intern', 'advice recommend suggest', 'feel feeling emotion empathy', 'discover discovery breakthrough',
    'future predict prediction', 'bank loan credit lending', 'democracy vote election', 'race racial skin color'];

  function stem(w) {
    if (/^polic(y|ies)$/.test(w)) return 'pol-icy'; // so that "police" doesn't find policy jobs
    if (w.length > 4 && /ies$/.test(w)) return w.slice(0, -3) + 'y';
    if (w.length > 3 && /[^sui]s$/.test(w) && w !== 'bias') w = w.slice(0, -1);
    if (w.length > 6 && /ness$/.test(w)) w = w.slice(0, -4);
    if (w.length > 5 && /ing$/.test(w)) w = w.slice(0, -3);
    else if (w.length > 4 && /ed$/.test(w)) w = w.slice(0, -2);
    if (w.length > 5 && /ly$/.test(w)) w = w.slice(0, -2);
    if (/([bdgmnprt])\1$/.test(w)) w = w.slice(0, -1);
    return w.length > 3 ? w.replace(/e$/, '') : w;
  }
  function split(s) { return s.toLowerCase().replace(/[\u2019']/g, '').match(/[a-z0-9]+/g) || []; }
  function terms(s) { return split(s).filter(function (w) { return w.length > 1 && !STOP[w]; }).map(stem); }
  var alike = {};
  ALIKE.forEach(function (g) {
    var t = g.split(' ').map(stem);
    t.forEach(function (a) { alike[a] = alike[a] || {}; t.forEach(function (b) { if (a !== b) alike[a][b] = 1; }); });
  });

  // The same idea for jobs, majors and pages, one way only: someone who types the first word may want the others
  var ALSO = {}, also = { climate: 'environmental atmospheric weather', weather: 'atmospheric climate', money: 'finance economist bank loan accounting', ocean: 'marine', sea: 'marine', kid: 'children pediatrician elementary childhood', children: 'pediatrician elementary childhood',
    baby: 'pediatrician childhood', animal: 'veterinary veterinarian wildlife', pet: 'veterinary veterinarian', dog: 'veterinary veterinarian', cat: 'veterinary veterinarian', doctor: 'physician pediatrician medical', medicine: 'medical physician nurse pharmaceutical', law: 'lawyer legal judge', car: 'mechanical mechanic',
    space: 'astronomy astronomer aerospace', star: 'astronomy astronomer', cheat: 'homework', sport: 'kinesiology', phone: 'app', art: 'artist studio design cartoonist', draw: 'illustrator animation studio architecture', code: 'software computer', robot: 'robotics mechatronics', therapy: 'psychologist counselor', build: 'construction architecture civil machinist',
    help: 'social nurse counselor', movie: 'film', food: 'chef nutrition', plant: 'farmer soil forestry', math: 'mathematics statistics actuarial', crime: 'criminology forensic', book: 'bookshelf writer', teacher: 'teach education', deepfake: 'cybersecurity journalist' };
  Object.keys(also).forEach(function (k) { ALSO[stem(k)] = also[k].split(' ').map(stem); });
  var KINDS = [['Plan', 'Plans and starting points'], ['Job', 'Jobs'], ['Major', 'Majors'], ['Episode', 'Episodes'], ['Lesson', 'Lesson plans'], ['Page', 'On this site']];
  // Points for a row: most for its name, then the words people type for it, then its one line
  function rowScore(r, typed) {
    var s = 0, got = 0;
    function at(w, part) { return r.t.some(function (x) { return x.f[part] && (x.w === w || (part < 2 && w.length > 3 && x.w.indexOf(w) === 0)); }); }
    typed.forEach(function (w) {
      var v = at(w, 0) ? 6 : at(w, 1) ? 4 : at(w, 2) ? 1.5 : 0;
      (ALSO[w] || []).forEach(function (y) { v = Math.max(v, at(y, 0) ? 3.5 : at(y, 1) ? 1.5 : 0); });
      s += v; if (v) got++;
    });
    return got * 2 >= typed.length ? s * got / typed.length : 0;
  }
  function siteHits(d, typed) {
    if (!typed.length) return [];
    if (!d.rows) d.rows = d.site.map(function (r) {
      var seen = {}; [r[1], r[4], r[2]].forEach(function (x, i) { if (i && r[0] === 'Episode') i = 2; terms(x).forEach(function (w) { (seen[w] = seen[w] || {})[i] = 1; }); });
      return { r: r, t: Object.keys(seen).map(function (w) { return { w: w, f: seen[w] }; }) };
    });
    var all = d.rows.map(function (x) { return { r: x.r, s: rowScore(x, typed) }; }).filter(function (x) { return x.s >= 1.5; }).sort(function (a, b) { return b.s - a.s; });
    return KINDS.map(function (k) {
      return { name: k[1], rows: all.filter(function (x) { return x.r[0] === k[0] && x.s >= all[0].s * 0.4; }).slice(0, 4) };
    }).filter(function (k) { return k.rows.length; });
  }

  var data, docs, df, avg;
  function load() {
    if (!data) data = fetch(box.getAttribute('data-index')).then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); }).then(function (d) {
      docs = []; df = {}; var total = 0;
      d.guests.forEach(function (g, gi) {
        g.p.forEach(function (p) {
          var tf = {}, words = terms(p[2]);
          words.forEach(function (w) { tf[w] = (tf[w] || 0) + 1; });
          terms(p[3]).forEach(function (w) { if (!tf[w]) tf[w] = 0.3; }); // the question Acadia had just asked
          Object.keys(tf).forEach(function (w) { df[w] = (df[w] || 0) + 1; });
          total += words.length;
          docs.push({ g: gi, id: p[0], at: p[1], text: p[2], tf: tf, len: words.length, run: ' ' + words.join(' ') + ' ' });
        });
      });
      avg = total / docs.length;
      return d;
    }).catch(function (e) { data = null; throw e; });
    return data;
  }

  // What to look for: the words typed count in full, related words count for less
  function plan(q) {
    var own = {}, list = {};
    terms(q).forEach(function (w) { own[w] = 1; list[w] = 1; });
    Object.keys(own).forEach(function (w) { Object.keys(alike[w] || {}).forEach(function (r) { if (!list[r]) list[r] = 0.35; }); });
    return list;
  }
  function idf(w) { return Math.log(1 + (docs.length - (df[w] || 0) + 0.5) / ((df[w] || 0) + 0.5)); }
  // A guest must have used at least one of the words typed. Using more of them, or two in a row, counts for more.
  function score(doc, look, typed) {
    var s = 0, all = 0, got = 0, pair = 1;
    for (var w in look) if (doc.tf[w]) s += look[w] * idf(w) * doc.tf[w] * 2.2 / (doc.tf[w] + 1.2 * (0.4 + 0.6 * doc.len / avg));
    typed.forEach(function (w, i) {
      all += idf(w); if (doc.tf[w] >= 1) got += idf(w);
      if (i && doc.run.indexOf(' ' + typed[i - 1] + ' ' + w + ' ') !== -1) pair += 0.5;
    });
    return got ? s * pair * (0.3 + 0.7 * got / all) : 0;
  }
  function sentences(t) {
    // Breaks after . ? ! when a new sentence starts, but not after Dr. or U.S.
    var parts = [], last = 0, re = /[.?!]["\u201d]?\s+(?=["\u201c]?[A-Z0-9])/g, m;
    while ((m = re.exec(t))) {
      if (/(?:\b(?:Dr|Mr|Ms|Mrs|Prof|St|vs|etc)|\b[A-Z])\.$/.test(t.slice(last, m.index + 1))) continue;
      parts.push(t.slice(last, m.index + m[0].length).trim()); last = m.index + m[0].length;
    }
    parts.push(t.slice(last).trim());
    return parts;
  }
  function count(s) { return s.split(/\s+/).length; }
  // The sentence that matches best, with the ones after it (then before it) while it stays short
  function part(text, look) {
    var s = sentences(text), best = 0, top = -1;
    s.forEach(function (x, i) { var seen = {}, v = 0; terms(x).forEach(function (w) { if (look[w] && !seen[w]) { seen[w] = 1; v += look[w] * idf(w); } }); if (v > top) { top = v; best = i; } });
    var a = best, b = best, n = count(s[best]), whole = null;
    function keep() { var t = s.slice(a, b + 1).join(' '); if (!whole || t.split('"').length % 2) whole = t; } // don't stop inside a quotation
    keep();
    while (b + 1 < s.length && n + count(s[b + 1]) <= 60) { n += count(s[++b]); keep(); }
    while (a > 0 && n + count(s[a - 1]) <= 60) { n += count(s[--a]); keep(); }
    return whole;
  }

  function el(tag, cls, text) { var x = document.createElement(tag); if (cls) x.className = cls; if (text) x.textContent = text; return x; }
  function link(href, text, hidden) { var a = el('a', '', text); a.href = href; if (hidden) a.appendChild(el('span', 'sr-only', hidden)); return a; }
  function marked(text, look) {
    var p = el('p');
    text.split(/([A-Za-z0-9\u2019']+)/).forEach(function (w, i) {
      var t = i % 2 ? split(w)[0] : '';
      if (t && !STOP[t] && look[stem(t)]) p.appendChild(el('mark', '', w)); else p.appendChild(document.createTextNode(w));
    });
    return p;
  }
  function clock(s) { return Math.floor(s / 60) + ':' + ('0' + s % 60).slice(-2); }

  // Spelling help: a word nobody used and no page has is swapped for the closest word we do have ("psycology" finds psychology)
  var words;
  function far(a, b, max) { // letters to add, drop, change or swap to turn a into b
    var p2, p = [], c, i, j; if (Math.abs(a.length - b.length) > max) return 9;
    for (j = 0; j <= b.length; j++) p[j] = j;
    for (i = 1; i <= a.length; i++) {
      c = [i];
      for (j = 1; j <= b.length; j++) {
        c[j] = Math.min(p[j] + 1, c[j - 1] + 1, p[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
        if (i > 1 && j > 1 && a[i - 1] === b[j - 2] && a[i - 2] === b[j - 1]) c[j] = Math.min(c[j], p2[j - 2] + 1);
      }
      p2 = p; p = c;
    }
    return p[b.length];
  }
  function spelled(d, q) {
    if (!words) {
      words = {};
      d.guests.forEach(function (g) { g.p.forEach(function (x) { split(x[2]).forEach(function (w) { words[w] = (words[w] || 0) + 1; }); }); split(g.name).forEach(function (w) { words[w] = (words[w] || 0) + 50; }); });
      d.site.forEach(function (r) { [r[1], r[2], r[4]].forEach(function (t, i) { split(t).forEach(function (w) { words[w] = (words[w] || 0) + (i ? 5 : 50); }); }); });
    }
    var stems = {}; Object.keys(words).forEach(function (w) { stems[stem(w)] = 1; });
    var changed = false, list = split(q).map(function (w) {
      if (w.length < 4 || STOP[w] || /\d/.test(w) || stems[stem(w)] || alike[stem(w)] || ALSO[stem(w)]) return w;
      if (Object.keys(words).some(function (x) { return x.indexOf(w) === 0; })) return w; // the start of a word we have
      var max = w.length > 6 ? 2 : 1, best = '', by = 0;
      Object.keys(words).forEach(function (x) {
        if (x.length < 4) return;
        var n = far(w, x, max); if (n > max) return;
        var s = (max + 1 - n) * 1000 + (x[0] === w[0] ? 500 : 0) + Math.min(words[x], 400); if (s > by) { by = s; best = x; }
      });
      if (!best) return w; changed = true; return best;
    });
    return changed ? list.join(' ') : '';
  }

  function show(d, q) {
    var other = spelled(d, q), said = q;
    if (other) q = other;
    var look = plan(q), typed = terms(q), rare = 0, title = q.length > 80 ? q.slice(0, 80) + '\u2026' : q;
    out.textContent = '';
    if (other) out.appendChild(el('p', 'fine', 'We didn\u2019t find \u201c' + (said.length > 80 ? said.slice(0, 80) + '\u2026' : said) + '\u201d, so these are for \u201c' + title + '.\u201d'));
    typed.forEach(function (t) { rare += idf(t); });
    var questions = d.questions.map(function (x) {
      var w = {}, own = {}, s = 0, close = false;
      terms(x.words).forEach(function (t) { w[t] = 1; }); terms(x.q).forEach(function (t) { own[t] = 1; });
      typed.forEach(function (t) { s += (own[t] ? 1.5 : w[t] ? 1 : 0) * idf(t) / rare; if (own[t]) close = true; });
      if (split(x.q).join(' ') === split(q).join(' ')) { s += 100; close = true; }
      return { x: x, s: s, close: close && s >= 1.1 };
    }).filter(function (r) { return r.s >= 0.5; }).sort(function (a, b) { return b.s - a.s; });
    questions = questions.filter(function (r) { return r.s >= questions[0].s * 0.6; }).slice(0, 3);

    var named = d.guests.filter(function (g) { var n = split(g.name).map(stem); return typed.some(function (t) { return t.length > 2 && n.indexOf(t) !== -1; }); });
    var best = {};
    docs.forEach(function (x) { var s = score(x, look, typed); if (s && (!best[x.g] || s > best[x.g].s)) best[x.g] = { s: s, doc: x }; });
    var hits = Object.keys(best).map(function (k) { return best[k]; }).sort(function (a, b) { return b.s - a.s; });
    hits = hits.filter(function (h) { return h.s >= hits[0].s * 0.4; });
    // When the search is one of our own questions, or close to it, the answers we picked come first
    if (questions.length && questions[0].close) {
      var picked = questions[0].x.quotes.map(function (k) { return { doc: docs.filter(function (x) { return x.g === k[0] && x.id === k[1]; })[0], text: k[2], about: k[3] }; });
      hits = picked.concat(hits.filter(function (h) { return !picked.some(function (k) { return k.doc.g === h.doc.g; }); }));
    }
    hits = hits.slice(0, MAX_GUESTS);

    var site = siteHits(d, typed);
    if (site.length) {
      var grid = el('div', 'sf');
      site.forEach(function (k) {
        var col = el('div'), l = el('ul'); col.appendChild(el('h3', '', k.name));
        k.rows.forEach(function (x) { var li = el('li'); li.appendChild(link(x.r[3], x.r[1])); li.appendChild(el('span', '', x.r[2])); l.appendChild(li); });
        col.appendChild(l); grid.appendChild(col);
      });
      out.appendChild(grid);
    }
    if (questions.length) {
      out.appendChild(el('h3', '', questions.length === 1 ? 'A question we collected answers to' : 'Questions we collected answers to'));
      var ul = el('ul', 't-list');
      questions.forEach(function (r) { var li = el('li'); li.appendChild(link(r.x.url, r.x.q)); li.appendChild(el('span', '', r.x.quotes.length + ' guests')); ul.appendChild(li); });
      out.appendChild(ul);
    }
    if (named.length && !site.some(function (k) { return k.name === 'Episodes'; })) {
      out.appendChild(el('h3', '', named.length === 1 ? 'Guest' : 'Guests'));
      var gl = el('ul', 't-list');
      named.forEach(function (g) { var li = el('li'); li.appendChild(link('guests/' + g.slug + '.html', g.name)); li.appendChild(el('span', '', g.role + ' \u00b7 ' + g.tag)); gl.appendChild(li); });
      out.appendChild(gl);
    }
    if (hits.length) {
      out.appendChild(el('h3', '', 'What guests said'));
      out.appendChild(el('p', 'fine', 'Found by matching words, so a guest may be talking about something a little different. Open the transcript to see the whole answer.'));
      var list = el('ul', 'tf-list'), family = false;
      hits.forEach(function (h) {
        var g = d.guests[h.doc.g], li = el('li'), bq = el('blockquote'), who = el('p', 'tf-who'), go = el('p', 'tf-go');
        if (h.about) li.appendChild(el('p', 'tf-about', h.about));
        bq.appendChild(marked(h.text || part(h.doc.text, look), look)); li.appendChild(bq);
        who.appendChild(link('guests/' + g.slug + '.html', g.name));
        if (g.family) { family = true; var f = link('#family-note', '*'); f.className = 'fn'; f.setAttribute('aria-label', 'Family member, see note below'); who.appendChild(f); }
        who.appendChild(document.createTextNode(' ')); who.appendChild(el('span', '', g.role + ' \u00b7 ' + g.tag)); li.appendChild(who);
        go.appendChild(link('transcripts/' + g.slug + '.html#' + h.doc.id, 'Transcript', ': ' + g.name));
        var y = link(g.video + '&t=' + h.doc.at + 's', 'Hear it on YouTube', ': ' + g.name);
        y.appendChild(document.createTextNode(' ')); y.appendChild(el('span', '', 'at ' + clock(h.doc.at))); go.appendChild(y);
        li.appendChild(go); list.appendChild(li);
      });
      out.appendChild(list);
      if (family) { var n = el('p', 'note', '* Erin Holve and Christopher Longhurst are our aunt and uncle. Every other guest came through outreach.'); n.id = 'family-note'; out.appendChild(n); }
      head.textContent = 'Results for \u201c' + title + '\u201d';
    } else if (questions.length || named.length || site.length) {
      head.textContent = 'Results for \u201c' + title + '\u201d';
    } else if (!typed.length) {
      head.textContent = 'Try a more specific search';
      out.appendChild(el('p', '', 'Every guest talks about AI. Add what you want to know about it, like \u201cAI and doctors\u201d or \u201cis AI fair,\u201d or pick a question below.'));
    } else {
      head.textContent = 'Nothing found for \u201c' + title + '\u201d';
      var p = el('p', '', 'Try one or two main words, like \u201cprivacy\u201d or \u201ccollege,\u201d or pick a question below. If no guest has talked about it yet, ');
      p.appendChild(link('index.html#ask', 'send us your question')); p.appendChild(document.createTextNode(' for a future interview.')); out.appendChild(p);
      var j = el('p', '', 'Looking for a job we don\u2019t have a page for? '); j.appendChild(link('https://www.mynextmove.org/', 'Search every job on My Next Move')); j.appendChild(document.createTextNode(', free from the US Department of Labor.')); out.appendChild(j);
    }
  }

  function run(q, focus) {
    q = q.trim();
    if (!q) { box.hidden = true; out.textContent = ''; return; }
    box.hidden = false;
    if (!docs) { out.textContent = ''; head.textContent = 'Searching\u2026'; }
    load().then(function (d) { show(d, q); }, function () {
      out.textContent = ''; head.textContent = 'The search could not load';
      out.appendChild(el('p', '', 'Check your connection and try again. The questions below still work.'));
    }).then(function () { if (focus) { head.focus({ preventScroll: true }); box.scrollIntoView(); } });
  }
  function fromAddress() {
    var m = /^#q=(.*)$/.exec(location.hash), q = '';
    if (m) try { q = decodeURIComponent(m[1]); } catch (e) {}
    return q.slice(0, 200);
  }
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var q = input.value.trim();
    history.replaceState(null, '', q ? '#q=' + encodeURIComponent(q) : location.pathname + location.search);
    run(q, true);
  });
  input.addEventListener('focus', function () { load().catch(function () {}); });
  document.querySelectorAll('.sf-try button').forEach(function (b) { b.addEventListener('click', function () { input.value = b.textContent; form.querySelector('[type=submit]').click(); }); });
  if (fromAddress()) { input.value = fromAddress(); run(input.value, false); }
  window.addEventListener('hashchange', function () { if (/^#q=/.test(location.hash)) { input.value = fromAddress(); run(input.value, false); } });
})();
