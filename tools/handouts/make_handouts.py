"""One-page PDFs: the press release (media/) and the counselor guide (teach/).
Usage: python3 tools/handouts/make_handouts.py /path/to/repo   (then it runs render.js)
Text lives here; host quotes come from tools/guest-pages/press_quotes.py and careers from start_here.py.
Both are black on white, so they are already low-ink."""
import html, pathlib, subprocess, sys
REPO = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
sys.path.insert(0, str(REPO / "tools" / "guest-pages"))
from press_quotes import RELEASE_QUOTES as QUOTES
from start_here import CAREERS
import careers
from site_data import SERIES, guests
import qrcode, qrcode.image.svg
e = html.escape
OUT = REPO / "tools" / "handouts" / "_build"; OUT.mkdir(exist_ok=True)

def qr(url):
    s = qrcode.make(url, image_factory=qrcode.image.svg.SvgPathImage, box_size=10, border=1).to_string(encoding="unicode")
    return s[s.find("<svg"):]

CSS = """@page { size: letter; margin: 0.6in 0.7in; }
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: 'DM Sans', Arial, sans-serif; color: #111; font-size: 10.5pt; line-height: 1.42; }
h1 { font-family: 'Playfair Display', Georgia, serif; font-size: 20pt; line-height: 1.15; margin: 4pt 0 6pt; }
h2 { font-family: 'Playfair Display', Georgia, serif; font-size: 12.5pt; margin: 10pt 0 4pt; }
p + p { margin-top: 6pt; }
.top { display: flex; justify-content: space-between; align-items: baseline; border-bottom: 1.5pt solid #111; padding-bottom: 5pt; font-size: 9pt; }
.brand { font-weight: 700; letter-spacing: .02em; }
.sub { font-size: 12pt; color: #333; margin-bottom: 8pt; }
blockquote { border-left: 3pt solid #b8882a; padding-left: 9pt; margin: 8pt 0; font-family: 'Playfair Display', Georgia, serif; font-size: 11.5pt; }
blockquote footer { font-family: 'DM Sans', Arial, sans-serif; font-size: 9pt; color: #444; margin-top: 2pt; }
.box { border: 1pt solid #999; border-radius: 6pt; padding: 7pt 10pt; margin-top: 9pt; font-size: 9.5pt; }
.end { text-align: center; margin-top: 8pt; letter-spacing: .3em; }
.foot { position: fixed; bottom: 0; left: 0; right: 0; font-size: 8pt; color: #444; border-top: .75pt solid #999; padding-top: 3pt; }
ol.plan { padding-left: 16pt; } ol.plan li { margin-top: 4pt; }
table { width: 100%; border-collapse: collapse; font-size: 9pt; margin-top: 4pt; }
th, td { text-align: left; vertical-align: top; padding: 3.5pt 5pt; border-bottom: .75pt solid #bbb; }
th { font-size: 8.5pt; text-transform: uppercase; letter-spacing: .04em; }
.qrrow { display: flex; gap: 12pt; align-items: center; margin-top: 9pt; }
.qrpair { display: grid; grid-template-columns: 1fr 1fr; gap: 14pt; margin-bottom: 5pt; }
.qrpair p { font-size: 9pt; overflow-wrap: anywhere; }
.qrrow svg { width: 0.85in; height: 0.85in; flex: none; }
.guide { font-size: 10pt; line-height: 1.36; }
.guide h2 { margin-top: 8pt; }
.guide .qrrow { margin-top: 6pt; }
"""

def page(title, body, cls=""):
    return f'<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"/><title>{e(title)}</title><link rel="stylesheet" href="../../../fonts/fonts.css"/><style>{CSS}</style></head><body class="{cls}">{body}</body></html>'

def release():
    q = "".join(f'<blockquote>\u201c{e(t)}\u201d<footer>{e(w)}</footer></blockquote>' for t, w in QUOTES)
    body = f'''<div class="top"><span class="brand">FOR IMMEDIATE RELEASE</span><span>Press contact: pathsofcuriosity@gmail.com</span></div>
<h1>Student podcast that asked 24 experts how AI is changing their jobs opens its second year on January 5</h1>
<p class="sub">Sisters Acadia and Alora Holve made a free career map, quiz and teacher\u2019s guide for every series</p>
<p><strong>LAKE TAHOE AREA, December 2026.</strong> Paths of Curiosity in an AI World, a free podcast made by two sisters from the Lake Tahoe area, has finished its first year with 24 interviews with people whose work AI is already changing. Host Acadia Holve and producer Alora Holve, who created the show together, talked with doctors, lawyers, economists and physicists from places like UCSF, Carnegie Mellon, the ACLU, Brookings, the University of Michigan and SLAC National Accelerator Laboratory.</p>
{q[:q.find("</blockquote>") + 13]}
<p>The 2026 season ran in four series: Mind, Body &amp; Living Systems; Power, Law &amp; Civic Life; Data, Behavior &amp; Human Systems; and Science &amp; Discovery. Each series comes with free classroom resources: a Career Landscape Map, a five-minute \u201cWhat\u2019s Your Spark?\u201d quiz, a Teach This educator guide, and a Path Finder card for every guest that traces their path from college to today. Teachers, counselors and librarians can use and share them at no cost.</p>
{q[q.find("</blockquote>") + 13:]}
<p>The second year opens January 5, 2027 with a new series, Life, Decoded. The first guest is Maxwell Libbrecht, PhD, Associate Professor of Computing Science at Simon Fraser University, who uses AI to help make sense of the human genome. Later guests in the series include Kate Adamala of the University of Minnesota, who co-led the team that announced the first synthetic cell with a complete life cycle in 2026, and \u00c9lodie Mandel-Briefer of the University of Copenhagen, who uses AI to study emotions in animal calls. New episodes come out on the first and third Tuesday of each month on YouTube, Spotify and Apple Podcasts.</p>
<div class="box"><strong>By the numbers:</strong> 24 guest interviews in 2026 \u00b7 4 series, each with a free career map, quiz and teacher\u2019s guide \u00b7 2,780 downloads and views, with audio downloads in 39 countries and territories, as of December 22, 2026.</div>
<h2>About Paths of Curiosity in an AI World</h2>
<p>Paths of Curiosity in an AI World is a free podcast for students about how AI is changing real careers. Sisters Acadia and Alora Holve, homeschooled students from the Lake Tahoe area, make the show and a free career map, quiz and teacher\u2019s guide for every series. Holve is said HOHL-vee.</p>
<div class="box"><strong>Press contact:</strong> To set up a phone or video interview with Acadia and Alora, email pathsofcuriosity@gmail.com. Fact sheet, guest list and logo: pathsofcuriosity.com/press</div>
<p class="end">###</p>'''
    return page("Press release: Paths of Curiosity in an AI World", body)

