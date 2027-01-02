// Draws a student's own map on my-map.html as they type. Nothing is sent, saved or counted.
(() => {
  const $ = id => document.getElementById(id), box = $('mm'), form = $('mm-form');
  if (!box || !form) return;
  const stops = [...form.querySelectorAll('.mm-stop')], list = $('mm-list'), said = $('mm-said'), MIN = 2;
  let n = stops.filter(s => !s.hidden).length;
  const val = id => $(id).value.trim();
  const started = () => [...form.querySelectorAll('input')].some(x => x.value.trim());
  const show = () => {
    // Before the first word is typed, the card shows an example. After that, it only shows the student's own words.
    const own = started(), name = val('mm-name');
    $('mm-who').textContent = name ? `${name}’s map` : own ? 'My map' : 'Sam’s map';
    list.replaceChildren();
    stops.slice(0, n).forEach((s, i) => {
      const w = val('mm-w' + i) || (own ? '' : $('mm-w' + i).placeholder), y = val('mm-y' + i) || (own ? '' : $('mm-y' + i).placeholder), l = $('mm-l' + i).value || (own ? '' : ['Spark', 'Turn', ''][i] || '');
      if (!w && !y) return;
      const li = document.createElement('li');
      if (w) { const b = document.createElement('strong'); b.textContent = w; li.append(b); }
      if (l) { const b = document.createElement('b'); b.textContent = l; li.append(' ', b); }
      if (y) { const p = document.createElement('span'); p.textContent = y; li.append(p); }
      list.append(li);
    });
    const next = val('mm-next') || (own ? '' : $('mm-next').placeholder);
    $('mm-then').textContent = next; $('mm-then').parentElement.hidden = !next;
    $('mm-add').disabled = n >= stops.length; $('mm-less').disabled = n <= MIN;
    said.textContent = '';
  };
  form.hidden = false; box.classList.remove('plain'); $('mm-row').hidden = false;
  form.addEventListener('input', show); form.addEventListener('submit', e => e.preventDefault());
  $('mm-add').addEventListener('click', () => { if (n >= stops.length) return; stops[n++].hidden = false; show(); $('mm-w' + (n - 1)).focus(); });
  $('mm-less').addEventListener('click', () => {
    if (n <= MIN) return;
    const i = n - 1;
    if (val('mm-w' + i) || val('mm-y' + i)) { said.textContent = `Stop ${n} has words in it. Clear them first if you want to take it off.`; return; }
    $('mm-l' + i).value = ''; stops[--n].hidden = true; show();
  });
  $('mm-print').addEventListener('click', () => {
    if (!list.children.length || !started()) { $('mm-w0').focus(); said.textContent = 'Fill in at least one stop first, or print the blank map below.'; return; }
    window.print();
  });
  show();
})();
