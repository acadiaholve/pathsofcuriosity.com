// Career quiz (career-quiz.html). Everything happens on this page: answers are never sent, saved, counted or put in the address.
// The words, tags and points come from tools/guest-pages/career_quiz.py.
(function () {
  // Match a set of answers (one number per question) to guests and jobs. Also used by check_quiz.js.
  function match(data, picks) {
    var you = {};
    data.answers.forEach(function (q, i) { var t = q[picks[i]]; for (var k in t) you[k] = (you[k] || 0) + t[k]; });
    function score(tags) {
      var sum = 0, size = 0;
      for (var k in tags) { sum += tags[k] * (you[k] || 0); size += tags[k] * tags[k]; }
      return sum / Math.sqrt(size);
    }
    function ranked(list, value) {
      return Object.keys(list).map(function (s, i) { return { s: s, v: value(s), i: i }; })
        .sort(function (a, b) { return b.v - a.v || a.i - b.i; }).map(function (x) { return x.s; });
    }
    function top(names) { return Object.keys(names).sort(function (a, b) { return (you[b] || 0) - (you[a] || 0); })[0]; }

    var school = data.school[picks[data.answers.length]], any = school === 'any';
    var open = ranked(data.jobs, function (s) { return score(data.jobs[s].tags); })
      .filter(function (s) { return any || school.split(' ').indexOf(data.jobs[s].school) !== -1; });
    var jobs = open.slice(0, 5);
    if (any) {
      // Not sure about school: show at least two jobs on each side of a four-year degree
      var short = function (s) { return /none|some/.test(data.jobs[s].school); };
      [short, function (s) { return !short(s); }].forEach(function (kind) {
        var need = 2 - jobs.filter(kind).length;
        if (need > 0) jobs = jobs.slice(0, 5 - need).concat(open.slice(5).filter(kind).slice(0, need));
      });
    }
    // A guest who talked about one of these jobs moves up a little
    var guests = ranked(data.guests, function (s) {
      var bonus = 0;
      jobs.forEach(function (j, i) { if (data.jobs[j].guests.indexOf(s) !== -1) bonus = Math.max(bonus, 1.2 - i * 0.2); });
      return score(data.guests[s]) + bonus;
    }).slice(0, 3);
    return { topic: top(data.topics), way: top(data.ways), guests: guests, jobs: jobs, mix: any };
  }
  if (typeof module !== 'undefined') { module.exports = match; return; }

  var form = document.getElementById('cq-form');
  if (!form) return;
  var $ = function (id) { return document.getElementById(id); };
  var data = JSON.parse($('cq-data').textContent);
  var steps = [].slice.call(form.querySelectorAll('.cq-step')), at = 0;
  var store = $('cq-store'), quiz = $('cq-quiz'), result = $('cq-result');

  function picks() { return steps.map(function (s) { var r = s.querySelector('input:checked'); return r ? +r.value : -1; }); }
  function go(n, focus) {
    at = n;
    steps.forEach(function (s, i) { s.hidden = i !== n; });
    $('cq-back').hidden = n === 0;
    $('cq-next').textContent = n === steps.length - 1 ? 'See my results' : 'Next';
    $('cq-error').textContent = '';
    form.querySelector('.cq-bar span').style.width = (n + 1) / steps.length * 100 + '%';
    if (focus) { steps[n].querySelector('legend').focus({ preventScroll: true }); quiz.scrollIntoView(); }
  }
  function take(kind, slug, list) {
    var el = document.querySelector('[data-' + kind + '="' + slug + '"]');
    el.hidden = false; list.appendChild(el); return el;
  }
  function putBack() {
    document.querySelectorAll('#cq-result [data-guest], #cq-result [data-job], #cq-result [data-major]').forEach(function (el) {
      el.hidden = true; store.children[el.hasAttribute('data-guest') ? 0 : el.hasAttribute('data-job') ? 1 : 2].appendChild(el);
    });
  }
  // Majors that lead to the suggested jobs: one from each job first, then a second one. None if the answer about school was "no college".
  function majorsFor(jobs) {
    var school = data.school[picks()[data.answers.length]], out = [];
    if (!/any|college|grad/.test(school)) return out;
    for (var n = 0; n < 3; n++) jobs.forEach(function (j) { var g = (data.majors[j] || [])[n]; if (g && out.length < 5 && out.indexOf(g) === -1) out.push(g); });
    return out;
  }
  function show(focus) {
    var m = match(data, picks());
    putBack();
    $('cq-title').textContent = 'You like ' + data.topics[m.topic] + (/ and /.test(data.topics[m.topic]) ? ', plus ' : ' and ') + data.ways[m.way] + '.';
    var family = false;
    var name = function (j) { return store.querySelector('[data-job="' + j + '"] h4').textContent; };
    m.guests.forEach(function (g) {
      // Say why this guest: the jobs in the list below that came up in their interview
      var about = m.jobs.filter(function (j) { return data.jobs[j].guests.indexOf(g) !== -1; }).map(name);
      var why = store.querySelector('[data-guest="' + g + '"] .cq-why');
      why.hidden = !about.length;
      why.textContent = (about.length === 1 ? 'Job' : 'Jobs') + ' from this conversation: ' + about.join(', ') + '.';
    });
    m.guests.forEach(function (g, i) { if (take('guest', g, i ? $('cq-more') : $('cq-first')).hasAttribute('data-family')) family = true; });
    m.jobs.forEach(function (j) { take('job', j, $('cq-jobs')); });
    var majors = majorsFor(m.jobs);
    majors.forEach(function (g) { take('major', g, $('cq-majors')); });
    $('cq-majors-box').hidden = !majors.length;
    $('family-note').hidden = !family;
    $('cq-mix').hidden = !m.mix;
    quiz.hidden = true; result.hidden = false;
    if (focus) { $('cq-title').focus({ preventScroll: true }); result.scrollIntoView(); }
  }
  function backToQuiz() { putBack(); result.hidden = true; quiz.hidden = false; go(0, true); }

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    if (picks()[at] < 0) { $('cq-error').textContent = 'Pick one answer to go on. Your best guess is fine.'; return; }
    if (at < steps.length - 1) return go(at + 1, true);
    show(true);
  });
  form.addEventListener('change', function () { $('cq-error').textContent = ''; });
  $('cq-back').addEventListener('click', function () { go(at - 1, true); });
  $('cq-change').addEventListener('click', backToQuiz);
  $('cq-again').addEventListener('click', function () { form.reset(); backToQuiz(); });
  $('cq-print').addEventListener('click', function () { window.print(); });

  form.hidden = false; go(0);
  // Coming back from an episode with the Back button: some browsers refill the answers, so show the result again
  window.addEventListener('pageshow', function () {
    setTimeout(function () { if (result.hidden && picks().every(function (p) { return p >= 0; })) show(); }, 0);
  });
})();
