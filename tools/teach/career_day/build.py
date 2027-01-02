"""Career Day in a Box: every file in teach/career-day/. Two ready-made days (each with a zip), and a sign for every guest in signs/.
Usage: python3 tools/teach/career_day/build.py .    (needs python-pptx, python-docx, pillow, qrcode, pypdf, pdfplumber, pikepdf, pymupdf and Playwright)
Words are in content.py. Names, video links and training come from the guest pages and the career library, so rebuild when those change."""
import html, json, pathlib, re, subprocess, sys, zipfile
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
REPO = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
sys.path[:0] = [str(HERE), str(HERE.parent), str(REPO / "tools" / "guest-pages")]
import qrcode, qrcode.image.svg
import careers, class_slides as cs, build_reflection_page as form
from counselors import ASCA
from site_data import guests
from content import *
OUT = REPO / "teach" / "career-day"; OUT.mkdir(parents=True, exist_ok=True)
BUILD = REPO / "tools" / "teach" / "_build"; BUILD.mkdir(exist_ok=True)
e = lambda t: html.escape(t, quote=False)
SITE = "pathsofcuriosity.com"
G = {g["slug"]: g for g in guests()}; JOB = {c["slug"]: c for c in careers.CAREERS}
clock = lambda s: f"{s // 60}:{s % 60:02d}"
vid = lambda slug: re.search(r"v=([\w-]{11})", G[slug]["episode"]["listen"]["YouTube"]).group(1)
video = lambda t: f"https://www.youtube.com/watch?v={vid(t['slug'])}&t={t['start']}s"
name = lambda t: ("Dr. " if G[t["slug"]]["short"].startswith("Dr.") else "") + G[t["slug"]]["name"]
star = lambda s: JOB[s]["school"] == "none"
jobname = lambda s: JOB[s]["name"] + (f"\u00a0{STAR}" if star(s) else "")
NO_DEGREE = sum(c["school"] == "none" for c in careers.CAREERS)
assert f"{len(careers.CAREERS)} jobs" in FACTS
assert {t["slug"] for t in [*SIGNS.values(), *TABLES] if t["slug"]} == {s for s in G if (REPO / "guests" / f"{s}.html").exists() and G[s]["episode"].get("listen", {}).get("YouTube")}, "content.py: a guest has no sign"

def qr(url, alt):
    s = qrcode.make(url, image_factory=qrcode.image.svg.SvgPathImage, box_size=10, border=1).to_string(encoding="unicode")
    return s[s.find("<svg"):].replace("<svg", f'<svg role="img" aria-label="{html.escape(alt)}"', 1)

BASE = """* { box-sizing:border-box; margin:0; padding:0; }
:root { --navy:#081e6a; --royal:#0f38a0; --gold:#e8b84b; --deep:#8a6514; --ink:#0a1228; --muted:#4a5578; --tint:#f0f4ff; --line:#c3cbe2; }
body { font-family:'DM Sans',Arial,sans-serif; color:var(--ink); font-size:12pt; line-height:1.38; }
h1,h2,h3 { font-family:'Playfair Display',Georgia,serif; line-height:1.15; text-wrap:balance; } a { color:inherit; }
"""
def doc(title, css, body, low=False):
    return f'<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"/><title>{e(title)}</title><link rel="stylesheet" href="../../../fonts/fonts.css"/><style>{BASE}{css}</style></head><body{" class=low" if low else ""}>{body}</body></html>'
FOOT = f'<p>{e(COPY)}</p><p>{LICENSE} \u00b7 pathsofcuriosity@gmail.com</p>'

