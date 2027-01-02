// Career library: search and the "how much school" filter on careers.html, and the print button on job pages.
// Searches stay on the page and are never sent anywhere.
(function () {
  document.querySelectorAll('[data-print]').forEach(function (b) { b.addEventListener('click', function () { window.print(); }); });
  // "What AI is changing": guess, then read the answer. Picks stay on the page.
  var ai = document.querySelector('.ai-g');
  if (ai) {
    var items = [].slice.call(ai.children), all = document.querySelector('.ai-all'), allB = all.querySelector('button');
    var done = function (li, pick) {
      li.classList.add('done');
      li.querySelectorAll('.ai-o button').forEach(function (b) {
        b.setAttribute('aria-disabled', 'true');
        if (b.hasAttribute('data-ok')) { b.classList.add('ok'); b.setAttribute('aria-label', b.textContent + ', right answer'); }
        else if (b === pick) { b.classList.add('bad'); b.setAttribute('aria-label', b.textContent + ', not the answer'); }
      });
      if (items.every(function (x) { return x.classList.contains('done'); })) allB.textContent = 'Guess again';
    };
    ai.classList.add('on');
    document.querySelector('.ai-how').hidden = all.hidden = false;
    items.forEach(function (li) {
      li.querySelector('.ai-o').hidden = false;
      li.querySelectorAll('.ai-o button').forEach(function (b) { b.addEventListener('click', function () { if (!li.classList.contains('done')) done(li, b); }); });
    });
    allB.addEventListener('click', function () {
      if (items.some(function (x) { return !x.classList.contains('done'); })) { items.forEach(function (x) { if (!x.classList.contains('done')) done(x); }); return; }
      items.forEach(function (x) { x.classList.remove('done'); x.querySelectorAll('.ai-o button').forEach(function (b) { b.classList.remove('ok', 'bad'); b.removeAttribute('aria-disabled'); b.removeAttribute('aria-label'); }); });
      allB.textContent = 'Show all answers';
    });
  }
  var box = document.getElementById('job-search');
  if (!box) return;
  var buttons = [].slice.call(document.querySelectorAll('.job-filters button'));
  var jobs = [].slice.call(document.querySelectorAll('.job')), groups = document.querySelectorAll('.job-group');
  var status = document.getElementById('job-status'), school = 'all';
  function show() {
    var words = box.value.toLowerCase().split(/\s+/).filter(Boolean), n = 0;
    jobs.forEach(function (j) {
      var text = j.getAttribute('data-find');
      var on = (school === 'all' || j.getAttribute('data-school') === school) && words.every(function (w) { return text.indexOf(w) !== -1; });
      j.hidden = !on; if (on) n++;
    });
    groups.forEach(function (g) { if (g.querySelector('.job')) g.hidden = !g.querySelector('.job:not([hidden])'); });
    status.textContent = n ? 'Showing ' + n + (n === 1 ? ' job.' : ' jobs.') : 'No jobs match. Try a shorter word, or choose All jobs.';
  }
  function choose(k) {
    school = k;
    buttons.forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-school') === k ? 'true' : 'false'); });
    show();
  }
  buttons.forEach(function (b) { b.addEventListener('click', function () { choose(b.getAttribute('data-school')); }); });
  box.addEventListener('input', show);
  function fromLink() { if (location.hash === '#no-degree') choose('none'); }
  window.addEventListener('hashchange', fromLink);
  show(); fromLink();
})();
