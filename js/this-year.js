// What to try this year (this-year.html): show one grade, keep a list of ticked ideas to print. Nothing is sent, saved or counted.
(() => {
  const $ = id => document.getElementById(id), tabs = $('ty'); if (!tabs) return;
  const btns = [...tabs.querySelectorAll('button')], years = [...document.querySelectorAll('.ty-y')], list = $('ty-p');
  const open = (g, move) => {
    btns.forEach(b => b.setAttribute('aria-pressed', String(b.dataset.g === g)));
    years.forEach(y => { y.hidden = y.id !== 'grade-' + g; });
    if (move) $('grade-' + g).querySelector('h3').focus({ preventScroll: true });
  };
  const draw = () => {
    const on = [...document.querySelectorAll('.ty-i input:checked')];
    list.replaceChildren(...on.map(c => { const li = document.createElement('li'); li.textContent = c.parentElement.textContent.trim(); return li; }));
    $('ty-n').textContent = !on.length ? 'Nothing yet. Tick one or two things above.' : on.length === 1 ? 'One thing. That’s a good start.' : on.length < 4 ? `${on.length} things. Which one comes first?` : `${on.length} things. That’s a lot, so circle the one you’ll do first.`;
    $('ty-b').hidden = !on.length;
    if (on.length) $('ty-go').href = 'my-plan.html#step-' + on[0].value;
  };
  tabs.hidden = false; $('ty-l').hidden = false;
  btns.forEach(b => b.addEventListener('click', () => open(b.dataset.g, true)));
  document.querySelectorAll('.ty-i input').forEach(c => c.addEventListener('change', draw));
  $('ty-print').addEventListener('click', () => window.print());
  const go = () => { const m = /^#grade-(9|10|11|12)$/.exec(location.hash); open(m ? m[1] : '9'); };
  addEventListener('hashchange', go); go(); draw();
})();
