// Renders the Career Day pages made by build.py. Prints the poster's form boxes as JSON; layout and contrast problems go to stderr.
const { chromium } = require('playwright'), path = require('path'), fs = require('fs');
(async () => {
  const [src, out] = process.argv.slice(2), b = await chromium.launch(), fields = {};
  const todo = fs.readdirSync(src).filter(f => /^cd_.*\.html$/.test(f)), one = async f => {
    const slides = f.includes('Slides'), p = await b.newPage({ viewport: slides ? { width: 1920, height: 1080 } : { width: 816, height: 1056 } });
    await p.goto('file://' + path.join(src, f)); await p.emulateMedia({ media: 'print' }); await p.evaluate(() => document.fonts.ready);
    const bad = await p.evaluate(() => [...document.querySelectorAll('.pg, section')].flatMap((s, i) => {
      const r = s.getBoundingClientRect(), o = [], ft = s.querySelector('footer, .foot, .legal'), H = s.tagName === 'SECTION' ? 1080 : 1056, W = s.tagName === 'SECTION' ? 1920 : 816;
      const top = ft.getBoundingClientRect().top, say = (m, el) => o.push(`page ${i + 1}: ${m}: ${el.textContent.trim().slice(0, 40)}`);
      if (s.scrollHeight > H + 1 || ft.getBoundingClientRect().bottom - r.top > H - 20) say('page too full', ft);
      const lum = c => { const v = c.match(/[\d.]+/g).slice(0, 3).map(n => (n /= 255) <= .03928 ? n / 12.92 : ((n + .055) / 1.055) ** 2.4); return .2126 * v[0] + .7152 * v[1] + .0722 * v[2]; };
      let low = 0;
      for (const el of s.querySelectorAll('h1,h2,h3,p,li,td,th')) {
        const q = el.getBoundingClientRect(); if (!ft.contains(el)) { low = Math.max(low, q.bottom); if (q.bottom > top + 1) say('runs into the footer', el); } if (q.right - r.left > W - 40) say('too wide', el);
        let g = el; while (g.parentElement && /rgba\(0, 0, 0, 0\)/.test(getComputedStyle(g).backgroundColor)) g = g.parentElement;
        const bg = getComputedStyle(g).backgroundColor, x = lum(getComputedStyle(el).color), y = /rgba\(0, 0, 0, 0\)/.test(bg) ? 1 : lum(bg); if ((Math.max(x, y) + .05) / (Math.min(x, y) + .05) < 4.5) say('low contrast', el);
      }
      o.push(`page ${i + 1}: ${Math.round(top - low)}px spare`); return o; }));
    const name = f.slice(3, -5);
    await p.pdf({ path: path.join(out, name.replace('~', '/') + '.pdf'), preferCSSPageSize: true, printBackground: true, tagged: true, outline: true });
    fields[name] = await p.evaluate(() => [...document.querySelectorAll('[data-field]')].map(d => { const r = d.getBoundingClientRect(); return [d.dataset.field, r.left, r.top, r.right, r.bottom]; }));
    console.error(name, bad.join(' | ')); await p.close();
  };
  await Promise.all([1, 2, 3, 4, 5, 6].map(async () => { while (todo.length) await one(todo.shift()); }));
  await b.close(); console.log(JSON.stringify(fields));
})();