# ---------- Organizer guide and student passport: white paper, thin lines, already low-ink ----------
SHEET = """@page { size:letter; margin:0; }
.pg { width:8.5in; height:11in; padding:.5in .7in .4in; display:flex; flex-direction:column; break-after:page; overflow:hidden; } .pg:last-child { break-after:auto; } .pg > * { flex-shrink:0; }
.brand { font-size:10pt; font-weight:600; color:var(--navy); } h1 { font-size:27pt; color:var(--navy); margin:2pt 0 4pt; } h2 { font-size:16pt; color:var(--royal); margin:9pt 0 2pt; }
footer { margin-top:auto; border-top:.5pt solid var(--muted); padding-top:5pt; font-size:9pt; line-height:1.4; color:#333d5c; }
ul,ol { padding-left:16pt; } li { margin-top:1pt; } b { font-weight:700; }
table { width:100%; border-collapse:collapse; margin-top:4pt; } th,td { text-align:left; vertical-align:top; padding:4pt 6pt 4pt 0; border-bottom:.75pt solid var(--line); } th { font-size:10.5pt; color:var(--muted); }
.cols { display:grid; grid-template-columns:1fr 1fr; gap:0 .35in; }
.top { display:flex; justify-content:space-between; gap:.3in; } .qr { width:.95in; flex:none; } .qr svg { width:.95in; height:.95in; display:block; }
.lab { font-weight:600; } .w { border-bottom:.75pt solid var(--muted); height:23pt; } .row { display:flex; gap:.25in; align-items:flex-end; } .row > .lab { white-space:nowrap; } .row > .w { flex:1; height:19pt; }
.stop { border:.75pt solid var(--muted); border-radius:5pt; padding:5pt 11pt 9pt; margin-top:7pt; } .stop > .w { height:19pt; }
.jobs { display:grid; grid-template-columns:1fr 1fr 1fr; gap:4pt .25in; margin-top:4pt; } .jobs h3 { font-family:inherit; font-size:12pt; color:var(--navy); } .jobs ul { list-style:none; padding:0; } .jobs li { margin:0; line-height:1.3; }
"""
def guide(D):
    TOGETHER, TABLES = D["together"], D["tables"]; other = DAYS[3 - next(k for k in DAYS if DAYS[k] is D)]
    plan = "".join(f"<tr><td><b>{m} min</b></td><td><b>{t}</b></td><td>{e(d)}</td></tr>" for m, t, d in PLAN)
    assert sum(m for m, *_ in PLAN) == 45
    rows = "".join(f'<tr><td>{t["n"]}. {e(t["name"])}</td><td>{e(name(t)) if t["slug"] else "No clip: jobs to explore"}</td><td>{clock(t["start"]) + " to " + clock(t["stop"]) if t["slug"] else ""}</td></tr>' for t in TABLES)
    asca = "".join(f"<li><b>{c}</b> {e(t)}</li>" for c, t in ASCA)
    body = f'''<div class="pg"><p class="brand">Paths of Curiosity in an AI World \u00b7 For counselors and librarians</p><h1>{e(D["label"])}</h1>
<p>Everything for a career day with no speakers to book. Guests visit on video, and students move between five tables.</p>
<h2>What\u2019s in the box</h2><ul><li><b>Slides</b> with notes for whoever is leading</li><li><b>Poster</b> with space for your date, time and place</li><li><b>Five table signs</b> with a clip, a question and jobs to explore</li><li><b>Student passport,</b> one sheet, printed on both sides</li><li><b>Printed clips</b> to read if you can\u2019t play video</li><li><b>Emails to families</b> to copy, for schools and libraries</li></ul>
<p style="margin-top:4pt">The poster and signs are light on ink. They come in black and white too, and so do the slides.</p>
<h2>The plan: 45 minutes</h2><table><thead><tr><th scope="col" style="width:13%">Time</th><th scope="col" style="width:22%">Part</th><th scope="col">What happens</th></tr></thead><tbody>{plan}</tbody></table>
<div class="cols"><div><h2>Shorter: 30 minutes</h2><p>Visit one table instead of three. Students take the rest of the job list home.</p></div>
<div><h2>Library drop-in</h2><p>Skip the slides. Put out the signs and a stack of passports, and let teens visit in any order.</p></div></div>
<h2>You\u2019ll need</h2><ul><li>A screen with sound for the whole group</li><li>One phone, tablet or laptop at each of tables 1 to 4</li><li>One passport and a pencil for each student</li><li>One adult or student helper for every one or two tables, if you can</li></ul>
<h2>Make it work for everyone</h2><ul><li>Turn on captions for every clip.</li><li>Leave wide paths between tables. Or keep students seated and pass the signs around.</li><li>Students can talk through their answers instead of writing.</li></ul>
<footer>{FOOT}</footer></div>
<div class="pg"><h2 style="margin-top:0">Checklist</h2>
<div class="cols"><div><p class="lab">Two weeks before</p><ul><li>Pick a date and room.</li><li>Put up the poster.</li><li>Send the first family email.</li><li>Watch the five clips.</li></ul></div>
<div><p class="lab">The day before</p><ul><li>Print the signs and passports.</li><li>Test the clips on your network.</li><li>Test the sound and captions.</li></ul></div></div>
<div class="cols" style="margin-top:7pt"><div><p class="lab">On the day</p><ul><li>Open each clip before students arrive, so any YouTube ad has played.</li><li>Use a timer and call each switch.</li></ul></div>
<div><p class="lab">After</p><ul><li>Send the thank-you email.</li><li>Compare students\u2019 first and last answers.</li><li>Tell us how it went: {SITE}/feedback</li></ul></div></div>
<h2>The clips</h2><table><thead><tr><th scope="col">Where</th><th scope="col">Who</th><th scope="col" style="width:23%">Play on YouTube</th></tr></thead><tbody><tr><td>Everyone together</td><td>{e(name(TOGETHER))}</td><td>{clock(TOGETHER["start"])} to {clock(TOGETHER["stop"])}</td></tr>{rows}</tbody></table>
{f'<p style="margin-top:6pt"><b>Know first:</b> {e(D["know"])}</p>' if D["know"] else ""}
<p style="margin-top:4pt"><b>Want different guests?</b> Every guest has a sign you can swap in, and “{e(other["label"])}” has all new ones. Both are free at {SITE}/career-day.</p>
<p style="margin-top:4pt"><b>YouTube blocked, or no devices?</b> Use the printed clips. They have the same words to read.</p>
<h2>Standards it supports</h2><p>From the ASCA Student Standards. We matched these ourselves, and ASCA hasn\u2019t reviewed them.</p><ul>{asca}</ul>
<p style="margin-top:7pt"><b>This kit is new.</b> No school or library has tried it yet, so the times are our best guess.</p>
<footer>{FOOT}</footer></div>'''
    return doc(D["label"] + ": organizer guide", SHEET, body)

