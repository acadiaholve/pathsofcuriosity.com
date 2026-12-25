"""Build the timer slides for each kit: one web page that works offline, plus a low-ink PDF of the same slides.
Usage: python3 build_slides.py OUTPUT_DIR   (needs node with Playwright)"""
import base64, importlib, pathlib, re, subprocess, sys
from kitlib import EXTRAS, REPO, AND, a, e, table
OUT = pathlib.Path(sys.argv[1]).resolve(); OUT.mkdir(parents=True, exist_ok=True)
HERE = pathlib.Path(__file__).resolve().parent
font = lambda fam, f, w: f"@font-face{{font-family:'{fam}';font-weight:{w};font-display:swap;src:url(data:font/woff2;base64,{base64.b64encode((REPO/'fonts'/f).read_bytes()).decode()}) format('woff2')}}"
FONTS = font("DM Sans", "DMSans-normal-latin-1.woff2", "300 800") + font("Playfair Display", "PlayfairDisplay-normal-latin-7.woff2", "400 900")
CSS = (HERE / "slides.css").read_text(); JS = (HERE / "slides.js").read_text()
ul = lambda xs: "<ul>" + "".join(f"<li>{x}</li>" for x in xs) + "</ul>"
cells = lambda xs, what="Card": '<ol class="cells">' + "".join(f'<li class="{c}"><span>{what} {i}</span> <strong>{t}</strong></li>' for i, (t, c) in enumerate(xs, 1)) + "</ol>"
def timer(mins, name, phases=None):
    p = ' data-phases="' + e("|".join(f"{m}~{t}" for m, t in phases)) + '"' if phases else ""
    return f'<p class="timer"><button type="button" data-min="{mins}" data-name="{e(name)}"{p}>Start the {mins}-minute timer</button><span class="paper">{mins} minutes</span></p>'
step = lambda k, word: next(s for s in k["steps"] if word in s[1])
MEET = {
 1: [(1, "Hospital leader opens"), (1, "Emergency doctor"), (1, "Nurse"), (1, "Data scientist"), (1, "Family member"), (1, "Safety officer"), (2, "Questions from anyone"), (2, "Twist card"), (2, "Leader decides")],
 2: [(1, "Judge opens"), (1, "Larkfinch’s lawyer"), (1, "Jordan Lane’s lawyer"), (1, "Technology expert"), (1, "Document reviewer"), (1, "Clerk reads the best points"), (2, "Questions from anyone"), (2, "Twist card"), (2, "Judge decides")],
 3: [(1, "Principal opens"), (1, "Behavioral scientist"), (1, "Data analyst"), (1, "Student representative"), (1, "Librarian"), (1, "Fairness reviewer"), (1, "Questions from anyone"), (2, "Twist card"), (2, "Principal decides")],
 4: [(1, "Lead scientist opens"), (1, "Astronomer"), (1, "Data scientist"), (1, "Skeptic"), (1, "Detector engineer"), (1, "Science communicator"), (2, "Questions from anyone"), (2, "Twist card"), (2, "Lead scientist decides")]}
