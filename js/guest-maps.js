// Filters on guest-maps.html. Nothing is sent, saved or counted. Without this script every map shows.
(() => {
  const list = document.getElementById('gm'), box = document.getElementById('gm-filters'), said = document.getElementById('gm-said');
  if (!list || !box) return;
  const all = [...list.children], on = { first: '', ways: '' };
  const show = () => {
    let n = 0;
    all.forEach(li => { const ok = (!on.first || li.dataset.first === on.first) && (!on.ways || li.dataset.ways.split(' ').includes(on.ways)); li.hidden = !ok; if (ok) n++; });
    said.textContent = n ? `Showing ${n} ${n === 1 ? 'map' : 'maps'}.` : 'No guest fits both yet. Try “Any” in one row.';
  };
  box.addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b) return;
    const row = b.closest('[data-row]'); on[row.dataset.row] = b.dataset.k;
    row.querySelectorAll('button').forEach(x => x.setAttribute('aria-pressed', x === b));
    show();
  });
  box.hidden = false; show();
})();