def passport(D):
    TABLES, OPENING = D["tables"], D["opening"]
    w = '<div class="w"></div>'
    stop = lambda i: f'<div class="stop"><div class="row"><p class="lab">Stop {i}. Table</p><div class="w"></div></div><p class="lab" style="margin-top:7pt">Something I learned about a job here</p>{w}{w}<p class="lab" style="margin-top:7pt">My answer to the question on the sign</p>{w}{w}</div>'
    jobs = "".join(f'<div><h3>{t["n"]}. {e(t["name"])}</h3><ul>' + "".join(f"<li>{e(jobname(s))}</li>" for s in t["jobs"]) + "</ul></div>" for t in TABLES)
    nxt = "".join(f'<p style="margin-top:4pt"><b>{e(a)}.</b> {e(b)}</p>{w}' for a, b in NEXT)
    body = f'''<div class="pg"><p class="brand">Paths of Curiosity in an AI World</p><h1>My Career Day passport</h1><div class="row"><p class="lab">Name</p><div class="w"></div></div>
<h2>Before we start</h2><p>{e(OPENING)}</p>{w}{w}<h2>Three stops</h2><p>Visit three tables. There are no wrong answers.</p>{stop(1)}{stop(2)}{stop(3)}<footer><p>{e(COPY)} \u00b7 CC BY-NC-SA 4.0</p></footer></div>
<div class="pg"><h2 style="margin-top:0">Jobs to explore</h2><p>{STAR} means you don\u2019t need a four-year degree. Circle two you\u2019d like to know more about.</p><div class="jobs">{jobs}<div class="qr" style="width:auto">{qr("https://pathsofcuriosity.com/careers.html?src=qr", "QR code to the career library")}<p style="font-size:10pt;margin-top:3pt">All {len(careers.CAREERS)} jobs, with training and pay</p></div></div>
<h2>Look closer at one job</h2><div class="row"><p class="lab">The job</p><div class="w"></div></div><p class="lab" style="margin-top:7pt">What AI might change about it</p>{w}<p class="lab" style="margin-top:7pt">What will still need a person</p>{w}
<h2>The first question again</h2><p>{e(OPENING)}</p>{w}{w}<h2 style="margin-top:7pt">My next step</h2>{nxt}
<p style="margin-top:6pt"><b>This passport is yours.</b> Show it to a counselor, a librarian or someone at home.</p>
<footer><p>Quizzes, career maps and episodes: {SITE}/start-here \u00b7 pathsofcuriosity@gmail.com</p></footer></div>'''
    return doc("My Career Day passport", SHEET, body)

def spoken(t):
    """The words of a clip, from the site transcript. "first" and "last" trim an answer that the clip starts or stops partway through."""
    turns = []
    for line in next((REPO / "tools" / "guest-pages" / "transcripts").glob(f"q*-{t['slug']}.txt")).read_text(encoding="utf-8").splitlines():
        m = re.match(r"([A-Z][^\[\]]*?) \[(\d+):(\d+)\]: (.*)", line)
        if m: turns.append([m[1], int(m[2]) * 60 + int(m[3]), [m[4]]])
        elif line.startswith("["): turns.append(["", -1, []])  # a new part of the episode
        elif line.strip() and turns: turns[-1][2].append(line.strip())
    begins = max(at for _, at, _ in turns if at <= t["start"]) if t.get("first") else t["start"]
    got = [(w, [careers.curly(x) for x in p]) for w, at, p in turns if begins <= at < t["stop"]]
    def find(key):
        want = careers.curly(t[key]); hit = [(i, j, x.index(want)) for i, (_, p) in enumerate(got) for j, x in enumerate(p) if want in x]
        if len(hit) != 1: sys.exit(f"content.py: {t['slug']}: {key} is in the clip {len(hit)} times: {want}")
        return *hit[0], len(want)
    if t.get("last"): i, j, k, n = find("last"); got = got[:i] + [(got[i][0], got[i][1][:j] + [got[i][1][j][:k + n]])]
    if t.get("first"): i, j, k, n = find("first"); got = [(got[i][0], [got[i][1][j][k:]] + got[i][1][j + 1:])] + got[i + 1:]
    return got

def printed_clip(t, where, brand):
    """One clip to read, split over as many pages as it needs."""
    said = [(w if not i else "", x) for w, p in spoken(t) for i, x in enumerate(p)]; pages, room = [[]], 3350
    for w, x in said:
        if room - len(x) - 90 < 0 and pages[-1]: pages.append([]); room = 4600
        pages[-1].append((w, x)); room -= len(x) + 90
    head = f'<p class="brand">{brand}</p><h1 style="font-size:22pt">{e(t["title"])}</h1><p><b>{e(where)}</b> \u00b7 {e(name(t))} \u00b7 {clock(t["start"])} to {clock(t["stop"])}</p>'
    say = lambda p: "".join(f'<p class="say">{f"<b>{e(w)}:</b> " if w else ""}{e(x)}</p>' for w, x in p)
    end = f'<div class="stop"><p><b>Talk about it:</b> {e(t["ask"])}</p></div><footer><p>From the transcript at {SITE}/transcripts. Lightly edited, so the recording is a little different.</p><p>{e(COPY)} \u00b7 CC BY-NC-SA 4.0</p></footer>'
    return "".join(f'<div class="pg sheet">{head if not i else ""}{say(p)}{end if i == len(pages) - 1 else "<footer><p>Continues on the next page.</p></footer>"}</div>' for i, p in enumerate(pages))

SAY = " .say { margin-top:6pt; line-height:1.29; }"
def printed(D):
    out = "".join(printed_clip(t, f'Table {t["n"]}: {t["name"]}' if "n" in t else "Everyone together", f'{D["label"]} \u00b7 Printed clips') for t in [D["together"], *D["tables"]] if t["slug"])
    return doc("Career Day printed clips", SHEET + SAY, out)

