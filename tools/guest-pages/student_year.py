"""Two pages for students in grades 9 to 12: this-year.html (small things to try, by grade) and my-plan.html (a one-page plan to print).

The 24 things to try are each guest's own "try this" from paths.py, word for word. The grades and times in YEARS are ours.
New guest: add the guest to one grade in YEARS (the build names anyone missing).
Nothing typed or picked on either page is sent, saved or counted. js/this-year.js, js/my-plan.js.
"""
import html, json, sys
import careers
from site_data import HERE, guests
from guest_quotes import said
e = html.escape
H, W, Y = "About an hour", "A few weeks", "All year"
PSAT = "https://satsuite.collegeboard.org/psat-nmsqt/test-dates"
# grade, heading, one line, [(guest, time)], things to do at school, quote
YEARS = [
 ("9", "Try a bit of everything", "You don\u2019t need a plan yet. Find out what\u2019s fun.",
  [("daniel-whiteson", Y), ("shohini-ghose", H), ("ramesh-srinivasan", H), ("jathan-sadowski", H), ("mayank-goel", W), ("artemis-spyrou", H)],
  ["Ask your counselor which math and science classes come next, and what each one leads to.", "Join one club you know nothing about. Go three times before you decide."],
  ("daniel-whiteson", "Pay attention to that voice telling you whether this is your jam", "[Dr. Daniel Whiteson], particle physicist")),
 ("10", "Go deeper on one thing", "Pick something you liked last year and see how far it goes.",
  [("brian-oshea", Y), ("christopher-longhurst", W), ("noah-kurinsky", H), ("erin-holve", W), ("michael-zevin", W), ("veena-dubal", H)],
  ["Ask whether your school has classes that also count for college credit or a career certificate.", "Keep a list of what you do: clubs, jobs, projects and helping at home. You\u2019ll need it in grade 12."],
  ("brian-oshea", "getting as much math, physics, and programming into your brain as you possibly can is, I think, the most important thing to do at that stage", "[Dr. Brian O\u2019Shea], astrophysicist, on preparing for physics research")),
 ("11", "Meet people who do it", "One conversation can tell you more than a week of searching.",
  [("gabriel-wardi", Y), ("julia-adler-milstein", W), ("aaron-klein", H), ("jennifer-leonard", W), ("clarence-okoh", W), ("berkeley-dietvorst", Y)],
  [f'Many students take the <a href="{PSAT}">PSAT/NMSQT</a> at school in October. Ask in September how to sign up.', 'Visit one college and one <a href="other-ways.html">training program</a>, in person or online, and compare them.', 'Before you contact anyone, read <a href="email-someone.html">how to write to them safely</a>.'],
  ("aaron-klein", "just reach out to people. People will respond.", "[Dr. Aaron Klein], economic policy researcher")),
 ("12", "Choose a first step", "It only has to be a good next step, not your whole life.",
  [("kentaro-toyama", H), ("maura-grossman", H), ("syon-bhanot", H), ("natalie-pageler", W), ("nathan-wessler", H), ("alex-rosenblat", W)],
  ["Early in the fall, ask two teachers or bosses if they\u2019ll recommend you.", 'The federal aid form (FAFSA) opens around October 1. Read <a href="paying.html">what to do first</a>.', 'Look up <a href="https://www.apprenticeship.gov/apprenticeship-job-finder">apprenticeships near you</a>, even if you plan on college.'],
  ("nathan-wessler", "What has served me best is to make the best decision I can when that decision is in front of me.", "[Nathan Wessler], civil liberties lawyer")),
]
G = {g["slug"]: g for g in guests()}
_in = [s for y in YEARS for s, _ in y[3]]
if len(_in) != len(set(_in)): sys.exit("student_year.py: a guest is in two grades")
for s in G:
    if s not in _in and G[s].get("try_this"): print(f"TO DO student_year.py: put {s} in a grade in YEARS")

