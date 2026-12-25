"""Shared layout for the activity kits. Each kit is a dict in kit_q1.py to kit_q4.py; build_kits.py turns it into PDFs."""
import base64, html, os, pathlib
from extras import EXTRAS
REPO = pathlib.Path(os.environ.get("REPO") or pathlib.Path(__file__).resolve().parents[3]).resolve()
e = html.escape
QR = "data:image/png;base64," + base64.b64encode((REPO / "Q4 Resources/qr-pathsofcuriosity.png").read_bytes()).decode()
LINE = '<div class="line"></div>'
QRIMG = f'<img class="qr" src="{QR}" alt="QR code to pathsofcuriosity.com"/>'
AND = lambda x: ", ".join(map(str, x[:-1])) + " and " + str(x[-1])
a = lambda u, t: f'<a href="{u}">{t}</a>'
lead = lambda inner: f'<div class="lead"><div>{inner}</div>{QRIMG}</div>'
def table(head, rows, cls=""):
    th = "".join(f'<th scope="col">{h}</th>' if h else "<td></td>" for h in head)
    return f'<table class="{cls}"><thead><tr>{th}</tr></thead><tbody>' + "".join(f'<tr><th scope="row">{r[0]}</th>' + "".join(f"<td>{c}</td>" for c in r[1:]) + "</tr>" for r in rows) + "</tbody></table>"
two = lambda h1, t1, h2, t2: f'<div class="two"><div class="box"><h4>{h1}</h4><p>{t1}</p></div><div class="box"><h4>{h2}</h4><p>{t2}</p></div></div>'
abc = lambda *o: '<ol class="abc" type="A">' + "".join(f"<li><strong>{x}</strong> {y}</li>" for x, y in o) + "</ol>"
grid = lambda cells, cls="": f'<div class="cards {cls}">' + "".join(f'<article class="card">{c}</article>' for c in cells) + "</div>"
ticks = lambda *o: '<ul class="tick">' + "".join(f"<li>{x}</li>" for x in o) + "</ul>"
boxes = lambda x, y: f'<div class="two grow"><div class="write"><p>{x}</p></div><div class="write"><p>{y}</p></div></div>'
NAMES = f'<div class="names"><p>Name</p>{LINE}<p>Group</p><div class="line short"></div></div>'
sort_table = lambda cols, n=12: table(["Card"] + cols, [[i] + [""] * len(cols) for i in range(1, n + 1)], "sort")
own = lambda q: f"<h3>6. On your own</h3><p>{q}</p>{LINE*2}<p>One job from today I’d like to learn more about, and why:</p>{LINE*2}"

k_slides = lambda k: f'Q{k["q"]}_Activity_Slides.html'
def twist_card(x):
    t, ps, ask = x["twist"]
    return f'<h3>{t}</h3>' + "".join(f"<p>{p}</p>" for p in ps) + f'<p class="ask"><strong>{ask}</strong></p>'
def jobs_page(x):
    rows = [[j["job"], j["does"], j["train"], j["pay"]] for j in x["jobs"]]
    links = ", ".join(a(j["url"], j["job"].lower()) for j in x["jobs"])
    return (f"<p>These are real jobs from a story like today’s. At least one usually takes less than a four-year degree.</p>" + table(["Job", "What they do", "Usual training", "Typical pay a year"], rows, "jobs") +
      (f'<p class="small jn">{x["jobs_note"]}</p>' if x.get("jobs_note") else "") +
      "<h3>Try one of these this year</h3><ul>" + "".join(f"<li>{t}</li>" for t in x["tries"]) + "</ul>" +
      f"<h3>Which role felt most like you?</h3><p>Name the part of it you liked, even if you don’t want the job.</p>{LINE*2}<p>One question I’d ask someone who does this job:</p>{LINE}" +
      f'<p class="std">Typical pay is the U.S. median for May 2025: half of workers earned more and half earned less. Training is the usual way in, and there can be others. Source: U.S. Bureau of Labor Statistics ({links}).</p>')
