// Print the clip guide (teach/Clip_Guide.pdf), one letter page per series. Run after build_site.py.
// Usage: node tools/teach/render_clip_guide.js /path/to/repo   (needs Playwright)
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const { execFileSync } = require('child_process');
(async () => {
  const repo = path.resolve(process.argv[2] || '.'), tmp = path.join(repo, 'teach', '_clip-guide.html');
  fs.writeFileSync(tmp, execFileSync('python3', [path.join(repo, 'tools/guest-pages/build_site.py'), repo, '--clip-guide-print'], { encoding: 'utf8' }));
  const b = await chromium.launch(), p = await b.newPage();
  await p.goto('file://' + tmp);
  await p.emulateMedia({ media: 'print' });
  await p.evaluate(() => document.fonts.ready);
  const over = await p.evaluate(() => [...document.querySelectorAll('.sheet')].map(s => [s.scrollHeight - s.clientHeight, s.querySelector('ul').scrollHeight - s.querySelector('ul').clientHeight]));
  await p.pdf({ path: path.join(repo, 'teach', 'Clip_Guide.pdf'), preferCSSPageSize: true, printBackground: true, tagged: true });
  await b.close(); fs.unlinkSync(tmp);
  console.log('pages:', over.length, 'overflow (should be 0):', JSON.stringify(over));
})();
