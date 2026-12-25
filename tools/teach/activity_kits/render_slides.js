// Usage: node render_slides.js in.html out.pdf . Prints any slide whose text doesn't fit on paper.
const { chromium } = require('playwright');
(async () => {
  const [, , src, out] = process.argv, b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1280, height: 720 } });
  await p.goto('file://' + src); await p.evaluate(() => document.fonts.ready); await p.emulateMedia({ media: 'print' });
  const bad = await p.evaluate(() => [...document.querySelectorAll('.slide')].map((s, i) => s.scrollHeight > s.clientHeight + 1 ? i + 1 : 0).filter(Boolean));
  if (bad.length) console.log('TOO FULL on paper: ' + bad);
  await p.pdf({ path: out, preferCSSPageSize: true, printBackground: true, tagged: true, outline: true }); await b.close();
})();
