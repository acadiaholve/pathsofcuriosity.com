// Render every Path Finder card HTML in <repo>/path-finder to PDF and report any overflow.
// Usage: node render_pdfs.js /path/to/repo [pngDir]
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const repo = path.resolve(process.argv[2] || '.'), pngDir = process.argv[3];
  const dir = path.join(repo, 'path-finder');
  const files = fs.readdirSync(dir).filter(f => f.endsWith('.html'));
  const b = await chromium.launch();
  let bad = 0;
  for (const f of files) {
    const p = await b.newPage({ deviceScaleFactor: 1 });
    await p.goto('file://' + path.join(dir, f));
    await p.evaluate(() => document.fonts.ready);
    const over = await p.evaluate(() => [...document.querySelectorAll('.card')].map(c => c.scrollHeight - c.clientHeight));
    if (over.some(x => x > 0)) { bad++; console.log('OVERFLOW', f, over); }
    if (pngDir && !f.includes('low-ink')) {
      const cards = await p.$$('.card');
      await cards[0].screenshot({ path: path.join(pngDir, f.replace('.html', '-front.png')) });
      await cards[1].screenshot({ path: path.join(pngDir, f.replace('.html', '-back.png')) });
    }
    await p.emulateMedia({ media: 'print' });
    await p.pdf({ path: path.join(dir, f.replace('.html', '.pdf')), width: '4in', height: '6in', printBackground: true, preferCSSPageSize: true, tagged: true });
    await p.close();
  }
  await b.close();
  console.log(files.length, 'cards rendered,', bad, 'with overflow');
})();
