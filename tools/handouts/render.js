// Renders the two one-page handouts made by make_handouts.py. Usage: node tools/handouts/render.js /path/to/repo
const { chromium } = require('playwright'); const path = require('path'), fs = require('fs');
(async () => {
  const repo = path.resolve(process.argv[2] || '.'), src = path.join(repo, 'tools', 'handouts', '_build');
  const jobs = [['press_release.html', 'media/Paths_of_Curiosity_Press_Release.pdf'], ['counselor_guide.html', 'teach/Counselor_Guide.pdf']];
  const b = await chromium.launch();
  for (const [f, out] of jobs) {
    fs.mkdirSync(path.dirname(path.join(repo, out)), { recursive: true });
    const p = await b.newPage(); await p.goto('file://' + path.join(src, f));
    await p.emulateMedia({ media: 'print' }); await p.evaluate(() => document.fonts.ready);
    await p.pdf({ path: path.join(repo, out), preferCSSPageSize: true, printBackground: true, tagged: true });
    await p.close(); console.log('made', out);
  }
  await b.close();
})();
