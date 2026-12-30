// The Explore menu. It opens without this file; this closes it with Escape, a click elsewhere or by tabbing past it, and marks the page you are on.
(function () {
  document.querySelectorAll('details.xp').forEach(function (d) {
    var s = d.querySelector('summary');
    // In the phone menu it opens in place, so it stays open until it is tapped again
    function floats() { return getComputedStyle(d.querySelector('.xp-panel')).position === 'absolute'; }
    d.querySelectorAll('a').forEach(function (a) {
      if (a.pathname === location.pathname && !a.hash) a.setAttribute('aria-current', 'page');
      a.addEventListener('click', function () { d.open = false; });
    });
    document.addEventListener('keydown', function (e) {
      if (e.key !== 'Escape' || !d.open || !(d.contains(document.activeElement) || floats())) return;
      e.stopPropagation(); d.open = false; s.focus();
    }, true);
    document.addEventListener('click', function (e) { if (d.open && floats() && !d.contains(e.target)) d.open = false; });
    d.addEventListener('focusout', function (e) { if (d.open && floats() && e.relatedTarget && !d.contains(e.relatedTarget)) d.open = false; });
  });
})();