# ---------- Poster and table signs ----------
LOW = """.low { --navy:#111; --royal:#111; --deep:#333; --muted:#333; --ink:#111; --tint:#fff; --line:#888; --gold:#333; }
.low .band { background:#fff; color:#111; border-bottom:3pt solid #111; } .low .band .gold { color:#111; } .low .card { border:1.25pt solid #888; }
"""
# The printed poster and signs are white with navy type, to save ink (Acadia, Jan 2, 2027). No solid blocks of color.
LIGHT = ".band { background:#fff; color:var(--navy); border-bottom:3pt solid var(--royal); } .gold, .band .gold { color:var(--deep); } "
POSTER = """@page { size:letter; margin:0; } .pg { width:8.5in; height:11in; display:flex; flex-direction:column; }
.band { background:var(--navy); color:#fff; padding:.42in .6in .36in; } .gold { color:var(--gold); } .id { display:flex; align-items:center; gap:.2in; font-size:14pt; font-weight:600; } .id img { width:.95in; height:.95in; border-radius:8pt; } .low .id img { border-radius:0; }
h1 { font-size:84pt; font-weight:900; margin-top:.16in; line-height:1; } .sub { font-size:21pt; line-height:1.3; margin-top:.12in; }
main { padding:.26in .6in .3in; flex:1; display:flex; flex-direction:column; } h2 { font-size:20pt; color:var(--royal); } .meet { display:grid; grid-template-columns:1fr 1fr; gap:10pt .35in; margin-top:7pt; } .meet p { font-size:15pt; line-height:1.32; } .meet b { display:block; font-size:17pt; }
.two { display:grid; grid-template-columns:1fr 2.35in; gap:.35in; margin-top:.22in; } .when { border:1.5pt solid var(--royal); border-radius:10pt; padding:10pt 16pt 14pt; } .when .lab { font-weight:700; font-size:14pt; } .f { display:grid; grid-template-columns:.75in 1fr; align-items:end; margin-top:9pt; } .line { height:31pt; border-bottom:1pt solid var(--muted); }
.scan { text-align:center; } .scan svg { width:1.55in; height:1.55in; } .scan p { font-size:12pt; line-height:1.3; } footer { margin-top:auto; border-top:.75pt solid var(--line); padding-top:6pt; font-size:9.5pt; color:var(--muted); }
""" + LIGHT + LOW
form.FIELDS.update({"cd_date": ("Date", "Career Day date"), "cd_time": ("Time", "Career Day time"), "cd_place": ("Place", "Career Day place")})
def poster(D, low):
    meet = "".join(f'<p><b>{e(a)}</b> {e(b)}</p>' for a, b in D["hear"])
    f = "".join(f'<div class="f"><p class="lab">{form.FIELDS[k][0]}</p><div class="line" data-field="{k}"></div></div>' for k in ("cd_date", "cd_time", "cd_place"))
    body = f'''<div class="pg"><div class="band"><div class="id"><img src="../../../img/{"logo-print"}.webp" alt="Paths of Curiosity logo"/><p>Paths of Curiosity in an AI World</p></div><h1>Career Day</h1><p class="sub gold">Meet people whose jobs AI is changing, on video. Then find one you might like.</p></div>
<main><h2>Hear from</h2><div class="meet">{meet}</div><div class="two"><div class="when"><h2>Join us</h2>{f}</div><div class="scan">{qr("https://pathsofcuriosity.com/start-here.html?src=qr", "QR code to the student start page")}<p><b>Can\u2019t wait?</b><br/>Take a five-minute quiz at<br/>{SITE}<br/>/start-here</p></div></div>
<p style="font-size:16pt;margin-top:.24in;text-wrap:balance">One table is all jobs you can do without a four-year degree.</p><footer>{FOOT}</footer></main></div>'''
    return doc("Career Day poster" + (" (low-ink)" if low else ""), POSTER, body, low)