def results(k, m):
    """Slides that show what the AI did, then the answers."""
    q = k["q"]
    if q == 1:
        return [("Check the AI", "What did the AI say?", "<p>Copy each score onto your sheet. A higher score means the AI is more worried.</p>" + cells([(str(c[3]), "") for c in m.CARDS], "Patient") + timer(step(k, "Check")[0], "Check the AI")),
          ("Check the AI", "Who had sepsis?", cells([("Sepsis" if c[4] else "No sepsis", "yes" if c[4] else "") for c in m.CARDS], "Patient") + "<p>How many did your group catch? Now fill in the alarm table on your sheet.</p>"),
          ("Check the AI", "The finished table", table(["Alarm rings at", "Alarms", "Caught", "False alarms", "Missed"], [[f"{l} or higher", *m.at(l)] for l in (40, 60, 80)]) + "<p><strong>There is no perfect line.</strong> Which mistake would you rather make?</p>")]
    if q == 3:
        return [("Test it", "Does your nudge work?", ul(["Pick one fair idea to test.", "Roll <strong>12 times</strong> for the usual library and <strong>12 times</strong> for the nudge.", "Write down every number. Don’t skip or redo any.", "Each roll is one student. You’ll get the secret rule at the end."]) + timer(step(k, "Test it")[0], "Test it")),
          ("Test it", "The secret rule", '<div class="pair"><div><h3>Usual library</h3><p class="big">1 or 2</p><p>means the student borrowed a book.</p></div><div><h3>With the nudge</h3><p class="big">1, 2 or 3</p><p>means the student borrowed a book.</p></div></div>'),
          ("Add it up", "Your group and the whole class", ul(["Count how many students borrowed a book in each of your two groups.", "Add every group’s totals together on the board.", "Did your group and the class agree? If not, what might explain it?"]) + timer(step(k, "Add it")[0], "Add it up"))]
    rows = m.CARDS if q == 2 else m.S
    ans, ai = ((lambda c: c[4]), (lambda c: c[5])) if q == 2 else ((lambda c: c[3]), (lambda c: c[4]))
    W = m.W; right = sum(ans(c) == ai(c) for c in rows); yes = sum(map(ans, rows)); hit = sum(ans(c) and ai(c) for c in rows); wrong = [i for i, c in enumerate(rows, 1) if ans(c) != ai(c)]
    return [("Check the AI", "What did the AI pick?", "<p>Copy the AI’s choices onto your sheet.</p>" + cells([(W[ai(c)], "yes" if ai(c) else "") for c in rows]) + timer(step(k, "Check")[0], "Check the AI")),
      ("Check the AI", "The answers" if q == 2 else "Which cards pass the test?", cells([(W[ans(c)], "yes" if ans(c) else "") for c in rows]) + "<p>Count what your group found, missed and picked by mistake.</p>"),
      ("Check the AI", f"The AI got {right} of 12 right", ul([f"It found <strong>{hit} of the {yes}</strong> that mattered." if q == 2 else f"It found <strong>{hit} of the {yes}</strong> that pass.", f"It got cards <strong>{AND(wrong)}</strong> wrong.", "Did your group do better? What did you notice that the AI didn’t?"] + (["Card 8 passes the test, but nobody knows yet if it’s real. That’s what your meeting is about."] if q == 4 else [])))]
