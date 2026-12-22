// Make one printable PDF per series with all six low-ink Path Finders, two cards to a letter page.
// Run after render_pdfs.js. Usage: node tools/teach/render_class_sets.js /path/to/repo
// Front pages alternate with back pages, and each back page swaps its two cards, so the cards
// line up when printed double-sided on the short edge.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const repo = path.resolve(process.argv[2] || '.'), dir = path.join(repo, 'path-finder'), out = path.join(repo, 'teach');
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch();
  for (const q of [1, 2, 3, 4]) {
    const files = fs.readdirSync(dir).filter(f => f.startsWith(`q${q}-`) && f.endsWith('_low-ink.html')).sort();
    const cards = files.map(f => {
      const s = fs.readFileSync(path.join(dir, f), 'utf8');
      return { css: s.match(/<style>([\s\S]*?)<\/style>/)[1], js: s.match(/<script>[\s\S]*?<\/script>/)[0], sides: s.match(/<section class="card (?:front|back)"[\s\S]*?<\/section>/g) };
    });
    let pages = '';
    for (let i = 0; i < cards.length; i += 2) {
      const pair = cards.slice(i, i + 2);
      pages += `<div class="sheet">${pair.map(c => c.sides[0]).join('')}</div><div class="sheet">${pair.map(c => c.sides[1]).reverse().join('')}</div>`;
    }
    const html = `<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"/><title>Path Finder class set, Year 1, Q${q} (low-ink)</title>
<link rel="stylesheet" href="../fonts/fonts.css"/><style>${cards[0].css.replace(/@page \{[^}]*\}/, '')}
@page { size: 11in 8.5in; margin: 0; }
.sheet { width: 11in; height: 8.5in; display: flex; justify-content: center; align-items: center; gap: 0.5in; break-after: page; background: #fff; }
.sheet:last-child { break-after: auto; }
.sheet .card { margin: 0; break-after: auto; outline: 0.75pt dashed #777; }</style></head><body class="lowink">${pages}${cards[0].js}</body></html>`;
    const tmp = path.join(dir, `_class-set-q${q}.html`);
    fs.writeFileSync(tmp, html);
    const p = await b.newPage();
    await p.goto('file://' + tmp);
    await p.emulateMedia({ media: 'print' });
    await p.evaluate(() => document.fonts.ready.then(() => trail()));
    const over = await p.evaluate(() => [...document.querySelectorAll('.card')].filter(c => c.scrollHeight > c.clientHeight).length);
    await p.pdf({ path: path.join(out, `Path_Finders_Q${q}_class_set.pdf`), preferCSSPageSize: true, printBackground: true, tagged: true });
    await p.close(); fs.unlinkSync(tmp);
    console.log(`Q${q}: ${files.length} cards, ${over} with overflow`);
  }
  await b.close();
})();
