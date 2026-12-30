// The "Dark view" / "Light view" button at the top of every page. Pages open in the light view. The light colors are made by tools/guest-pages/light_view.py.
// The choice travels in the page address (?view=dark), added to our own links as they are used. Nothing is saved, sent or counted.
(function () {
  var root = document.documentElement, btn = document.querySelector('.view-btn');
  function light() { return root.getAttribute('data-view') === 'light'; }
  function mark(url) { if (light()) url.searchParams.delete('view'); else url.searchParams.set('view', 'dark'); return url; }
  // An address on this site, with the choice added. Files such as PDFs are left alone.
  window.viewLink = function (href) {
    var u = new URL(href, location.href);
    return u.origin === location.origin && /(\/|\.html)$/.test(u.pathname) && (!light() || u.searchParams.has('view')) ? mark(u).href : href;
  };
  function onLink(e) {
    var a = e.target.closest && e.target.closest('a[href]'); if (!a) return;
    var h = a.getAttribute('href');
    if (h.charAt(0) === '#' || /^(mailto|tel|javascript):/i.test(h)) return;
    var n = window.viewLink(h); if (n !== h) a.setAttribute('href', n);
  }
  ['click', 'auxclick', 'contextmenu'].forEach(function (t) { document.addEventListener(t, onLink, true); document.addEventListener(t, onLink); }); // twice, because some games pick their link on the click itself
  if (!btn) return;
  btn.addEventListener('click', function () {
    if (light()) root.removeAttribute('data-view'); else root.setAttribute('data-view', 'light');
    try { history.replaceState(history.state, '', mark(new URL(location.href)).href); } catch (e) {}
  });
})();