SIGN = """@page { size:letter; margin:0; } .pg { width:8.5in; height:11in; display:flex; flex-direction:column; break-after:page; } .pg:last-child { break-after:auto; }
.band { background:var(--navy); color:#fff; padding:.36in .6in .3in; } .band .gold { color:var(--gold); font-weight:700; font-size:18pt; } h1 { font-size:37pt; font-weight:900; margin-top:2pt; white-space:nowrap; }
main { padding:.26in .6in .3in; flex:1; display:flex; flex-direction:column; } h2 { font-size:18pt; color:var(--royal); } main p { font-size:15.5pt; line-height:1.35; }
.blank { display:inline-block; width:.7in; border-bottom:1.5pt solid var(--deep); margin:0 .14in 0 .04in; } h1.long { font-size:33pt; }
.meet { display:grid; grid-template-columns:1fr 2in; gap:.35in; } .meet .who { font-size:22pt; font-family:'Playfair Display',Georgia,serif; font-weight:700; line-height:1.2; } .qr { text-align:center; } .qr svg { width:1.75in; height:1.75in; } .qr p { font-size:12pt; }
.card { background:var(--tint); border-radius:10pt; padding:12pt 18pt 14pt; margin-top:.2in; } .card .ask { font-size:23pt; line-height:1.3; font-weight:600; color:var(--navy); margin-top:3pt; }
.cols { display:grid; grid-template-columns:1.1fr 1fr; gap:.4in; margin-top:.2in; } ol,ul { padding-left:18pt; margin-top:4pt; } li { font-size:15pt; line-height:1.32; margin-top:5pt; } ul { list-style:none; padding:0; }
table { width:100%; border-collapse:collapse; margin-top:4pt; } td,th { text-align:left; vertical-align:top; font-size:12.5pt; line-height:1.27; padding:3pt 8pt 3pt 0; border-bottom:.75pt solid var(--line); } th[scope=col] { color:var(--muted); }
footer { margin-top:auto; border-top:.75pt solid var(--line); padding-top:6pt; } footer p { font-size:9.5pt; color:var(--muted); }
""" + LIGHT + LOW
def sign(t, single=False):
        """One sign. single: a sign to swap in at any table, with a blank for the table number and the guest's name on top."""
        band = f'<div class="band"><p class="gold">{f"Table <span class=blank></span> {e(FIELDS[G[t['slug']]['q']])}" if single else f"Table {t['n']}"}</p><h1{" class=long" if single and len(name(t)) > 22 else ""}>{e(name(t) if single else t["name"])}</h1></div>'
        ask = f'<div class="card"><h2>Talk about it</h2><p class="ask">{e(t["ask"])}</p></div>'
        if t["slug"]:
            jobs = "".join(f"<li>{e(jobname(s))}</li>" for s in t["jobs"])
            legend = f'<p style="font-size:12pt;margin-top:7pt">{STAR} No four-year degree needed</p>' if any(map(star, t["jobs"])) else ""
            path = "".join(f"<li>{e(p)}</li>" for p in t["path"])
            main = f'''<div class="meet"><div>{"" if single else f'<p class="who">{e(name(t))}</p>'}<p>{e(t["job"])}</p>{f"<p>{e(t['note'])}</p>" if t["note"] else ""}<p style="margin-top:8pt"><b>{e(t["title"])}</b></p><p>{e(t["about"])}</p></div>
<div class="qr">{qr(video(t), f"QR code to the clip on YouTube, starting at {clock(t['start'])}")}<p><a href="{e(video(t))}"><b>Scan to play</b></a><br/>{clock(t["start"])} to {clock(t["stop"])}</p></div></div>{ask}
<div class="cols"><div><h2>How {e(G[t["slug"]]["short"])} got here</h2><ol>{path}</ol></div><div><h2>Jobs to explore</h2><ul>{jobs}</ul>{legend}</div></div>'''
        else:
            rows = "".join(f'<tr><th scope="row">{e(JOB[s]["name"])}</th><td>{e(t["work"][s])}</td><td>{e(t.get("train", {}).get(s) or careers.schooling(JOB[s]))}</td></tr>' for s in t["jobs"])
            assert all(map(star, t["jobs"]))
            main = f'''<div class="meet"><div><p class="who">{e(t["title"])}</p><p style="margin-top:8pt">{e(t["about"])}</p></div><div class="qr">{qr("https://pathsofcuriosity.com/careers.html?src=qr#no-degree", "QR code to jobs that don't need a four-year degree")}<p><b>Scan to look up</b><br/>{NO_DEGREE} jobs like these</p></div></div>{ask}
<h2 style="margin-top:.13in">Jobs to explore</h2><table><thead><tr><th scope="col" style="width:17%">Job</th><th scope="col">The work</th><th scope="col" style="width:34%">Usual training</th></tr></thead><tbody>{rows}</tbody></table><p style="font-size:10pt;margin-top:5pt">Training: U.S. Department of Labor (My Next Move and O*NET, CC BY 4.0), checked December 2026.</p>'''
        family = G[t["slug"]]["family"] if t["slug"] else ""
        return f'<div class="pg">{band}<main>{main}<footer><p>{e(FACTS)}{" \u00b7 " + e(family) if family else ""}</p>{FOOT}</footer></main></div>'

def signs(D, low): return doc("Career Day table signs" + (" (low-ink)" if low else ""), SIGN, "".join(map(sign, D["tables"])), low)
EVERY = {g: SIGNS.get(g) or next(t for t in TABLES if t["slug"] == g) for g in G if g in SIGNS or any(t["slug"] == g for t in TABLES)}  # in the order of the episodes
def every_sign(low): return doc("A Career Day sign for every guest" + (" (low-ink)" if low else ""), SIGN, "".join(sign(t, True) for t in EVERY.values()), low)
def guest_file(t):
    """One guest: the sign, then the clip to read."""
    read = re.sub(r"(?m)^(?=[.a-z@])", "", SHEET).replace('@page { size:letter; margin:0; }', "")
    return doc(f"Career Day sign: {name(t)}", "@page { size:letter; margin:0; } @scope (.a) { " + SIGN.replace("@page { size:letter; margin:0; }", "") + " } @scope (.b) { " + read + SAY + " }",
               f'<div class="a">{sign(t, True)}</div><div class="b" style="break-before:page">{printed_clip(t, FIELDS[G[t["slug"]]["q"]], "Career Day in a Box \u00b7 Printed clip")}</div>')

