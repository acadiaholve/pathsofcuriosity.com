// Find something to use (find.html): filter by kind, who it's for and subject. Picks stay on the page and are never sent anywhere.
// A link can open it filtered: find.html#clip, find.html#handout-c, find.html#class-t-history
(function () {
  var box = document.getElementById('f-box'); if (!box) return;
  var items = [].slice.call(document.querySelectorAll('.f-list > li')), kinds = [].slice.call(box.querySelectorAll('[data-k]')), who = [].slice.call(box.querySelectorAll('[name=f-who]')),
    sub = document.getElementById('f-s'), n = document.getElementById('f-n'), x = document.getElementById('f-x'), more = document.getElementById('f-more'), FIRST = 9, kind = '', all = false;
  function w() { return who.filter(function (r) { return r.checked; })[0].value; }
  function show() {
    var s = sub.value, p = w(), hit = [], exact = [];
    items.forEach(function (li) {
      var subs = li.getAttribute('data-s');
      var ok = (!kind || li.getAttribute('data-k') === kind) && (!p || li.getAttribute('data-w').indexOf(p) > -1) && (!s || !subs || subs.split(' ').indexOf(s) > -1);
      li.hidden = true; if (ok) { hit.push(li); if (subs) exact.push(li); }
    });
    hit.forEach(function (li, i) { li.hidden = !all && i >= FIRST; });
    kinds.forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-k') === kind ? 'true' : 'false'); });
    n.textContent = hit.length ? hit.length + (hit.length === 1 ? ' thing fits.' : ' things fit.') : 'Nothing fits all of that yet. Try any subject.';
    more.hidden = all || hit.length <= FIRST; more.textContent = 'Show all ' + hit.length;
    x.hidden = !kind && !p && !s;
  }
  function fresh() { all = false; show(); }
  kinds.forEach(function (b) { b.addEventListener('click', function () { var k = b.getAttribute('data-k'); kind = kind === k ? '' : k; fresh(); }); });
  who.forEach(function (r) { r.addEventListener('change', fresh); }); sub.addEventListener('change', fresh);
  more.addEventListener('click', function () { var first = items.filter(function (li) { return !li.hidden; }).length; all = true; show(); var l = items.filter(function (li) { return !li.hidden; })[first]; if (l) l.querySelector('a').focus(); });
  x.addEventListener('click', function () { kind = ''; who[0].checked = true; sub.value = ''; fresh(); kinds[0].focus(); });
  function go() {
    var p = location.hash.slice(1).split('-'); if (!p[0] || !kinds.some(function (b) { return b.getAttribute('data-k') === p[0]; })) return;
    kind = p.shift(); who.forEach(function (r) { r.checked = r.value === (p[0] === 't' || p[0] === 'c' ? p[0] : ''); }); if (p[0] === 't' || p[0] === 'c') p.shift();
    sub.value = p.join('-'); if (sub.selectedIndex < 0) sub.value = ''; fresh();
  }
  window.addEventListener('hashchange', go); box.hidden = false; show(); go();
})();
