// Prints lesson pages to PDF and reports their length. Usage: node render.js jobs.json   (needs Playwright)
// The student worksheet gets the tallest answer lines that still fit four pages (two sheets, printed on both sides).
const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  const jobs = JSON.parse(fs.readFileSync(process.argv[2])), b = await chromium.launch(), p = await b.newPage();
  const pages = buf => (buf.toString('latin1').match(/\/Type\s*\/Page\b(?!s)/g) || []).length;
  for (const j of jobs) {
    await p.goto('file://' + j.html); await p.evaluate(() => document.fonts.ready);
    const print = () => p.pdf({ preferCSSPageSize: true, printBackground: true, tagged: true, outline: true });
    let buf, note = '';
    if (j.fit) {
      tries: for (const want of [4, 5]) for (const ln of [23, 21, 19, 18]) {
        await p.evaluate(v => document.body.style.setProperty('--ln', v + 'pt'), ln);
        buf = await print(); note = `lines ${ln}pt`; if (pages(buf) <= want) break tries;
      }
    } else {
      // slightly smaller type is used only when it saves a page, so no page holds just a line or two
      buf = await print();
      for (const pt of [10.2, 10]) {
        await p.evaluate(v => document.body.style.fontSize = v + 'pt', pt);
        const next = await print(); if (pages(next) < pages(buf)) { buf = next; note = `type ${pt}pt`; break; }
      }
    }
    fs.writeFileSync(j.pdf, buf); console.log(j.pdf.split('/').pop(), pages(buf), 'pages', note);
  }
  await b.close();
})();