# ---------- Slides ----------
def deck(D):
  T, TABLES, OPENING = D["together"], D["tables"], D["opening"]
  return [
 dict(k="cover", h="Career Day", sub="Meet people whose jobs AI is changing", n="Have this slide up as students come in. Hand out one passport and a pencil each.\n\nBefore students arrive, open the clip on slide 4 and the clips at tables 1 to 4, so any YouTube ad has already played. Turn captions on."),
 dict(k="rows", h="Today", rows=[(f"{m} min", t, d) for (m, t, _), d in zip(PLAN, ["Write your first answer", "One clip, then talk in pairs", "Visit three of five tables", "Pick something to do after today"])], n="45 minutes in all. For a 30-minute version, visit one table instead of three."),
 dict(k="ask", h="Write your first answer", ask=OPENING, how="Page 1 of your passport. Two minutes, no wrong answers.", n="5 minutes, including the welcome. Tell students they will see this question again at the end. If someone is stuck: " + D["stuck"] + "."),
 dict(k="clip", h="Watch together", n=f"9 minutes for this slide and the next. The link opens the video at {clock(T['start'])}. Stop at {clock(T['stop'])}, about {round((T['stop'] - T['start']) / 60)} minutes.\n\n{D["words"]}If YouTube is blocked, read page 1 of the printed clips."),
 dict(k="ask", h="Talk in pairs", ask=T["ask"], how="Two minutes in pairs. Then we\u2019ll hear a few ideas.", n="Take three or four answers. A follow-up: " + D["follow"]),
 dict(k="rows", h="Five tables. Pick three.", rows=[(str(t["n"]), t["name"], (name(t) + ", on video") if t["slug"] else f"{len(t['jobs'])} jobs to look up") for t in TABLES], n="Split students evenly, about six to a table, and have groups move to the next number up. Table 5 has no clip, so it works without a device." + (f"\n\nKnow first: {D['know']}" if D["know"] else "")),
 dict(k="steps", h="At each table: 8 minutes", steps=ROUND, n="Leave this slide up for all three rounds (24 minutes). Set a timer for 7 minutes and give students 1 minute to move."),
 dict(k="ask", h="The first question again", ask=OPENING, how="Page 2 of your passport. Has your answer changed?", n="7 minutes for this slide and the next. It is fine if the answer is the same. Ask two or three students what they learned about it."),
 dict(k="prompts", h="Pick your next step", prompts=NEXT, n="Students write all three on page 2. The passport goes home with them. If you collect it to compare the first and last answers, give it back."),
 dict(k="end", h="Keep exploring", links=[("What\u2019s Your Spark? quizzes", "Five minutes each. Find a guest to hear first."), ("Career library", f"{len(careers.CAREERS)} jobs, {NO_DEGREE} with no four-year degree needed."), ("24 full interviews", "On YouTube, Spotify and Apple Podcasts.")], n=f"Leave this up as students go.\n\nTell us how it went. Two minutes helps us make the next one better: {SITE}/feedback"),
]
DARK = {"cover", "clip", "end"}
SLCSS = cs.CSS + """.big-ask { font-size:78px; line-height:1.25; font-weight:600; color:var(--royal); margin-top:120px; width:1560px; } .how2 { font-size:40px; margin-top:64px; color:var(--muted); }
.rows { margin-top:56px; } .rows td { font-size:42px; padding:36px 24px 36px 0; } .rows td:first-child { font-weight:700; color:var(--gold-deep); width:200px; } .rows td:nth-child(2) { font-weight:600; width:640px; }
.steps { list-style:none; padding:0; margin-top:60px; } .steps li { font-size:52px; line-height:1.3; font-weight:600; color:var(--royal); background:var(--surface); border-radius:16px; padding:44px 48px; margin-top:32px; } .lowink .steps li { border:2px solid #888; }
.cl { width:1000px; margin-top:50px; } .cl .t { font-size:60px; line-height:1.2; font-weight:700; color:var(--light); } .cl .s { font-size:38px; margin-top:24px; } .cl h3 { margin-top:60px; font-size:34px; } .cl .l { font-size:44px; line-height:1.35; color:var(--light); margin-top:8px; }
.play2 { position:absolute; right:128px; top:330px; width:500px; background:var(--royal); border-radius:16px; padding:56px 44px; } .dark .play2 p { color:var(--light); font-size:32px; } .dark .play2 .when { font-size:58px; font-weight:700; line-height:1.2; margin:8px 0 28px; } .lowink .play2 { background:#fff; border:2px solid #888; }
.prompt .sm { display:block; font-size:34px; font-weight:400; color:var(--ink); margin-top:6px; }
"""
def slides_html(D, low):
    SL, T = deck(D), D["together"]
    out = ""
    for s in SL:
        k, foot = s["k"], f'<p class="foot">{SITE}</p>'
        if k == "cover":
            out += f'<section class="cover dark"><div class="copy"><p class="tag">{e(D["label"])}</p><h1>{s["h"]}</h1><p class="sub">{e(s["sub"])}</p></div><img class="logo" src="../../../img/{"logo-print" if low else "logo"}.webp" alt="Paths of Curiosity logo"/>{foot}</section>'; continue
        b = ""
        if k == "rows": b = '<table class="rows">' + "".join("<tr>" + "".join(f"<td>{e(c)}</td>" for c in r) + "</tr>" for r in s["rows"]) + "</table>"
        if k == "ask": b = f'<p class="big-ask">{e(s["ask"])}</p><p class="how2">{e(s["how"])}</p>'
        if k == "steps": b = '<ol class="steps">' + "".join(f"<li>{i}. {e(x)}</li>" for i, x in enumerate(s["steps"], 1)) + "</ol>"
        if k == "prompts": b = "".join(f'<p class="prompt">{e(a)}<span class="sm">{e(t)}</span></p>' for a, t in s["prompts"])
        if k == "clip": b = f'<div class="cl"><p class="t">{e(T["title"])}</p><p class="s">{e(T["who"])}</p><h3>Listen for</h3><p class="l">{e(T["listen"])}</p></div><div class="play2"><h3>Play the clip</h3><p class="when">{clock(T["start"])} to {clock(T["stop"])}</p><p><a href="{e(video(T))}">Open it on YouTube</a></p></div>'
        if k == "end":
            b = '<div class="links">' + "".join(f"<h3>{e(a)}</h3><p>{e(t)}</p>" for a, t in s["links"]) + f'</div><div class="qr"><div style="width:420px;height:420px">{qr("https://pathsofcuriosity.com/start-here.html?src=qr", "QR code to the student start page")}</div><p>{SITE}</p></div><div class="legal"><p>{e(COPY)}</p><p>{LICENSE} \u00b7 pathsofcuriosity@gmail.com</p></div>'; foot = ""
        out += f'<section{" class=dark" if k in DARK else ""}><h2>{e(s["h"])}</h2>{b}{foot}</section>'
    t = "Career Day slides" + (" (low-ink)" if low else "")
    return f'<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"/><title>{t}</title><link rel="stylesheet" href="../../../fonts/fonts.css"/><style>{SLCSS} .qr svg {{ width:420px; height:420px; }}</style></head><body{" class=lowink" if low else ""}>{out}</body></html>'

