// Shared script for series, guest, episode and bookshelf pages.
// Counts clicks the same way as the home page (no personal data; honors Do Not Track / GPC).
(function () {
  var API_URL = 'https://script.google.com/macros/s/AKfycbxx3XSQqfJphHAlYJuCSwNcTiB9vhtq7hTjU6EWnKf6U5lJBnKbP6hYlgP_IoRNrUom2w/exec';
  function trackEvent(resource, action) {
    if (navigator.globalPrivacyControl || navigator.doNotTrack === '1') return;
    try { if (localStorage.getItem('poc-count-me-out') === '1') return; } catch (e) {} // our own devices: see count-me-out.html
    fetch(API_URL, { method: 'POST', mode: 'no-cors', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ resource: resource, action: action }) }).catch(function () {});
  }
  window.trackEvent = trackEvent;
  var page = document.body.getAttribute('data-page') || document.title;
  window.addEventListener('load', function () {
    trackEvent(page, 'arrival');
    var ok = ['flyer', 'newsletter', 'social', 'qr', 'email', 'youtube', 'linkedin', 'pathfinder'];
    var m = /[?&]src=([a-z0-9-]+)/i.exec(location.search);
    if (m && ok.indexOf(m[1].toLowerCase()) !== -1) trackEvent('Arrival', 'src-' + m[1].toLowerCase());
  });
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('[data-ep], [data-track]');
    if (!a) return;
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
        if (status) { var noun = status.getAttribute('data-noun') || 'items'; status.textContent = 'Showing ' + shown + ' ' + (shown === 1 ? noun.replace(/s$/, '') : noun) + '.'; }
      });
    });
  }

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
