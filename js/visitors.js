// The guessing rounds on who-does-the-job.html and the question card on talk-at-home.html. Nothing is sent, saved or counted.
(() => {
  const box = document.getElementById('v-rounds');
  if (box) {
    const r = [...box.querySelectorAll('details')], bar = document.getElementById('v-step'), at = document.getElementById('v-at'), next = document.getElementById('v-next');
    let i = 0;
    const show = () => { r.forEach((d, k) => { d.hidden = k !== i; d.open = false; }); at.textContent = `${i + 1} of ${r.length}`; next.textContent = i + 1 < r.length ? 'Next one' : 'Start over'; };
    next.addEventListener('click', () => { i = (i + 1) % r.length; show(); r[i].querySelector('summary').focus(); });
    box.classList.add('live'); bar.hidden = false; show();
  }
  const card = document.getElementById('v-card');
  if (card) {
    const all = [...document.querySelectorAll('.v-moments li li')].map(x => [x.closest('.v-moments > li').querySelector('h3').textContent, x.textContent]), when = document.getElementById('v-when'); let left = [];
    const deal = () => { if (!left.length) left = all.filter(q => q[1] !== card.textContent).sort(() => Math.random() - .5); [when.textContent, card.textContent] = left.pop(); };
    document.getElementById('v-deal').hidden = false; deal(); document.getElementById('v-more').addEventListener('click', deal);
  }
})();