def slides_pptx(D):
    SL, T = deck(D), D["together"]
    from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
    prs = cs.Presentation(); prs.slide_width, prs.slide_height = cs.px(1920), cs.px(1080)
    prs.core_properties.title = "Career Day slides"; prs.core_properties.author = "Acadia & Alora Holve, Paths of Curiosity"; prs.core_properties.language = "en-US"
    logo = BUILD / "logo.png"; cs.Image.open(REPO / "img" / "logo.webp").convert("RGB").save(logo)
    code = BUILD / "qr-start.png"; q = qrcode.QRCode(border=1, box_size=14); q.add_data("https://pathsofcuriosity.com/start-here.html?src=qr"); q.make(); q.make_image().save(code)
    for d in SL:
        k, dark = d["k"], d["k"] in DARK
        if k == "cover":
            s = cs.Slide(prs, d["h"], (128, 330, 960, 160), 120, "light", d["n"], True); W = 400 if len(D["label"]) < 22 else 500; s.rect(128, 220, W, 60, "navy", 30, border="gold"); s.text(128, 220, W, 60, D["label"], 28, "gold", bold=True, anchor=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.CENTER)
            s.text(128, 530, 900, 200, d["sub"], 46, "soft"); s.pic(logo, 1152, 220, 640, "Paths of Curiosity logo"); s.foot("soft"); continue
        s = cs.Slide(prs, d["h"], (128, 105, 1100 if k == "end" else 1664, 90), 64, "light" if dark else "royal", d["n"], dark)
        if k == "rows":
            h = 660 / max(len(d["rows"]), 5)
            for i, (a, b, c) in enumerate(d["rows"]):
                y = 260 + i * (h + 10)
                s.text(128, y, 220, h, a, 40, "deep", bold=True, anchor=MSO_ANCHOR.MIDDLE); s.text(350, y, 660, h, b, 40, "ink", bold=True, anchor=MSO_ANCHOR.MIDDLE); s.text(1030, y, 762, h, c, 38, "ink", anchor=MSO_ANCHOR.MIDDLE); s.rect(128, y + h + 4, 1664, 2, "line")
        if k == "ask": s.text(128, 310, 1600, 400, d["ask"], 74, "royal", bold=True, lh=1.15); s.text(128, 780, 1600, 100, d["how"], 38, "muted")
        if k in ("steps", "prompts"):
            for i, x in enumerate(d[k]):
                y = 265 + i * 220; s.rect(128, y, 1664, 185, "surface", 16)
                s.text(176, y, 1568, 185, f"{i + 1}. {x}" if k == "steps" else [(x[0], {"bold": True}), (x[1], {"size": 34, "color": "ink", "bold": False})], 48, "royal", bold=k == "steps", anchor=MSO_ANCHOR.MIDDLE)
        if k == "clip":
            s.text(128, 260, 1000, 640, [(T["title"], {"size": 56, "bold": True}), (T["who"], {"size": 38, "color": "soft"}), ("Listen for", {"size": 34, "color": "gold", "bold": True}), T["listen"]], 44, "light", after=18)
            s.rect(1292, 330, 500, 330, "royal", 16); s.text(1336, 330, 420, 330, [("Play the clip", {"color": "gold", "bold": True}), (f'{clock(T["start"])} to {clock(T["stop"])}', {"size": 50, "bold": True}), ("Open it on YouTube", {"url": video(T), "bold": True})], 32, "light", after=8, anchor=MSO_ANCHOR.MIDDLE)
        if k == "end":
            for i, (a, t) in enumerate(d["links"]): s.text(128, 290 + i * 175, 1110, 160, [(a, {"color": "gold", "bold": True, "size": 36}), t], 38, "soft", after=2)
            s.rect(1292, 270, 500, 560, "white", 16); s.pic(code, 1332, 310, 420, "QR code to the student start page"); s.text(1292, 755, 500, 50, SITE, 32, "ink", bold=True, align=PP_ALIGN.CENTER)
            s.text(128, 945, 1664, 90, [COPY, LICENSE + " \u00b7 pathsofcuriosity@gmail.com"], 25, "soft")
        else: s.foot("soft" if dark else "muted")
    theme = next(r.target_part for r in prs.slide_master.part.rels.values() if r.reltype.endswith("/theme"))
    theme._blob = re.sub(rb"(<a:(?:hlink|folHlink)><a:srgbClr val=\")\w{6}", rb"\g<1>F7F9FF", theme.blob)
    prs.save(OUT / f"{D['pre']}Career_Day_Slides.pptx")

