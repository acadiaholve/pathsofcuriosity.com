// A student's plan on one page (my-plan.html). my-plan.html#electrician starts with a job, #step-aaron-klein with a next step.
// Nothing typed or picked is sent, saved or counted.
(() => {
  const $ = id => document.getElementById(id), box = $('mp'); if (!box) return;
  const D = JSON.parse($('mp-d').textContent), form = $('mp-form'), said = $('mp-said'), v = k => $('mp-' + k).value.trim();
  const SAM = { name: 'Sam', like: 'Fixing things', job: 'electrician', way: 'apprenticeship', step: 'job', when: 'Before spring break', ask: 'My shop teacher' };
  const started = () => [...form.elements].some(x => x.value.trim());
  const draw = () => {
    const own = started(), g = k => own ? v(k) : SAM[k] || '', job = D.jobs[g('job')], way = D.ways[g('way')], s = g('step'), rows = [], sj = $('mp-sj');
    sj.hidden = sj.disabled = !v('job'); if (sj.disabled && own && s === 'job') { $('mp-step').value = ''; return draw(); }
    $('mp-ow').hidden = v('step') !== 'own';
    if (g('like')) rows.push(['I like', g('like')]);
    if (job) rows.push(['A job to look into', job[0], [job[1] && 'Typical pay: ' + job[1], 'Usual schooling: ' + job[2]].filter(Boolean)]);
    if (way) rows.push(['A way in', way[0], [way[1]]]);
    const step = s === 'own' ? g('own') : s === 'job' ? job && job[3] : D.steps[s];
    if (step) rows.push(['My next step', step]);
    if (g('when')) rows.push(['When', g('when')]);
    if (g('ask')) rows.push(['Who could help', g('ask')]);
    $('mp-ex').textContent = own ? 'Paths of Curiosity' : 'Example';
    $('mp-who').textContent = g('name') ? g('name') + '’s plan' : 'My plan';
    $('mp-dl').replaceChildren(...rows.flatMap(r => {
      const a = document.createElement('dt'), b = document.createElement('dd'), t = document.createElement('strong');
      a.textContent = r[0]; t.textContent = r[1]; b.append(t);
      (r[2] || []).forEach(x => { const p = document.createElement('span'); p.textContent = x; b.append(p); });
      return [a, b];
    }));
    said.textContent = '';
  };
  const go = () => {
    const h = location.hash.slice(1), s = h.replace(/^step-/, '');
    if (Object.hasOwn(D.jobs, h)) $('mp-job').value = h; else if (h !== s && Object.hasOwn(D.steps, s)) $('mp-step').value = s;
    draw();
  };
  form.hidden = false; box.classList.remove('plain'); $('mp-row').hidden = false;
  form.addEventListener('input', draw); form.addEventListener('change', draw); form.addEventListener('submit', e => e.preventDefault());
  $('mp-print').addEventListener('click', () => {
    if (!started()) { said.textContent = 'Fill in at least one thing first, or print the blank plan below.'; $('mp-name').focus(); return; }
    window.print();
  });
  $('mp-clear').addEventListener('click', () => { form.reset(); draw(); said.textContent = 'Cleared.'; $('mp-name').focus(); });
  addEventListener('hashchange', go); go();
})();
