// Guest Bookshelf: open a guest's notes under their shelf, and filter by format.
(function () {
  var root = document.documentElement;
  root.classList.add('js');
  var groups = [].slice.call(document.querySelectorAll('.guest'));
  var status = document.getElementById('shelf-status'), allBtn = document.getElementById('open-all');
  var show = 'all', openAll = false, current = groups[Math.floor(Math.random() * groups.length)].dataset.guest; // a different guest's book is open on every visit

  var panels = {};
  groups.forEach(function (g) { panels[g.dataset.guest] = document.getElementById('open-' + g.dataset.guest); });
  function panel(g) { return panels[g.dataset.guest]; }

  // Put each open book right after the row its guest stands in, whatever the screen width.
  function place() {
    document.querySelectorAll('.shelves').forEach(function (shelf) {
      var gs = groups.filter(function (g) { return shelf.contains(g); });
      var books = gs.map(panel);
      books.forEach(function (p) { p.remove(); });
      var seen = gs.filter(function (g) { return !g.hidden; });
      var tops = seen.map(function (g) { return g.offsetTop; });
      var rows = {};
      seen.forEach(function (g, i) { (rows[tops[i]] = rows[tops[i]] || []).push(g); });
      Object.keys(rows).forEach(function (k) {
        var after = rows[k][rows[k].length - 1];
        rows[k].forEach(function (g) { after.after(panel(g)); after = panel(g); });
      });
      books.forEach(function (p) { if (!p.isConnected) shelf.appendChild(p); });
    });
  }

  function draw(move) {
    groups.forEach(function (g) {
      var on = !g.hidden && (openAll || g.dataset.guest === current);
      panel(g).hidden = !on;
      g.querySelectorAll('[aria-expanded]').forEach(function (b) { b.setAttribute('aria-expanded', on ? 'true' : 'false'); });
    });
    if (move) place();
  }

  function mark(id) {
    document.querySelectorAll('.is-picked').forEach(function (x) { x.classList.remove('is-picked'); });
    if (!id) return;
    var li = document.getElementById(id), b = document.querySelector('[data-item="' + id + '"]');
    if (li) li.classList.add('is-picked');
    if (b) b.classList.add('is-picked');
  }

  groups.forEach(function (g) {
    g.addEventListener('click', function (e) {
      var b = e.target.closest('button');
      if (!b) return;
      var item = b.dataset.item || '', id = g.dataset.guest, before = b.getBoundingClientRect().top;
      var again = current === id && (!item || b.classList.contains('is-picked'));
      if (!openAll) current = again ? null : id;
      mark(again ? '' : item);
      draw(false);
      // A book that closed higher up must not push this one off the screen.
      window.scrollBy(0, b.getBoundingClientRect().top - before);
    });
  });

  document.querySelectorAll('[data-show]').forEach(function (b) {
    b.addEventListener('click', function () {
      show = b.dataset.show;
      document.querySelectorAll('[data-show]').forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
      document.querySelectorAll('.library [data-format]').forEach(function (x) { x.hidden = show !== 'all' && x.dataset.format !== show; });
      document.querySelectorAll('.part').forEach(function (p) { p.hidden = !p.querySelector('li:not([hidden])'); });
      var n = 0;
      groups.forEach(function (g) { var c = g.querySelectorAll('.slot:not([hidden])').length; g.hidden = !c; n += c; });
      document.querySelectorAll('.case').forEach(function (c) {
        c.hidden = !c.querySelector('.guest:not([hidden])');
        document.querySelector('.jump a[href="#' + c.id + '"]').parentNode.hidden = c.hidden;
      });
      var cur = groups.filter(function (g) { return g.dataset.guest === current && !g.hidden; })[0];
      if (!cur) { cur = groups.filter(function (g) { return !g.hidden; })[0]; current = cur && cur.dataset.guest; }
      mark('');
      draw(true);
      status.textContent = show === 'all' ? 'Showing all ' + n + ' books, podcasts, articles and videos.' : 'Showing ' + n + ' ' + b.textContent.trim().toLowerCase() + '.';
    });
  });

  allBtn.addEventListener('click', function () {
    openAll = !openAll;
    allBtn.setAttribute('aria-pressed', openAll ? 'true' : 'false');
    draw(false);
  });

  draw(true);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(place);
  var w = window.innerWidth, t;
  window.addEventListener('resize', function () {
    if (window.innerWidth === w) return;
    w = window.innerWidth; clearTimeout(t); t = setTimeout(place, 120);
  });
})();
