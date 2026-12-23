// Renders the class slide PDFs from class_slides.py. Usage: node tools/teach/render_slides.js /path/to/repo
const { chromium } = require('playwright'), path = require('path'), fs = require('fs');
(async () => {
  const repo = path.resolve(process.argv[2] || '.'), src = path.join(repo, 'tools', 'teach', '_build');
  const b = await chromium.launch();
  await Promise.all(fs.readdirSync(src).filter(f => /^slides_q\d.*\.html$/.test(f)).map(async f => {
    const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
    await p.goto('file://' + path.join(src, f)); await p.evaluate(() => document.fonts.ready);
    // text that leaves its slide, or runs into the footer or the box below it
    const bad = await p.evaluate(() => [...document.querySelectorAll('section')].flatMap((s, i) => {
      const r = s.getBoundingClientRect(), out = [], foot = s.querySelector('.foot, .legal');
      const lim = foot ? foot.getBoundingClientRect().top - r.top : 1080;
      for (const el of s.querySelectorAll('h1,h2,h3,p,li,td')) { if (el.closest('.foot,.legal,.side')) continue; const q = el.getBoundingClientRect(); if (q.bottom - r.top > lim || q.right - r.left > 1800) out.push(`slide ${i + 1}: ${el.textContent.slice(0, 40)}`); }
      const side = s.querySelector('.side'); if (side && side.children[0].getBoundingClientRect().bottom + 20 > side.children[1].getBoundingClientRect().top) out.push(`slide ${i + 1}: guest panel is too full`);
      // every line of text needs 4.5:1 contrast with the color behind it
      const lum = c => { const v = c.match(/[\d.]+/g).slice(0, 3).map(n => (n /= 255) <= .03928 ? n / 12.92 : ((n + .055) / 1.055) ** 2.4); return .2126 * v[0] + .7152 * v[1] + .0722 * v[2]; };
      for (const el of s.querySelectorAll('h1,h2,h3,p,li,td,th')) { let b = el; while (/rgba\(0, 0, 0, 0\)/.test(getComputedStyle(b).backgroundColor)) b = b.parentElement;
        const x = lum(getComputedStyle(el).color), y = lum(getComputedStyle(b).backgroundColor); if ((Math.max(x, y) + .05) / (Math.min(x, y) + .05) < 4.5) out.push(`slide ${i + 1}: low contrast: ${el.textContent.slice(0, 30)}`); }
      return out; }));
    const out = `Class_Slides_${f.replace('slides_q', 'Q').replace('.html', '.pdf')}`;
    await p.pdf({ path: path.join(repo, 'teach', out), preferCSSPageSize: true, printBackground: true, tagged: true, outline: true });
    console.log(out, bad.length ? 'CHECK ' + bad.join(' | ') : 'ok'); await p.close();
  }));
  await b.close();
})();
