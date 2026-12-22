// Draw the link preview pictures (1200 x 630) listed in link_previews.py into <repo>/img/share.
// Usage: node render_previews.js /path/to/repo   Reports any text that does not fit.
const { chromium } = require('playwright');
const { execFileSync } = require('child_process');
const fs = require('fs'), os = require('os'), path = require('path');
(async () => {
  const repo = path.resolve(process.argv[2] || '.'), out = path.join(repo, 'img', 'share');
  const py = (flag) => execFileSync('python3', [path.join(__dirname, 'link_previews.py'), repo, flag], { encoding: 'utf8' });
  const tmp = path.join(fs.mkdtempSync(path.join(os.tmpdir(), 'share-')), 'sheet.html');
  fs.writeFileSync(tmp, py('--sheet'));
  fs.rmSync(out, { recursive: true, force: true }); fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 630 } });
  await p.goto('file://' + tmp);
  await p.evaluate(() => document.fonts.ready);
  let bad = 0;
  const cards = await p.$$('.card');
  for (const c of cards) {
    const r = await c.evaluate(el => { const t = el.querySelector('.txt'), k = [...t.children].map(x => x.getBoundingClientRect()), b = el.getBoundingClientRect();
      return { img: el.dataset.img, over: k[0].top < b.top + 40 || k[k.length - 1].bottom > b.top + 505 || t.scrollWidth > t.clientWidth }; });
    if (r.over) { bad++; console.log('DOES NOT FIT', r.img); }
    await c.screenshot({ path: path.join(repo, r.img), type: 'jpeg', quality: 86 });
  }
  await b.close();
  fs.writeFileSync(path.join(out, 'cards.json'), py('--keys'));
  console.log(cards.length, 'pictures drawn,', bad, 'with text that does not fit');
})();