# Example jobs named in the counselor guide; each must be marked "none" in careers.py
EXAMPLES = ["registered nurse", "respiratory therapist", "electrician", "machinist", "chef"]

def counselor():
    no_degree = [c for c in careers.CAREERS if c["school"] == "none"]
    missing = set(EXAMPLES) - {c["name"].lower() for c in no_degree}
    if missing: sys.exit(f"Counselor guide examples not marked as no four-year degree: {missing}")
    gs = guests(); by = {}
    for g in gs: by.setdefault(g["q"], []).append(g["name"])
    rows = "".join(f'<tr><td><strong>{e(SERIES[q]["title"])}</strong></td><td>{e(", ".join(n for n, c in CAREERS[q]))}</td><td>{e(", ".join(by[q]))}</td></tr>' for q in SERIES if q in CAREERS)
    body = f'''<div class="top"><span class="brand">PATHS OF CURIOSITY IN AN AI WORLD</span><span>For school counselors \u00b7 free</span></div>
<h1>A 15-minute career conversation</h1>
<p class="sub">A free student podcast where 24 experts explain how AI is changing their jobs, with a quiz, a career map and a Path Finder for every guest.</p>
<h2>In a one-on-one</h2>
<ol class="plan">
<li><strong>5 minutes. Find a spark.</strong> The student takes the five-minute \u201cWhat\u2019s Your Spark?\u201d quiz for one series on a phone or laptop. The result names the guests to hear first.</li>
<li><strong>5 minutes. Open the career map.</strong> Look at the series\u2019 Career Landscape Map together and pick one job that sounds interesting. Numbered dots show which guests connect to each job.</li>
<li><strong>3 minutes. Read the Path Finder.</strong> Open that guest\u2019s page and read their path from college to today. Ask which turn surprised them.</li>
<li><strong>2 minutes. Check the facts and set a next step.</strong> The Career library shows what a job is like, ways in, and U.S. Department of Labor pay. If a job isn\u2019t there, use the career facts list on the Start here page. The student listens to one episode before your next meeting.</li>
</ol>
<h2>Careers and guests by series</h2>
<table><thead><tr><th>Series</th><th>Careers with official facts</th><th>Guests</th></tr></thead><tbody>{rows}</tbody></table>
<h2>If a four-year degree isn\u2019t the plan</h2>
<p>The Career library has {len(careers.CAREERS)} jobs guests talked about, and {len(no_degree)} of them don\u2019t need a four-year degree, including {", ".join(EXAMPLES[:-1])} and {EXAMPLES[-1]}. Choose \u201cNo four-year degree needed\u201d to see them all.</p>
<h2>Questions that open things up</h2>
<p>What part of this person\u2019s day would you enjoy, and what would you skip? \u00b7 Which class you\u2019re taking now shows up in their path? \u00b7 What would you ask this guest if you could?</p>
<div class="qrpair">
<div class="qrrow">{qr("https://pathsofcuriosity.com/start-here.html?src=counselor")}<p><strong>Start here (students):</strong> quizzes, career facts.<br/>pathsofcuriosity.com/start-here.html<br/><strong>Class guides:</strong><br/>pathsofcuriosity.com/teach-this.html</p></div>
<div class="qrrow">{qr("https://pathsofcuriosity.com/careers.html?src=counselor")}<p><strong>Career library:</strong> {len(careers.CAREERS)} jobs, with a filter for no four-year degree.<br/>pathsofcuriosity.com/careers.html</p></div>
</div>
<p class="foot">\u00a9 2026 Paths of Curiosity in an AI World \u00b7 Created by Acadia &amp; Alora Holve \u00b7 Free to share and adapt for non-commercial use (CC BY-NC-SA 4.0) \u00b7 pathsofcuriosity@gmail.com</p>'''
    return page("Counselor guide: a 15-minute career conversation", body, "guide")

(OUT / "press_release.html").write_text(release(), encoding="utf-8")
(OUT / "counselor_guide.html").write_text(counselor(), encoding="utf-8")
subprocess.run(["node", str(REPO / "tools" / "handouts" / "render.js"), str(REPO)], check=True)
