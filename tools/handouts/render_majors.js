// Makes the low-ink PDFs of the majors guide in teach/majors/. Usage: node tools/handouts/render_majors.js /path/to/repo
const { chromium } = require('playwright'), path = require('path'), fs = require('fs'), os = require('os'), { execFileSync } = require('child_process');
(async () => {
  const repo = path.resolve(process.argv[2] || '.'), dir = fs.mkdtempSync(path.join(os.tmpdir(), 'majors-'));
  const jobs = JSON.parse(execFileSync('python3', [path.join(repo, 'tools/guest-pages/majors.py'), dir], { encoding: 'utf8' }));
  const b = await chromium.launch();
  for (const [f, out] of jobs) {
    fs.mkdirSync(path.dirname(path.join(repo, out)), { recursive: true });
    const p = await b.newPage(); await p.goto('file://' + path.join(dir, f)); await p.evaluate(() => document.fonts.ready);
    // Each major must fit on one page: 7.1 x 9.85 inches inside the margins
    await p.setViewportSize({ width: 682, height: 900 }); await p.emulateMedia({ media: 'print' });
    for (const n of await p.evaluate(() => [...document.querySelectorAll('.major')].filter(m => m.offsetHeight > 943).map(m => m.querySelector('h2').textContent))) console.log('TOO LONG FOR ONE PAGE:', n);
    await p.pdf({ path: path.join(repo, out), preferCSSPageSize: true, printBackground: false, tagged: true, outline: true, timeout: 300000 });
    await p.close(); console.log('made', out);
  }
  await b.close();
})();
