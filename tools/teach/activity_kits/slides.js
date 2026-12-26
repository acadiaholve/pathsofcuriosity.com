(function () {
  var $ = function (id) { return document.getElementById(id); }, S = [].slice.call(document.querySelectorAll('.slide')), at = 0;
  document.documentElement.className = 'js';
  function show(i, focus) {
    at = Math.max(0, Math.min(S.length - 1, i));
    S.forEach(function (s, j) { s.classList.toggle('on', j === at); });
    $('where').textContent = (at + 1) + ' of ' + S.length;
    $('prev').disabled = at === 0; $('next').disabled = at === S.length - 1;
    scrollTo(0, 0);
    if (focus) { S[at].querySelector('h1,h2').focus(); history.replaceState(null, '', '#s' + (at + 1)); }
  }
  $('prev').onclick = function () { show(at - 1, true); };
  $('next').onclick = function () { show(at + 1, true); };
  document.addEventListener('keydown', function (ev) {
    if (ev.altKey || ev.ctrlKey || ev.metaKey) return;
    if (ev.key === 'ArrowRight' || ev.key === 'PageDown') { ev.preventDefault(); show(at + 1, true); }
    if (ev.key === 'ArrowLeft' || ev.key === 'PageUp') { ev.preventDefault(); show(at - 1, true); }
  });
  // One timer for the whole deck, so it keeps running when the slide changes.
  var T = null, tick = null;
  function left() { return T.end ? Math.max(0, T.end - Date.now()) : T.rest; }
  function draw() {
    var ms = left(), sec = Math.ceil(ms / 1000), label = T.name;
    if (T.phases && sec > 0) {
      var gone = (T.total - ms) / 60000, sum = 0, n = 0;
      while (n < T.phases.length - 1 && gone >= sum + T.phases[n][0]) { sum += T.phases[n][0]; n++; }
      label = 'Now: ' + T.phases[n][1];
      if (T.n !== n) { T.n = n; $('say').textContent = label; [].forEach.call(T.list, function (li, j) { li.classList.toggle('now', j === n); }); }
    }
    $('what').textContent = label;
    $('left').textContent = sec > 0 ? Math.floor(sec / 60) + ':' + ('0' + sec % 60).slice(-2) : 'Time’s up';
    if (sec === 0 && !T.done) { T.done = true; T.end = 0; T.rest = 0; clearInterval(tick); $('clock').className = 'done'; $('pause').hidden = true; $('say').textContent = T.name + ': time’s up'; clear(); }
  }
  function clear() { if (T && T.list) [].forEach.call(T.list, function (li) { li.classList.remove('now'); }); }
  function go() { clearInterval(tick); T.end = Date.now() + T.rest; tick = setInterval(draw, 250); draw(); }
  [].forEach.call(document.querySelectorAll('[data-min]'), function (b) {
    b.onclick = function () {
      clear();
      var p = b.getAttribute('data-phases'), ms = b.getAttribute('data-min') * 60000;
      T = { name: b.getAttribute('data-name'), total: ms, rest: ms, end: 0, n: -1, list: p ? b.closest('.slide').querySelectorAll('.order li') : [],
        phases: p && p.split('|').map(function (x) { x = x.split('~'); return [+x[0], x[1]]; }) };
      $('clock').hidden = false; $('clock').className = ''; $('pause').hidden = false; $('pause').textContent = 'Pause';
      $('say').textContent = T.name + ' timer started'; go();
    };
  });
  $('pause').onclick = function () {
    if (T.end) { T.rest = left(); T.end = 0; clearInterval(tick); $('pause').textContent = 'Resume'; } else { $('pause').textContent = 'Pause'; go(); }
  };
  $('stop').onclick = function () { clearInterval(tick); clear(); T = null; $('clock').hidden = true; $('next').focus(); };
  show((parseInt(location.hash.slice(2), 10) || 1) - 1, false);
})();