# ---------- Emails (Word, so they paste into any email program) ----------
def emails(D):
    import docx
    from docx.shared import Pt, Inches, RGBColor
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement
    d = docx.Document(); s = d.sections[0]; s.page_width, s.page_height = Inches(8.5), Inches(11); s.left_margin = s.right_margin = Inches(1); s.top_margin = s.bottom_margin = Inches(.8)
    d.core_properties.title = "Career Day emails to families"; d.core_properties.author = "Paths of Curiosity in an AI World"; d.core_properties.language = "en-US"
    st = d.styles["Normal"]; st.font.name = "Arial"; st.font.size = Pt(12); st.paragraph_format.space_after = Pt(9); st.paragraph_format.line_spacing = 1.15
    for n, z in (("Heading 1", 24), ("Heading 2", 16)):
        h = d.styles[n]; h.font.name = "Georgia"; h.font.size = Pt(z); h.font.bold = True; h.font.color.rgb = RGBColor(8, 30, 106); h.paragraph_format.space_before = Pt(0); h.paragraph_format.space_after = Pt(6)
        for a in ("asciiTheme", "hAnsiTheme", "eastAsiaTheme", "cstheme"): h.element.rPr.rFonts.attrib.pop(qn("w:" + a), None)
        h.element.rPr.rFonts.set(qn("w:hAnsi"), "Georgia")
    def link(p, url):
        r = OxmlElement("w:hyperlink"); r.set(qn("r:id"), d.part.relate_to(url, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink", is_external=True))
        run = p.add_run(url.split("?")[0].replace("https://", "")); run.font.color.rgb = RGBColor(15, 56, 160); run.underline = True; r.append(run._r); p._p.append(r)
    def para(t, style=None):
        t = t.replace(DAYS[1]["people"], D["people"])
        p = d.add_paragraph(style=style)
        for part in re.split(r"(https://\S+)", t): link(p, part) if part.startswith("https") else p.add_run(part)
        if style: p.paragraph_format.space_after = Pt(4)
        return p
    d.add_heading("Career Day emails to families", 1); para("Copy the one you need into your own email. Change anything in [brackets], and anything else you like.")
    for i, m in enumerate(EMAILS):
        h = d.add_heading(m["name"], 2); h.paragraph_format.page_break_before = i in (1, 2); h.paragraph_format.space_before = Pt(14)
        if m["subject"]: p = d.add_paragraph(); p.add_run("Subject: ").bold = True; p.add_run(m["subject"])
        for x in m["body"]:
            for y in (x if isinstance(x, list) else [x]): p = para(y, "List Bullet" if isinstance(x, list) else None)
            p.paragraph_format.space_after = Pt(9)
    f = s.footer.paragraphs[0].add_run(f"{SITE}  \u00b7  {COPY}  \u00b7  CC BY-NC-SA 4.0"); f.font.size = Pt(8.5)
    d.save(OUT / f"{D['pre']}Emails_to_Families.docx")

JOBS, SIGN_DIR = {}, OUT / "signs"; SIGN_DIR.mkdir(exist_ok=True)
for D in DAYS.values():
    x = D["pre"]; JOBS.update({f"{x}Organizer_Guide": guide(D), f"{x}Student_Passport": passport(D), f"{x}Printed_Clips": printed(D)})
    for low in (0, 1):
        y = "_low-ink" if low else ""; JOBS.update({f"{x}Career_Day_Poster{y}": poster(D, low), f"{x}Table_Signs{y}": signs(D, low), f"{x}Career_Day_Slides{y}": slides_html(D, low)})
    slides_pptx(D); emails(D)
JOBS.update({"Every_Guest_Signs": every_sign(0), "Every_Guest_Signs_low-ink": every_sign(1), **{f"signs~{g}": guest_file(t) for g, t in EVERY.items()}})  # ~ stands for a folder
for f in BUILD.glob("cd_*.html"): f.unlink()
for f, h in JOBS.items(): (BUILD / f"cd_{f}.html").write_text(h, encoding="utf-8")
r = subprocess.run(["node", str(HERE / "render.js"), str(BUILD), str(OUT)], capture_output=True, text=True); print(r.stderr, end="")
rects = json.loads(r.stdout)
for f, v in rects.items():
    if v: tmp = BUILD / f"{f}.pdf"; (OUT / f"{f}.pdf").replace(tmp); form.add_fields(tmp, v, OUT / f"{f}.pdf", "Career Day poster" + (" (low-ink)" if "low" in f else ""), 18)
fix = [*sorted(OUT.glob("*.pdf")), *sorted(SIGN_DIR.glob("*.pdf"))]
for w in [subprocess.Popen([sys.executable, str(REPO / "tools/a11y/fix_pdf_tags.py"), *map(str, fix[i::4])]) for i in range(4)]:
    if w.wait(): sys.exit("fix_pdf_tags.py stopped")
for D in DAYS.values():
    z = OUT / f"{D['zip']}.zip"; z.unlink(missing_ok=True); mine = lambda f: f.suffix != ".zip" and f.name.startswith(D["pre"]) and (D["pre"] or not f.name.startswith(("Day_", "Every_")))
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as o:
        for f in sorted(OUT.iterdir()):
            if f.is_file() and mine(f): o.write(f, f"{D['zip']}/{f.name}")
print("made", *sorted(f.name for f in OUT.iterdir()), sep="\n  ")
import pictures; pictures.make(REPO)  # small pictures for career-day.html
