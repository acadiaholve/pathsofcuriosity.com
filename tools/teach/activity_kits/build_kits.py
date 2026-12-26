"""Build all four activity kits (color and low-ink), plus the phone reader.
Usage: python3 build_kits.py OUTPUT_DIR [kit numbers]   (needs node with Playwright)
Set REPO to the site folder if this file is not inside it."""
import importlib, pathlib, re, subprocess, sys
from kitlib import EXTRAS, LINE, REPO, e, family_note, pages, twist_card
OUT = pathlib.Path(sys.argv[1]).resolve(); OUT.mkdir(parents=True, exist_ok=True)
QS = [int(x) for x in sys.argv[2:]] or [1, 2, 3, 4]
HERE = pathlib.Path(__file__).resolve().parent
FOOT = '''<footer><p>© 2026 Paths of Curiosity in an AI World · Created by Acadia &amp; Alora Holve · Free to share and adapt for non-commercial use under CC BY-NC-SA 4.0<br/><a href="https://pathsofcuriosity.com/teach-this">pathsofcuriosity.com/teach-this</a> · pathsofcuriosity@gmail.com</p><p class="pg">Page {n} of {t}</p></footer>'''
CSS = """@page{size:letter;margin:0}*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'DM Sans',Arial,sans-serif;color:#0a1228;font-size:12pt;line-height:1.45}
.page{width:8.5in;height:11in;padding:.45in .65in .4in;display:flex;flex-direction:column;break-after:page;overflow:hidden}.page:last-child{break-after:auto}
.head{margin:-.45in -.65in 13pt;padding:.3in .65in .2in;background:#081e6a;color:#fff}.who{font-size:10.5pt;font-weight:600;color:#e8b84b}
h1,h2{font-family:'Playfair Display',Georgia,serif;font-weight:700;font-size:25pt;line-height:1.15}h2{font-size:23pt}
h3{font-family:'Playfair Display',Georgia,serif;font-size:15pt;line-height:1.2;color:#0f38a0;margin:12pt 0 4pt}h4{font-size:12pt;color:#0f38a0;margin-bottom:1pt}
main{flex:1;display:flex;flex-direction:column;min-height:0}main>*{flex:none}p+p{margin-top:6pt}a{color:#0f38a0}
ul,ol{padding-left:16pt}li+li{margin-top:3pt}
.lead{display:flex;gap:.3in;align-items:flex-start}.lead>:first-child{flex:1}.lead h3{margin-top:0}.qr{width:.9in;height:.9in;flex:none}
.facts{display:grid;grid-template-columns:1fr 1fr;gap:8pt 18pt;margin-top:12pt;border:1pt solid #c3cbe2;border-radius:8pt;padding:10pt 12pt;background:#f3f6fd}dt{font-weight:700;color:#0f38a0}
table{border-collapse:collapse;width:100%}th,td{text-align:left;padding:4pt 8pt;border-bottom:.75pt solid #8d97b5;vertical-align:top}thead th{border-bottom:1.5pt solid #0f38a0;color:#0f38a0}table+p{margin-top:7pt}
.teacher ul+p{margin-top:5pt}.teacher td,.teacher thead th{padding-top:3pt;padding-bottom:3pt}.line+p{margin-top:7pt}.steps{list-style:none;padding:0}.steps li{display:flex;gap:12pt;padding:6pt 0;border-bottom:.75pt solid #c3cbe2;margin:0}.steps h3{margin:0 0 1pt}.min{width:52pt;flex:none;font-weight:700;padding-top:1pt}
.box{border:1pt solid #8d97b5;border-radius:8pt;padding:9pt 12pt;background:#f3f6fd}.steps+.box{margin-top:12pt}.box h3{margin-top:0}.links{margin-top:9pt;font-size:11pt}
.dense{font-size:11pt;line-height:1.36}.dense h3{font-size:13.5pt;margin:8pt 0 2pt}.dense td,.dense th{padding:2.2pt 7pt}.dense li+li{margin-top:2pt}.key td:nth-child(2),.key td:nth-child(3){white-space:nowrap}
.plan{font-size:11pt;line-height:1.36}.plan .steps li{padding:4pt 0}.plan .steps h3{font-size:13pt}.plan .box h3{font-size:13.5pt}.plan .steps+.box{margin-top:8pt}.plan .box{padding:6pt 12pt}.plan .links{margin-top:6pt}.plan li+li{margin-top:2pt}.plan .head,.dense .head{line-height:1.45}
.two{display:grid;grid-template-columns:1fr 1fr;gap:14pt}.rule{border-left:4pt solid #0f38a0;padding:3pt 0 3pt 12pt;font-size:13pt}.abc li{padding-left:3pt}.small{margin-top:14pt;font-size:11pt}
.cut .head{margin-bottom:14pt}.cards{flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(3,1fr);border:1pt dashed #4a5578}
.card{padding:13pt 15pt;border:.5pt dashed #4a5578}.card h3{margin:0 0 5pt;font-size:16pt}.meta{font-size:11pt;border-bottom:.75pt solid #8d97b5;padding-bottom:6pt}.card .msg{font-size:14pt;line-height:1.42;margin-top:9pt}
.roles{flex:1;display:grid;grid-template-rows:1fr 1fr;border:1pt dashed #4a5578}.role{padding:12pt 18pt}.role+.role{border-top:1pt dashed #4a5578}.role h3{font-size:20pt;margin:0}.goal{font-weight:600;margin:2pt 0 7pt!important}.role .two{margin-top:9pt;border-top:.75pt solid #8d97b5;padding-top:7pt}
.line{border-bottom:.75pt solid #4a5578;height:24pt}.names{display:flex;gap:8pt;align-items:flex-end}.names .line{flex:1}.names .short{flex:.4}.names p{margin:0}
p+.sort{margin-top:6pt}.sort th,.sort td{border:.75pt solid #4a5578;height:21.5pt;padding:2pt 8pt;vertical-align:middle}.sort tbody th{width:14%}.sort td{width:28%}
.count{display:grid;grid-template-columns:auto 1fr;gap:0 10pt;align-items:end}.count p{margin:0}.count .line{height:21pt;max-width:1in}
.grow{flex:1!important;min-height:1.05in}.write{border:.75pt solid #4a5578;border-radius:6pt;padding:6pt 9pt;font-weight:600}
.tick{list-style:none;padding:0}.tick li{display:flex;gap:8pt;align-items:center}.tick li::before{content:'';width:11pt;height:11pt;border:1pt solid #0a1228;border-radius:2pt;flex:none}.tick+p{margin-top:7pt}
footer{margin-top:9pt;border-top:.5pt solid #4a5578;padding-top:5pt;font-size:9pt;line-height:1.35;color:#333d5c;display:flex;justify-content:space-between;gap:12pt}footer a{color:inherit}.pg{margin:0!important;white-space:nowrap}
.low .head{background:none;color:#0a1228;padding-bottom:7pt;margin:-.1in 0 11pt;padding:0 0 7pt;border-bottom:1.5pt solid #0a1228}.low .who{color:#0a1228}.low .facts,.low .box{background:none}.low h3,.low h4,.low dt,.low thead th,.low a{color:#0a1228}.low thead th{border-color:#0a1228}.low .rule{border-left-width:1.5pt;border-color:#0a1228}
"""
CSS += """
.p1 h3{margin-top:9pt}.p1 table th,.p1 table td{padding:2.5pt 8pt}.p1 .facts{margin-top:9pt;gap:5pt 18pt;padding:8pt 12pt}.p1{line-height:1.38}.std{margin-top:8pt;font-size:10.5pt;line-height:1.35}.p1 tbody th,.key tbody th{font-weight:600}
.talk li+li{margin-top:5pt}.desc{font-size:10pt;line-height:1.35}.life{margin-top:8pt!important;border:1pt solid #8d97b5;border-radius:6pt;padding:5pt 9pt;font-size:11pt;line-height:1.35;background:#f3f6fd}.low .life{background:none}
.role{padding:9pt 16pt;line-height:1.36}.role .two{margin-top:7pt;padding-top:5pt}.role li+li{margin-top:1pt}.role .goal{margin-bottom:4pt!important}
.count3{width:100%}.count3 tbody th{width:auto}.count3 td{width:auto;min-width:.8in}.count3 thead td{border:0}.sort thead td{border:0}
.six th,.six td{width:16.6%!important;text-align:center}.six{table-layout:fixed}.rolls{table-layout:fixed}.rolls th,.rolls td{padding:2pt 3pt;text-align:center;width:auto!important}.rolls th:first-child{width:58pt!important;text-align:left}
.strip{display:flex;align-items:center;gap:6pt;margin-top:5pt}.strip p{width:38pt;font-size:11pt;font-weight:600;margin:0}.strip svg{flex:1;height:auto;border:.5pt solid #8d97b5}.wave{fill:none;stroke:#0a1228;stroke-width:1.1;stroke-linejoin:round}.zero{stroke:#b9c1d8;stroke-width:.6}.at{font-family:'DM Sans';font-size:11pt;font-weight:400;color:#333d5c}
.twist .card{padding:9pt 13pt;font-size:11.5pt;line-height:1.36}.twist .card h3{font-size:14.5pt;margin-bottom:3pt}.twist p+p{margin-top:4pt}
.print tbody th{width:17%}.print td:nth-child(2){width:47%}.dense.teacher .talk li+li{margin-top:3pt}.dense.teacher h3{margin-top:7pt}.jobspage{line-height:1.38}.jobs{margin-top:6pt}.jobspage h3{margin-top:9pt}.jobs th,.jobs td{padding:3pt 6pt}.jobs tbody th{font-weight:700;width:24%}.jobs td:nth-child(3){width:23%}.jobs td:nth-child(4){width:16%}.jn{margin-top:5pt}
.notes{flex:1;display:grid;grid-template-rows:1fr 1fr;border:1pt dashed #4a5578}.note{padding:14pt 18pt}.note+.note{border-top:1pt dashed #4a5578}.note h3{margin-top:0;font-size:17pt}.note .rule{margin:9pt 0}.nb{font-size:10.5pt;line-height:1.35}
.keyw td:nth-child(3){white-space:normal!important}.keyw tbody th{width:27%}.num{font-size:72pt;font-weight:700;text-align:center;line-height:2}.how{margin-bottom:9pt}.ruleol{padding-left:30pt}.case .rule{font-size:12pt}.case h3{margin-top:10pt}
"""
PHONE = """@page{size:4.4in 7.8in;margin:.32in .3in}body{font-size:13pt;line-height:1.45}
.page{width:auto;height:auto;display:block;overflow:visible;padding:0;margin-top:20pt;break-after:auto}.page.start,.page.ans,.page.roleset,.page.disc{break-before:page;margin-top:0}
.head{margin:0 0 11pt!important;padding:0 0 6pt!important;background:none;color:#0a1228;border-bottom:2pt solid #0f38a0;break-inside:avoid;break-after:avoid}.who{color:#8a6514}.start .head,.cover .head{background:#081e6a;color:#fff;padding:14pt!important;border:0;border-radius:9pt}.start .who,.cover .who{color:#e8b84b}
h1,h2{font-size:21pt}h3{font-size:16pt;break-after:avoid}h4{font-size:13pt;break-after:avoid}.dense,.plan,.p1,.role{font-size:13pt;line-height:1.45}.dense h3,.plan .steps h3,.plan .box h3{font-size:16pt}
.std,.small,.links,.life,.desc,.meta,.who{font-size:12pt!important}.lead{display:block}.qr{display:none}.facts,.two{display:block}.facts>div+div,.two>div+div{margin-top:7pt}
.cards,.roles{display:block;border:0}.card,.role{border:1.2pt solid #8d97b5!important;border-radius:9pt;margin-top:10pt;padding:9pt 12pt;break-inside:avoid}.card .msg{font-size:14pt}.role{font-size:12pt;line-height:1.38}.role h3{font-size:18pt}.role h4{font-size:12pt}.life{font-size:11.5pt!important}.roleset .who{display:none}.roleset .role:first-child{margin-top:0;padding-top:6pt}
.steps li,.talk li,.box,tr,.facts,.rule{break-inside:avoid}p,li{orphans:2;widows:2}
.steps li{display:block}.min{width:auto}footer{display:none}.dense td,.dense th,.p1 table th,.p1 table td{font-size:12pt;line-height:1.35;padding:4pt 5pt}.key td:nth-child(2),.key td:nth-child(3){white-space:normal}
.notes{display:block;border:0}.note{padding:0}.twist .card{font-size:13pt}.jobs{font-size:12pt;line-height:1.35}.jobs th,.jobs td{padding:4pt 4pt}.toc{padding-left:20pt}.toc li{margin-top:7pt}a{overflow-wrap:anywhere}
"""
def sec(k, p, n, t, extra=""):
    w, ti, b, c, h = p
    return f'<section class="page {c}" {extra}><div class="head"><p class="who">Paths of Curiosity · {e(k["series"])} · {w}</p><{h}>{ti}</{h}></div><main>{b}</main>{FOOT.format(n=n, t=t)}</section>'
