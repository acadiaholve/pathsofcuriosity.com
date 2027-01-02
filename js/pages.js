// Shared script for series, guest, episode and bookshelf pages.
// Counts clicks the same way as the home page (no personal data; honors Do Not Track / GPC).
(function () {
  var API_URL = 'https://script.google.com/macros/s/AKfycbxx3XSQqfJphHAlYJuCSwNcTiB9vhtq7hTjU6EWnKf6U5lJBnKbP6hYlgP_IoRNrUom2w/exec';
  function trackEvent(resource, action) {
    if (navigator.globalPrivacyControl || navigator.doNotTrack === '1') return;
    try { if (localStorage.getItem('poc-count-me-out') === '1') return; } catch (e) {} // our own devices: see count-me-out.html
    fetch(API_URL, { method: 'POST', mode: 'no-cors', keepalive: true, headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ resource: resource, action: action }) }).catch(function () {});
  }
  window.trackEvent = trackEvent;
  var page = document.body.getAttribute('data-page') || document.title;
  window.addEventListener('load', function () {
    trackEvent(page, 'arrival');
    var ok = ['flyer', 'newsletter', 'social', 'qr', 'email', 'youtube', 'linkedin', 'pathfinder', 'counselor', 'teacher', 'library', 'press', 'instagram', 'tiktok', 'guest'];
    var m = /[?&]src=([a-z0-9-]+)/i.exec(location.search);
    if (m && ok.indexOf(m[1].toLowerCase()) !== -1) trackEvent('Arrival', 'src-' + m[1].toLowerCase());
  });
  // Links nobody labeled: our own printables and files, and the show's own profiles. So a new file is counted without extra work.
  function unlabeled(a) {
    var file = a.origin === location.origin && /([^\/]+)\.(pdf|docx|pptx|zip)$/i.exec(decodeURIComponent(a.pathname));
    if (file) return [file[1].replace(/_low-ink$/, '').replace(/_/g, ' '), a.hasAttribute('download') || !/pdf/i.test(file[2]) ? 'download' : 'view'];
    var us = /(instagram|tiktok)\.com\/@?pathsofcuriositypod|(linkedin)\.com\/in\/paths-of-curiosity|(youtube)\.com\/@PathsofCuriosity(?![\w-])|(spotify)\.com\/show\/58n7fUm5FexHf7BQMmlQ4A|(apple)\.com\/.*id1867335577/i.exec(a.href);
    return us && ['Profile links', 'click-' + (us[1] || us[2] || us[3] || us[4] || us[5]).toLowerCase()];
  }
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('[data-ep], [data-track]');
    if (!a) { a = e.target.closest && e.target.closest('a[href]'); var u = a && unlabeled(a); if (u) trackEvent(u[0], u[1]); return; }
    if (a.hasAttribute('data-ep')) trackEvent(a.getAttribute('data-ep'), 'play-' + a.getAttribute('data-platform'));
    else { var t = a.getAttribute('data-track').split('|'); trackEvent(t[0], t[1] || 'click'); }
  });

  // Topic filters on the All episodes and Bookshelf pages
  var bar = document.querySelector('.filters');
  if (bar) {
    var buttons = bar.querySelectorAll('button');
    var items = document.querySelectorAll('[data-q]');
    var status = document.getElementById('filter-status');
    buttons.forEach(function (b) {
      b.addEventListener('click', function () {
        var q = b.getAttribute('data-filter');
        buttons.forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
        var shown = 0;
        items.forEach(function (it) {
          var on = q === 'all' || it.getAttribute('data-q') === q;
          it.hidden = !on;
          if (on && it.matches('li, article')) shown++;
        });
        if (window.foldOpen) window.foldOpen(q);
        if (status) { var noun = status.getAttribute('data-noun') || 'items'; status.textContent = 'Showing ' + shown + ' ' + (shown === 1 ? noun.replace(/s$/, '') : noun) + '.'; }
      });
    });
  }

  // Long pages show one series at a time (clip guide, lessons, All episodes). Without this script, and on paper, everything shows.
  (function () {
    var blocks = [].slice.call(document.querySelectorAll('[data-fold]')), found = 'onbeforematch' in document;
    if (blocks.length < 2) return;
    var folds = blocks.map(function (el, i) {
      var h = el.querySelector('h2, h3'), list = el.querySelector('ul'), row = document.createElement('div'), b = document.createElement('button');
      var F = { el: el, list: list, b: b, name: h.textContent.trim(), n: el.getAttribute('data-fold') };
      list.id = list.id || 'fold-' + (i + 1); row.className = 'fold-row'; b.type = 'button'; b.className = 'btn fold-b'; b.setAttribute('aria-controls', list.id);
      h.parentNode.insertBefore(row, h); row.appendChild(h); row.appendChild(b);
      b.addEventListener('click', function () {
        var y = b.getBoundingClientRect().top;
        if (F.on) set(F, false); else only(F);
        scrollBy({ top: b.getBoundingClientRect().top - y, behavior: 'instant' }); // the button stays under the finger
      });
      // the browser's own "find on page" opens the series it finds a word in
      list.addEventListener('beforematch', function () { set(F, true); });
      return F;
    });
    function set(F, on) {
      F.on = on; F.b.setAttribute('aria-expanded', on ? 'true' : 'false');
      F.b.innerHTML = on ? 'Hide' : 'Show ' + F.n; var s = document.createElement('span'); s.className = 'sr-only'; s.textContent = ': ' + F.name; F.b.appendChild(s);
      F.list.classList.toggle('fold-shut', !on);
      if (on) F.list.removeAttribute('hidden'); else if (found) F.list.setAttribute('hidden', 'until-found');
    }
    function only(F) { folds.forEach(function (x) { set(x, x === F); }); }
    function go(hash) {
      var t = hash.length > 1 && document.getElementById(decodeURIComponent(hash.slice(1))), F = t && folds.filter(function (x) { return x.el.contains(t); })[0];
      if (F) { if (!F.on) only(F); t.scrollIntoView(); }
      return F;
    }
    window.foldFirst = function () { only(folds[0]); };
    window.foldOpen = function (q) { folds.forEach(function (x) { set(x, q === 'all' || x.el.getAttribute('data-q') === q); }); };
    // start with the first series that has something to play or open
    only(folds.filter(function (x) { return x.list.querySelector('.btns a, a.btn, .lesson-files a'); })[0] || folds[0]);
    var all = document.querySelector('.filters [data-filter="all"]'), st = document.getElementById('filter-status');
    if (all) { all.setAttribute('aria-pressed', 'false'); st.textContent = st.textContent.replace('Showing ', '').replace('.', '') + ' in ' + folds.length + ' series. Pick one, or open them all with \u201cAll topics\u201d.'; }
    var jump = document.querySelector('.qnav');
    if (jump) { var o = document.createElement('button'); o.type = 'button'; o.className = 'btn'; o.textContent = 'Open all'; o.addEventListener('click', function () { window.foldOpen('all'); }); jump.appendChild(o); }
    document.addEventListener('click', function (e) {
      var a = e.target.closest && e.target.closest('a[href^="#"]');
      if (a && a.hash === location.hash) go(a.hash);
    });
    window.addEventListener('hashchange', function () { go(location.hash); });
    if (go(location.hash)) window.addEventListener('load', function () { go(location.hash); });
  })();

  // Lessons page: "What do you teach?" shows only the lessons for one subject. lessons.html#for-statistics opens one directly.
  (function () {
    var box = document.getElementById('subjects'); if (!box || !document.querySelector('.lesson[data-s]')) return;
    var bs = [].slice.call(box.querySelectorAll('.subj-pick button')), on = box.querySelector('.pick-on'), say = on.querySelector('p'), cards = [].slice.call(document.querySelectorAll('.lesson[data-s]'));
    box.hidden = false;
    function pick(k) {
      var n = 0, b = bs.filter(function (x) { return x.getAttribute('data-s') === k; })[0];
      if (!b) k = '';
      bs.forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
      cards.forEach(function (c) { var ok = !k || c.getAttribute('data-s').split(' ').indexOf(k) > -1; c.hidden = !ok; if (ok) n++; });
      [].forEach.call(document.querySelectorAll('[data-fold]'), function (w) { w.parentNode.hidden = !w.querySelector('.lesson:not([hidden])'); w.classList.toggle('picked', !!k); });
      [].forEach.call(document.querySelectorAll('.pick-off, .hero .qnav'), function (x) { x.hidden = !!k; });
      if (window.foldOpen) { if (k) window.foldOpen('all'); else window.foldFirst(); }
      on.hidden = !k;
      say.textContent = k ? (n === 1 ? '1 lesson fits ' : n + ' lessons fit ') + b.firstChild.textContent.trim() + '.' : '';
    }
    bs.forEach(function (b) { b.addEventListener('click', function () { pick(b.getAttribute('aria-pressed') === 'true' ? '' : b.getAttribute('data-s')); }); });
    on.querySelector('button').addEventListener('click', function () { pick(''); bs[0].focus(); });
    function go() { var m = /^#for-([a-z-]+)$/.exec(location.hash); if (m) { pick(m[1]); box.scrollIntoView(); } else if (location.hash.length > 1 && !on.hidden) pick(''); }
    window.addEventListener('hashchange', go); go();
  })();

  // Phone menu (same behavior as the home page)
  var nav = document.querySelector('.site-nav'), btn = document.querySelector('.nav-toggle');
  if (nav && btn) {
    var setOpen = function (open) { nav.classList.toggle('menu-open', open); btn.setAttribute('aria-expanded', open ? 'true' : 'false'); btn.setAttribute('aria-label', open ? 'Close menu' : 'Open menu'); };
    btn.addEventListener('click', function () { setOpen(!nav.classList.contains('menu-open')); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && nav.classList.contains('menu-open')) { setOpen(false); btn.focus(); } });
  }

  // Educator feedback form (Formspree); counts the submission, never its contents
  (function() {
    var f = document.getElementById('feedback-form');
    if (!f) return;
    var st = document.getElementById('feedback-status');
    f.addEventListener('submit', function(e) {
      e.preventDefault();
      var btn = f.querySelector('button[type=submit]');
      btn.disabled = true;
      trackEvent('Educator Feedback', 'submit');
      fetch(f.action, { method: 'POST', body: new FormData(f), headers: { 'Accept': 'application/json' } })
        .then(function(r) {
          if (r.ok) { f.reset(); st.textContent = 'Thank you! We read every one.'; }
          else { st.textContent = 'Something went wrong. Please email pathsofcuriosity@gmail.com.'; }
        })
        .catch(function() { st.textContent = 'Something went wrong. Please email pathsofcuriosity@gmail.com.'; })
        .then(function() { btn.disabled = false; });
    });
  })();
})();