def year_page(hero, pdf_link):
    def item(s, t):
        g = G[s]
        return (f'<li><label><input type="checkbox" value="{s}" autocomplete="off"/><span><strong>{e(g["try_this"])}</strong></span></label>'
                f'<p>{t}. From <a href="guests/{s}.html">{e(g["name"])}</a>, {e(g["role_short"])}.</p></li>')
    tabs = "".join(f'<button type="button" class="btn" data-g="{n}" aria-pressed="false">Grade {n}<span>{h}</span></button>' for n, h, *_ in YEARS)
    body = "".join(f'''<div class="ty-y" id="grade-{n}"><h3 tabindex="-1">Grade {n}: {h.lower()}</h3><p>{d}</p><ul class="ty-i">{"".join(item(s, t) for s, t in it)}</ul>
<h4>At school</h4><ul class="v-list">{"".join(f"<li>{x}</li>" for x in sc)}</ul>{said(*q)}</div>''' for n, h, d, it, sc, q in YEARS)
    return f'''<main id="main" class="v mint">
{hero("For students, grades 9 to 12", "What to try this year", "Pick your grade, tick one or two things, then print your list. Every idea comes from a guest.", "steps")}
<section class="wide" aria-labelledby="pick"><h2 id="pick">What grade are you in?</h2><div class="f-k ty-g" id="ty" hidden>{tabs}</div>
{body}
<div class="ty-l" id="ty-l" hidden><h3>Your list</h3><p id="ty-n" role="status">Nothing yet. Tick one or two things above.</p><ul class="v-list" id="ty-p"></ul><p class="ty-b" id="ty-b" hidden><button type="button" class="btn ink" id="ty-print">Print my list</button> <a class="btn" id="ty-go" href="my-plan.html">Put the first one on a plan</a></p></div>
<p class="fine">We sorted these by grade to help you start. Any of them works in any grade. Nothing you tick is sent or saved.</p></section>
<section class="wide tint" aria-labelledby="more"><h2 id="more">Keep going</h2><ul class="v-list"><li><a href="my-plan.html">Put a job, a way in and a next step on one page</a></li><li><a href="careers.html">See {len(careers.CAREERS)} jobs</a>, each with its own small thing to try</li><li><a href="email-someone.html">Write to someone whose job you like</a></li></ul>
{pdf_link("What_to_Try_This_Year_low-ink.pdf", "All 24 ideas to print or hand out (PDF, 2 pages)")}</section>
</div></main>'''

def year_print():
    row = lambda s, t: f'<li><span class="bx"></span><strong>{e(G[s]["try_this"])}</strong><br/>{t}. From {e(G[s]["name"])}.</li>'
    import re
    strip = lambda s: re.sub(r"<[^>]+>", "", s).replace("Read what to do first.", "Start at pathsofcuriosity.com/paying.").replace("read how to write to them safely", "read pathsofcuriosity.com/email-someone")
    part = lambda y: f'<h2>Grade {y[0]}: {y[1].lower()}</h2><ul class="ty">{"".join(row(s, t) for s, t in y[3])}</ul><p><strong>At school:</strong> {strip(" ".join(y[4]))}</p>'
    return f'''<style>.ty{{list-style:none;padding:0;columns:2;column-gap:22pt}}.ty li{{break-inside:avoid;padding-left:19pt;position:relative;margin:0 0 6pt;font-size:11.5pt;line-height:1.32}}.bx{{position:absolute;left:0;top:2pt;width:11pt;height:11pt;border:1.3pt solid #000}}</style>
<h1>What to try this year</h1><p class="sub">Tick one or two in any grade. Each idea comes from a guest on our podcast. We sorted them by grade.</p>
{part(YEARS[0])}{part(YEARS[1])}<h1 class="new">What to try this year</h1>{part(YEARS[2])}{part(YEARS[3])}<p style="margin-top:8pt"><strong>I\u2019ll try:</strong> <span class="ln" style="width:3.4in"></span> <strong>By:</strong> <span class="ln" style="width:1.3in"></span></p>'''

# ---------- my-plan.html ----------
TRAIN = [("apprenticeship", "An apprenticeship", "A paid job that trains you."), ("community-college", "Community college", "About two years, for a job or the first half of a longer degree."),
         ("certificate", "A certificate", "Weeks or months of training for one kind of job."), ("military", "The military", "A paid job with training, and a legal commitment of several years."), ("unsure", "I\u2019m still deciding", "That\u2019s fine. Compare two ways in first.")]

def plan_data():
    jobs = {}
    for c in careers.CAREERS:
        f = careers.facts(c)
        jobs[c["slug"]] = [c["name"], (f'{careers.money(f["pay"])} {"an hour" if careers.hourly(f) else "a year"}' if f else ""), careers.schooling(c), c["try_"]]
    ways = {k: [n, d] for k, n, d in TRAIN}
    for m in json.loads((HERE.parent.parent / "majors/words.json").read_text(encoding="utf-8")): ways["major-" + m["id"]] = ["College: " + m["name"], m["what"]]
    return {"jobs": jobs, "ways": ways, "steps": {s: g["try_this"] for s, g in G.items() if g.get("try_this")}}

