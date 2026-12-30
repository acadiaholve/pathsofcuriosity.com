// Fills in the example email on email-someone.html as a student types. Nothing is sent, saved or counted.
(() => {
  const box = document.getElementById('v-mail'), form = document.getElementById('v-form');
  if (!box || !form) return;
  const $ = id => document.getElementById(id), letter = $('v-letter'), said = $('v-said');
  const start = {}; letter.querySelectorAll('[data-f]').forEach(m => { start[m.dataset.f] = m.textContent; });
  const ideas = [...document.querySelectorAll('.v-swap .yes span:last-child')].map(x => x.textContent.trim());
  let at = 0;
  const show = () => {
    letter.querySelectorAll('[data-f]').forEach(m => { m.textContent = $('v-' + m.dataset.f).value.trim().replace(/[.\s]+$/, m.dataset.f === 'q' || m.dataset.f === 'to' ? '$&' : '') || start[m.dataset.f]; });
    const call = $('v-call').checked;
    letter.querySelectorAll('[data-ask]').forEach(p => { p.hidden = (p.dataset.ask === 'call') !== call; });
    said.textContent = '';
  };
  form.hidden = false; box.classList.remove('plain'); $('v-copyrow').hidden = false;
  form.addEventListener('input', show); form.addEventListener('submit', e => e.preventDefault());
  $('v-idea').addEventListener('click', () => { $('v-q').value = ideas[at++ % ideas.length]; show(); });
  $('v-copy').addEventListener('click', async () => {
    const empty = ['to', 'field', 'found', 'q', 'me'].filter(k => !$('v-' + k).value.trim());
    if (empty.length) { $('v-' + empty[0]).focus(); said.textContent = 'Fill in every box first, so no example words are left in.'; return; }
    const text = [...letter.querySelectorAll('p')].filter(p => !p.hidden).map(p => p.innerText.trim()).join('\n\n');
    try { await navigator.clipboard.writeText(text); said.textContent = 'Copied. Paste it into your email, then read it once more.'; }
    catch { const r = document.createRange(); r.selectNodeContents(letter); const s = getSelection(); s.removeAllRanges(); s.addRange(r); said.textContent = 'The email is selected. Press Ctrl+C, or Cmd+C on a Mac.'; }
  });
  show();
})();