def slides(k, m):
    x, q = EXTRAS[k["q"]], k["q"]; vid, start = k["video"]; w = k["steps"][0]
    clock = re.search(r"Start at ([\d:]+) and stop at ([\d:]+)", w[2]); jobs = [[j["job"], j["train"], j["pay"]] for j in x["jobs"]]
    first = next(s for s in k["steps"] if s[1] in ("Choose four", "Sort", "Judge the ideas")); meet = next(s for s in k["steps"] if s[1].startswith("Hold the")); assert sum(p[0] for p in MEET[q]) == meet[0]
    clip = {1: "Dr. Gabriel Wardi", 2: "Jennifer Leonard", 3: "Dr. Syon Bhanot", 4: "Dr. Michael Zevin"}[q]
    last = k["steps"][-1]; share = [s for s in k["steps"] if s[1] == "Share"]
    S = [("Watch", f"Watch: {clip}", f'<p>{a(f"https://www.youtube.com/watch?v={vid}&amp;t={start}s", "Open the video at " + clock[1])}. Stop at {clock[2]}.</p>' + ("<p><strong>Heads-up:</strong> it talks about patients dying.</p>" if q == 1 else "") + f'<p class="rule"><strong>Listen for:</strong> {x["listen"]}</p>'),
      ("Read", k["case_title"], ul(x["story"]) + timer(k["steps"][1][0], "Read")),
      (first[1], x["task"][0], (f"<p>{x['task'][1][0]}</p>" + ul(x["task"][1][1:]) if x["task"][1][0].endswith(":") else ul(x["task"][1])) + timer(first[0], first[1]))]
    S += results(k, m)
    S += [("Prepare", "Get ready for your role", ul(["Read your role card.", "Pick <strong>two facts</strong> to use.", "Pick <strong>one question</strong> to ask someone else.", "Would you rather not speak? Share a role, or write the points for a partner to read."]) + timer(step(k, "Prepare")[0], "Prepare")),
      ("Meeting", meet[1], '<ol class="order">' + "".join(f"<li>{t} <span>{n} min</span></li>" for n, t in MEET[q]) + "</ol>" + timer(meet[0], "Meeting", MEET[q])),
      ("Twist", x["twist"][0], "".join(f"<p>{p}</p>" for p in x["twist"][1]) + f'<p class="rule"><strong>{x["twist"][2]}</strong></p>'),
      ("Share", x["choice"], '<ol class="abc" type="A">' + "".join(f"<li>{o}</li>" for o in x["options"]) + "</ol><p>Tell the class your choice, your best reason and <strong>what you’re giving up</strong>.</p>" + (timer(share[0][0], "Share") if share else timer(last[0], "Share, talk and write"))),
      ("Talk and write", "Talk about it", "<ol>" + "".join(f"<li>{t[0]}</li>" for t in k["talk"][:2]) + "</ol><p>Then finish the last part of your sheet.</p>" + (timer(last[0], "Talk and write") if share else "")),
      ("Jobs", "Jobs in this kit", table(["Job", "Usual training", "Typical pay a year"], jobs) + f'<p class="src">{x.get("jobs_note", "") + " " if x.get("jobs_note") else ""}Half of U.S. workers in each job earned more in 2025, and half earned less. Source: {a("https://www.bls.gov/ooh/", "U.S. Bureau of Labor Statistics")}.</p>')]
    return S
def page(k, S):
    n = len(S) + 1
    body = f'<section class="slide title" id="s1" aria-labelledby="h1"><p class="kick">Paths of Curiosity · {e(k["series"])}</p><h1 id="h1" tabindex="-1">{k["title"]}</h1><p>{k["lead"]}</p><p class="src">The people, places and results in this activity are made up. Created by Acadia and Alora Holve.</p></section>'
    for i, (kick, t, b) in enumerate(S, 2):
        body += f'<section class="slide" id="s{i}" aria-labelledby="h{i}"><header><p class="kick">{kick}</p><h2 id="h{i}" tabindex="-1">{t}</h2></header><div class="in">{b}</div><p class="foot">{k["title"]} · pathsofcuriosity.com · {i} of {n}</p></section>'
    return f'''<!DOCTYPE html>
<html lang="en-US"><head><meta charset="UTF-8"/><meta name="viewport" content="width=device-width, initial-scale=1"/><meta name="robots" content="noindex"/>
<title>{k["title"]}: class slides with timers | Paths of Curiosity in an AI World</title><style>{FONTS}{CSS}</style></head>
<body><main>{body}</main>
<nav aria-label="Slides"><button type="button" id="prev">Back</button><span id="where" aria-live="polite">1 of {n}</span><button type="button" id="next">Next</button>
<div id="clock" hidden><span id="what"></span> <strong id="left" role="timer"></strong><button type="button" id="pause">Pause</button><button type="button" id="stop">Clear</button></div><p id="say" class="vh" role="status"></p></nav>
<script>{JS}</script></body></html>'''
if __name__ == "__main__":
    for q in (1, 2, 3, 4):
        m = importlib.import_module(f"kit_q{q}"); f = OUT / f"Q{q}_Activity_Slides.html"; f.write_text(page(m.KIT, slides(m.KIT, m)))
        subprocess.run(["node", str(HERE / "render_slides.js"), str(f), str(f).replace(".html", ".pdf")], check=True); print(f.name)