// Path Finder trail: a winding dotted line through the stop markers (decorative)
(function () {
  function pfTrail() {
    document.querySelectorAll('.pf-trail').forEach(function (t) {
      var r = t.getBoundingClientRect();
      var m = [].slice.call(t.querySelectorAll('.pf-mk')).map(function (x) { var b = x.getBoundingClientRect(); return [b.left + b.width / 2 - r.left, b.top + b.height / 2 - r.top]; });
      if (!m.length) return;
      var d = 'M' + m[0][0] + ' ' + m[0][1];
      for (var i = 1; i < m.length; i++) {
        var a = m[i - 1], b = m[i], dy = b[1] - a[1], s = i % 2 ? -16 : 12;
        d += ' C' + (a[0] + s) + ' ' + (a[1] + dy * .35) + ' ' + (b[0] + s) + ' ' + (b[1] - dy * .35) + ' ' + b[0] + ' ' + b[1];
      }
      var svg = t.querySelector('svg.pf-line');
      svg.setAttribute('viewBox', '0 0 ' + r.width + ' ' + r.height);
      svg.querySelector('path').setAttribute('d', d);
    });
  }
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(pfTrail); else window.addEventListener('load', pfTrail);
  window.addEventListener('resize', pfTrail);
  window.addEventListener('beforeprint', pfTrail);
})();