def wrap(title, body, cls="", css=""):
    return f'<!DOCTYPE html><html lang="en-US"><head><meta charset="UTF-8"/><title>{e(title)} | Paths of Curiosity in an AI World</title><link rel="stylesheet" href="{(REPO/"fonts/fonts.css").as_uri()}"/><style>{CSS}{css}</style></head><body class="{cls}">{body}</body></html>'
def pdf(name, doc, *flags):
    src = pathlib.Path("/tmp") / (name + ".html"); src.write_text(doc)
    print(name, flush=True); subprocess.run(["node", str(HERE / "render_kit.js"), str(src), str(OUT / (name + ".pdf")), *flags], check=True)
kits = [importlib.import_module(f"kit_q{q}").KIT for q in (1, 2, 3, 4)]
for k in kits:
    if k["q"] not in QS: continue
    P = pages(k)
    for low in (False, True):
        pdf(f'Q{k["q"]}_Activity_Kit' + ("_low-ink" if low else ""), wrap(k["title"] + ": activity kit" + (" (low ink)" if low else ""), "".join(sec(k, p, n, 15) for n, p in enumerate(P, 1)), "low" if low else ""))
if len(QS) == 4:
    toc = "".join(f'<li><a href="#k{k["q"]}">{e(k["title"])}</a><br/>{e(k["series"])}</li>' for k in kits)
    body = f'''<section class="page cover"><div class="head"><p class="who">Paths of Curiosity</p><h1>Activity kits: car ride reader</h1></div><main><p>All four kits in one phone-sized file. Save it before you leave and it works without a signal. This copy is for reading. The student sheets are in the separate kit files, which are the ones to print.</p>
<h3>The kits</h3><ol class="toc">{toc}</ol><h3>Try one out loud</h3><p>Each kit starts with the story and the cards. Someone who isn’t driving can read them out loud while everyone sorts. Stop there, because the answers come next. The roles, questions and teacher plan follow. Science needs eyes on the page, so the driver should sit that one out.</p>
<h3>Four things to decide</h3><ol class="toc"><li>Would your friends want to do this one?</li><li>Which card or role was confusing or boring?</li><li>Is the choice at the end hard enough to argue about?</li><li>Does it sound like us?</li></ol></main></section>'''
    order = [4, 5, 6, 2, 7, 8, 9, 12, 3, 13, 14, 0, 1]  # student sheets are for writing on, so they stay in the print files
    fix = lambda s: re.sub(r"\b(from|reads?) page 3\b", r"\1 the Answers page", re.sub(r"from page 4\b", "from the discussion page", s)).replace("Keep page 3 to yourself.", "Keep the Answers page to yourself.").replace("pages 6 and 7", "the card pages").replace("on page 7", "from the kit")
    for k in kits:
        P = pages(k)
        for j, i in enumerate(order):
            w, ti, b, c, h = P[i]
            if "Number cards" in ti: continue
            title = f'{e(k["title"])}: overview' if i == 0 else ti
            b = fix(b)
            if i == 12: title, b = "The twist card", re.sub(r'<div class="cards twist">.*', lambda m: '<div class="cards twist"><article class="card">' + twist_card(EXTRAS[k["q"]]) + "</article></div>", b, flags=re.S).replace("Give one card, face down, to the person running each meeting. They read it out after the questions.", "Whoever runs the meeting reads this out after the questions.")
            if i == 13: b = re.sub(r"<table.*?</table>", lambda m: "".join(f'<p><strong>{j["job"]}</strong><br/>{j["does"]}.<br/>{j["train"]} · {j["pay"]} a year</p>' for j in EXTRAS[k["q"]]["jobs"]), b.replace(LINE, ""), flags=re.S)
            if i == 14: b = f'<div class="notes">{family_note(k, EXTRAS[k["q"]])}</div>'
            if i == 7: title = "The six roles"
            if i == 5: title = re.sub(r" 1 to 6", "", title)
            if j == 0: b, title = f'<p>{k["lead"]}</p><h3>{ti}</h3>' + b, f'Kit {k["q"]}: {e(k["title"])}'
            c += " start" if j == 0 else {2: " ans", 7: " roleset", 3: " disc", 0: " disc"}.get(i, "")
            s = sec(k, (w, title, b, c, "h2"), 0, 0, f'id="k{k["q"]}"' if j == 0 else "")
            if i in (6, 8, 9): s = re.sub(r'<div class="head">.*?</div>', "", s, count=1)
            body += s
    pdf("Car_Ride_Reader", wrap("Activity kits: car ride reader", body, "phone", PHONE), "phone")
