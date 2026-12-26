// Usage: node render_kit.js in.html out.pdf . Prints any page whose text doesn't fit.
const { chromium } = require('playwright');
(async () => {
  const [, , src, out, phone] = process.argv, b = await chromium.launch(), p = await b.newPage({ viewport: { width: 816, height: 1056 } });
  await p.goto('file://' + src); await p.evaluate(() => document.fonts.ready);
  const r = await p.evaluate(() => [...document.querySelectorAll('.page')].map((s, i) => {
    const m = s.querySelector('main'), box = m.getBoundingClientRect(), kids = [...m.querySelectorAll('*')].map(x => x.getBoundingClientRect().bottom);
    const cards = [...s.querySelectorAll('.card,.role')].filter(c => c.scrollHeight > c.clientHeight + 1 || c.lastElementChild.getBoundingClientRect().bottom > c.getBoundingClientRect().bottom - 8).map(c => c.querySelector('h3').textContent);
    const wide = [...s.querySelectorAll('main *')].some(x => x.getBoundingClientRect().right > s.getBoundingClientRect().right - 20);
    if (wide) cards.push('TOO WIDE'); return { page: i + 1, spareIn: +((box.bottom - Math.max(...kids)) / 96).toFixed(2), cards }; }));
  if (!phone) console.log(r.map(x => `${x.page}:${x.spareIn}${x.cards.length ? ' FULL ' + x.cards : ''}`).join('  '));
  await p.pdf({ path: out, preferCSSPageSize: true, printBackground: true, tagged: true, outline: true });
  await b.close();
})();
