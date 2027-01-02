// Compare two jobs (compare-jobs.html). Everything is on the page already. Nothing picked is sent, saved or counted.
(function () {
  var box = document.getElementById('cj'); if (!box) return;
  var D = JSON.parse(document.getElementById('cj-d').textContent), s = [document.getElementById('cj-1'), document.getElementById('cj-2')], out = document.getElementById('cj-o'), say = document.getElementById('cj-say'), keys = Object.keys(D);
  var esc = function (t) { return String(t).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
  function list(a) { return '<ul class="v-list">' + a.map(function (x) { return '<li>' + esc(x) + '</li>'; }).join('') + '</ul>'; }
  var rows = [
    ['What you might do', function (j) { return list(j.day); }],
    ['Typical pay', function (j) { return j.pay ? '<p><strong class="cj-big">' + j.pay + '</strong></p><p>One in ten earns ' + j.low + ' or less, and one in ten earns ' + j.high + ' or more.</p>' : '<p>No official figure yet.</p>'; }],
    ['Usual schooling', function (j) { return '<p>' + esc(j.school) + '</p>'; }],
    ['Ways in', function (j) { return list(j.ways); }],
    ['Outlook', function (j) { return j.out ? '<p><strong>' + j.out + '</strong></p><p>About ' + j.open + ' openings a year, ' + j.years + '.</p>' : '<p>No official figure yet.</p>'; }],
    ['One thing AI is changing', function (j) { return '<p>' + esc(j.q) + '</p><p><strong>' + esc(j.a) + '</strong></p>'; }],
    ['Try this', function (j) { return '<p>' + esc(j.try_) + '</p>'; }]];
  function draw(loud) {
    var k = s.map(function (x) { return x.value; }), J = k.map(function (x) { return D[x]; });
    if (k[0] === k[1]) { out.innerHTML = '<p class="cj-same">That’s the same job twice. Pick a different one.</p>'; if (loud) say.textContent = 'That’s the same job twice.'; return; }
    out.innerHTML = '<div class="cj-h">' + J.map(function (j, i) { return '<div><h3><a href="careers/' + k[i] + '.html">' + esc(j.n) + '</a></h3><p>' + esc(j.what) + '</p></div>'; }).join('') + '</div>' +
      rows.map(function (r) { return '<section class="cj-row"><h3>' + r[0] + '</h3><div class="cj-c">' + J.map(function (j) { return '<div><h4>' + esc(j.n) + '</h4>' + r[1](j) + '</div>'; }).join('') + '</div></section>'; }).join('');
    if (loud) say.textContent = 'Showing ' + J[0].n + ' and ' + J[1].n + '.';
  }
  function set(a, b, loud) { if (!D[a]) a = keys[0]; if (!D[b] || b === a) b = D[a].near[0]; s[0].value = a; s[1].value = b; draw(loud); }
  function rnd() { return keys[Math.random() * keys.length | 0]; }
  s.forEach(function (x) { x.addEventListener('change', function () { draw(true); }); });
  box.querySelectorAll('[data-pair]').forEach(function (b) { b.addEventListener('click', function () { var p = b.getAttribute('data-pair').split('+'); set(p[0], p[1], true); }); });
  document.getElementById('cj-r').addEventListener('click', function () { var a = rnd(), b; do b = rnd(); while (a === b); set(a, b, true); });
  function go() { var h = location.hash.slice(1).split('+'); if (h[0] && D[h[0]]) set(h[0], h[1]); else set('electrician', 'electrical-engineer'); }
  window.addEventListener('hashchange', go); box.hidden = false; go();
})();