def family_note(k, x):
    n, slug, does = x["guest"]
    return f'''<article class="note"><h3>A note for families: {k["title"]}</h3><p>{x["did"]}</p><p>{x["madeup"]}</p>
<p class="rule"><strong>Ask at dinner:</strong> {x["dinner"]}</p>
<p><strong>Want to hear more?</strong> {n} {does}. Listen or read at {a(f"https://pathsofcuriosity.com/transcripts/{slug}.html", f"pathsofcuriosity.com/transcripts/{slug}")}.{" <strong>Heads-up:</strong> " + x["heads"] if slug in ("gabriel-wardi", "syon-bhanot") else ""}</p>
<p class="nb">Paths of Curiosity in an AI World is a free show about careers and AI, created by Acadia and Alora Holve. There’s nothing to sign up for, and we never see your student’s work. Questions? {a("mailto:pathsofcuriosity@gmail.com", "pathsofcuriosity@gmail.com")}</p></article>'''
def pages(k):
    """[(who, title, html, class, heading level)] in print order."""
    P = []; x = EXTRAS[k["q"]]
    ul = lambda xs: "<ul>" + "".join(f"<li>{x}</li>" for x in xs) + "</ul>"
    P.append(("Teacher page", k["title"], f'''<div class="lead"><p>{k["lead"]}</p>{QRIMG}</div>
<dl class="facts"><div><dt>Time</dt><dd>{k["time"]}</dd></div><div><dt>Who</dt><dd>Grades 9 to 12 and early college, in groups of 4 to 6</dd></div><div><dt>Fits</dt><dd>{k["fits"]}</dd></div><div><dt>You need</dt><dd>{k.get("need", "These pages, scissors and pens. No student devices.")}</dd></div></dl>
<h3>Students will be able to</h3>{ul(k["goals"])}
<h3>What to print</h3>''' + table(["Page", "What", "How many"], [["5", k["case_name"], "One per student or pair"], ["6 and 7", k["card_name"] + ", to cut out", "One set per group"], ["8 to 10", "Role cards, to cut out", "One set per group"], ["11 and 12", "Student sheet, front and back", "One per student"], ["13", "Twist cards, to cut out", "One page for up to six groups"], ["14", "Jobs in this kit", "One per student, or a slide"], ["15", "Family note, to cut in half", "One page for two students"]], "print") +
f'''<h3>Before class</h3>{ul(["Print the cards on one side only. Cut one set per group, then keep the sets in envelopes for your next class.", k["before"], "Keep page 3 to yourself. It has the answers."])}''', "teacher p1", "h1"))
    assert sum(s[0] for s in k["steps"]) == 45, k["title"]
    vid, start = k["video"]
    P.append(("Teacher page", "The 45-minute plan", '<ol class="steps">' + "".join(f'<li><p class="min">{m} min</p><div><h3>{t}</h3><p>{d}</p></div></li>' for m, t, d in k["steps"]) + f'''</ol>
<div class="box"><h3>Make it fit</h3><ul><li><strong>Running behind?</strong> {x["behind"]}</li><li><strong>Only 30 minutes?</strong> {k["short"]}</li><li><strong>Two class periods?</strong> Stop before “Prepare.” Students get ready for their roles at home.</li><li><strong>Student leaders:</strong> this works for a club. One person runs the clock and reads page 3 first.</li></ul></div>
<p class="links">Slides with timers: {a("https://pathsofcuriosity.com/teach/" + k_slides(k), "pathsofcuriosity.com/teach/" + k_slides(k))}<br/>Video: {a(f"https://www.youtube.com/watch?v={vid}&amp;t={start}s", f"youtube.com/watch?v={vid}&amp;t={start}s")} · Transcripts: {a("https://pathsofcuriosity.com/transcripts.html", "pathsofcuriosity.com/transcripts")}</p>''', "teacher plan", "h2"))
    P.append(("Teacher page", "Answers", k["answers"], "teacher dense", "h2"))
    g = k["groups"]
    P.append(("Teacher page", "Groups, discussion and the real world", f'''<h3>Who plays what</h3><ul><li><strong>Group of 4:</strong> {g[0]}</li><li><strong>Group of 5:</strong> {g[1]}</li><li><strong>Group of 6:</strong> {g[2]}</li><li><strong>Two or three people:</strong> {k["pair"]}</li></ul>
<p>If someone would rather not speak, two people can share a role, or one can write the points for a partner to read.</p>
<h3>Questions to talk about</h3><ol class="talk">''' + "".join(f"<li><strong>{q}</strong><br/>Listen for: {l}</li>" for q, l in k["talk"]) + f'''</ol>
<h3>Homework before class</h3><p>You could {k["homework"]}</p><p><strong>Heads-up:</strong> {x["heads"]} <strong>Another choice:</strong> {x["other"]}</p>
<h3>What’s real, and what isn’t</h3>{k["real"]}{k.get("extra", "")}
<p>Need large print or another format? Write to {a("mailto:pathsofcuriosity@gmail.com", "pathsofcuriosity@gmail.com")}.</p>
<p class="std"><strong>Standards:</strong> {k["standards"]}</p>''', "teacher dense", "h2"))
    P.append(("For students", k["case_title"], k["case"], "case", "h2"))
    for t, b in k["cards"]: P.append(("Cut out · one set per group", t, b, "cut", "h2"))
    R = k["roles"]
    for i in (0, 2, 4):
        P.append(("Cut out · one set per group", f"Role cards {i+1} and {i+2}", '<div class="roles">' + "".join(
          f'<article class="role"><h3>{r[0]}</h3><p class="goal">{r[1]}</p><h4>{r[2]}</h4>{ul(r[3])}<div class="two"><div><h4>{r[4]}</h4><p>{r[5]}</p></div><div><h4>{r[6]}</h4><p>{r[7]}</p></div></div><p class="life"><strong>In real life:</strong> {r[8]}</p></article>' for r in R[i:i+2]) + "</div>", "cut", "h2"))
    P.append(("Student sheet · front", *k["sheet1"], "sheet", "h2")); P.append(("Student sheet · back", *k["sheet2"], "sheet", "h2"))
    P.append(("Cut out · one card per group", "Twist cards", f'<p class="how">Give one card, face down, to the person running each meeting. They read it out after the questions. <strong>For teachers:</strong> {x["twist_note"]}</p>' + grid([twist_card(x)] * 6, "twist"), "cut", "h2"))
    P.append(("For students", "Jobs in this kit", jobs_page(x), "jobspage", "h2"))
    P.append(("Cut in half · one per student", "Family note", f'<div class="notes">{family_note(k, x) * 2}</div>', "cut", "h2"))
    assert len(P) == 15, (k["title"], len(P))
    return P
