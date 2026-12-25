"""Build the interview lessons: a teacher pack, a student worksheet and a clip transcript for each guest, as PDF and Word.
Usage: python3 tools/teach/lessons/build.py OUTDIR [slug ...]   (needs qrcode, python-docx and node with Playwright)
Run find_times.py first when a clip or a discussion quote changes."""
import json, pathlib, subprocess, sys, tempfile
import html_out, word_out
from lib import DOCS, HERE, LESSONS, check
OUT = pathlib.Path(sys.argv[1]).resolve(); OUT.mkdir(parents=True, exist_ok=True); only = sys.argv[2:]
tmp = pathlib.Path(tempfile.mkdtemp()); jobs = []
for L in LESSONS:
    if only and L["slug"] not in only: continue
    for x in check(L): print(f"  {L['slug']}: in quotation marks but not in the transcript: {x}")
    for key, (title, make) in DOCS.items():
        blocks = make(L); name = f"{L['slug']}_{key}"
        (tmp/f"{name}.html").write_text(html_out.page(L, key, title, blocks), encoding="utf-8")
        word_out.save(L, key, title, blocks, OUT/f"{name}.docx")
        jobs.append(dict(html=str(tmp/f"{name}.html"), pdf=str(OUT/f"{name}.pdf"), fit=key == "student-worksheet"))
(tmp/"jobs.json").write_text(json.dumps(jobs)); subprocess.run(["node", str(HERE/"render.js"), str(tmp/"jobs.json")], check=True)