def plan_page(hero, pdf_link):
    d = plan_data(); opt = lambda k, n: f'<option value="{k}">{e(n)}</option>'
    jobs = "".join(opt(k, v[0]) for k, v in sorted(d["jobs"].items(), key=lambda x: x[1][0].lower()))
    maj = "".join(opt(k, v[0][9:]) for k, v in sorted(d["ways"].items(), key=lambda x: x[1][0].lower()) if k.startswith("major-"))
    tr = "".join(opt(k, n) for k, n, _ in TRAIN)
    st = "".join(f'<optgroup label="Grade {y[0]}">{"".join(opt(s, d["steps"][s]) for s, _ in y[3])}</optgroup>' for y in YEARS)
    blob = json.dumps(d, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return f'''<main id="main" class="v mint">
{hero("For students", "My plan, on one page", "One job to look into, one way in and one next step. Print it for yourself, your family or your counselor.", "steps")}
<section class="wide" aria-labelledby="make"><h2 id="make">Fill in what you know</h2><p>Skip anything you\u2019re not sure about, and change it whenever you like.</p>
<div class="v-mail plain" id="mp"><form id="mp-form" class="mp-f" hidden>
<div><label class="v-f" for="mp-name">Your first name</label><input type="text" id="mp-name" maxlength="24" autocomplete="off"/></div>
<div><label class="v-f" for="mp-like">Something you like doing</label><input type="text" id="mp-like" maxlength="70" autocomplete="off" aria-describedby="mp-q"/><p class="mp-h" id="mp-q">Stuck? Take the <a href="career-quiz.html">career quiz</a> and write down your top result.</p></div>
<div><label class="v-f" for="mp-job">A job to look into</label><select id="mp-job" autocomplete="off"><option value="">Pick one</option>{jobs}</select></div>
<div><label class="v-f" for="mp-way">A way in</label><select id="mp-way" autocomplete="off"><option value="">Pick one</option><optgroup label="Ways to train">{tr}</optgroup><optgroup label="A college major">{maj}</optgroup></select></div>
<div><label class="v-f" for="mp-step">Your next step</label><select id="mp-step" autocomplete="off"><option value="">Pick one</option><option value="own">I\u2019ll write my own</option><option value="job" id="mp-sj" hidden disabled>Try the idea for this job</option>{st}</select><div id="mp-ow" hidden><label class="v-f" for="mp-own">Write your step</label><input type="text" id="mp-own" maxlength="110" autocomplete="off"/></div></div>
<div><label class="v-f" for="mp-when">When will you do it?</label><input type="text" id="mp-when" maxlength="40" autocomplete="off"/></div>
<div><label class="v-f" for="mp-ask">Who could help?</label><input type="text" id="mp-ask" maxlength="60" autocomplete="off"/></div></form>
<div><div class="mm-card" id="mp-card" role="group" aria-label="Your plan"><p class="mm-top" id="mp-ex">Example</p><p class="mm-name" id="mp-who">Sam\u2019s plan</p><dl id="mp-dl"></dl><p class="mm-foot">Typical pay means half earn more and half earn less (U.S. Labor Department). pathsofcuriosity.com/my-plan</p></div>
<div class="v-copy" id="mp-row" hidden><button type="button" class="btn ink" id="mp-print">Print my plan</button><button type="button" class="btn" id="mp-clear">Start over</button><p id="mp-said" role="status"></p></div></div></div>
<p class="fine">Nothing you type or pick is sent, saved or counted, so print it before you close the page.</p></section>
<section class="wide tint" aria-labelledby="next"><h2 id="next">Need something to put on it?</h2><ul class="v-list"><li><a href="compare-jobs.html">Compare two jobs</a></li><li><a href="majors/compare.html">Compare two majors</a>, or see <a href="other-ways.html">more ways in</a></li><li><a href="this-year.html">Find something to try this year</a></li></ul>
{pdf_link("My_Plan_low-ink.pdf", "A blank plan to print (PDF, 1 page)")}</section>
</div><script type="application/json" id="mp-d">{blob}</script></main>'''

def plan_print():
    f = '<span class="ln full"></span>'
    q = lambda t, n, h="": f'<h2>{t}</h2>{f"<p>{h}</p>" if h else ""}{f * n}'
    return f'''<h1>My plan, on one page</h1><p class="sub">Skip anything you\u2019re not sure about. Use pencil.</p>
<p>Name: <span class="ln" style="width:2.6in"></span> Date: <span class="ln" style="width:1.6in"></span></p>
{q("Something I like doing", 1)}{q("A job to look into", 1)}{q("Two things I want to find out about it", 2, "Such as typical pay, an ordinary day, or what AI is changing. Look at pathsofcuriosity.com/careers.")}
{q("A way in", 2, "An apprenticeship, community college, a certificate, the military or a college major. Why this one?")}
{q("My next step", 2, "Something small you can finish in a few weeks.")}
<p style="margin-top:8pt"><strong>By when:</strong> <span class="ln" style="width:1.9in"></span> <strong>Who could help:</strong> <span class="ln" style="width:2in"></span></p>
{q("Afterward: what did I learn, and what would I change?", 2)}'''
