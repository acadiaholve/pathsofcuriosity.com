"""The career quiz for the whole show: career-quiz.html, with js/career-quiz.js and css/career-quiz.css.

How the matching works: every answer adds points to a few tags. Each guest and job below carries tags too.
The page adds up a student's points and picks the guests and jobs that share the most.
  topics  health law space money tech hands arts learn
  ways    care dig numbers fix argue make plan
"care:2" means 2 points; a tag without a number is 1 point.
A new guest needs a line in GUESTS and a new job a line in JOBS; the build says so if one is missing.
After any change run  node tools/guest-pages/check_quiz.js .  to see that every guest and job can still come up.
Answers never leave the page: the privacy page promises it. Don't put them in the address, save them or count them.
"""
import html, json, re, sys
import connect
import careers, teach_this
from listening_notes import BEFORE
e = html.escape

# What the result says: "You like health and helping people."
TOPICS = {"health": "health", "law": "fairness and the law", "space": "space and physics", "money": "money and how people choose",
          "tech": "technology", "hands": "hands-on work", "arts": "art and stories", "learn": "teaching and learning"}
WAYS = {"care": "helping people", "dig": "digging into questions", "numbers": "numbers and code", "fix": "building and fixing",
        "argue": "speaking up", "make": "creating things", "plan": "getting people organized"}

QUESTIONS = [
    ("Which video would you watch first?", [
        ("How a watch could spot an illness", "health:3 tech"),
        ("Can the police track your phone?", "law:3 tech:0.5"),
        ("What happens when black holes collide", "space:3"),
        ("Why we buy things we don\u2019t need", "money:3"),
        ("How to build your first app", "tech:3 numbers:0.5"),
        ("A busy night in a restaurant kitchen", "hands:3 fix:0.5"),
        ("How an artist draws a comic", "arts:3 make:0.5")]),
    ("What would you most like to work on?", [
        ("Helping sick people get better", "health:3 care:0.5"),
        ("Making rules fairer", "law:3 argue:0.5"),
        ("Working out how the universe began", "space:3 dig:0.5"),
        ("Helping people make good choices with money", "money:3"),
        ("Making technology safer and easier to use", "tech:3"),
        ("Keeping homes, farms and machines running", "hands:3 fix:0.5"),
        ("Making stories, music or art", "arts:3 make:0.5"),
        ("Helping students learn", "learn:3 care:0.5")]),
    ("Your group has a project. What do you do first?", [
        ("Look things up and ask questions", "dig:2"),
        ("Make sure everyone gets heard", "care:2"),
        ("Work on the numbers or the code", "numbers:2"),
        ("Build the model", "fix:2"),
        ("Write it or design how it looks", "make:2"),
        ("Make a plan and keep us on time", "plan:2"),
        ("Get ready to argue our side", "argue:2")]),
    ("You have a free Saturday. What sounds best?", [
        ("Helping a younger kid or caring for animals", "care:2 learn:0.5"),
        ("Fixing, cooking or building something", "fix:2 hands"),
        ("Solving a puzzle or writing code", "numbers:2 tech:0.5"),
        ("Reading about something I\u2019m curious about", "dig:2"),
        ("Making a video, a song or a story", "make:2 arts:0.5"),
        ("Speaking up about something I care about", "argue:2 law:0.5"),
        ("Planning a trip or an event", "plan:2")]),
    ("Where can you picture yourself working?", [
        ("With patients, students or families", "care:2 health:0.5 learn:0.5"),
        ("In a lab or at a computer, on a hard problem", "dig numbers space:0.5"),
        ("On my feet, with tools in my hands", "fix:2 hands:1.5"),
        ("In a courtroom or a meeting, talking it through", "argue plan law:0.5"),
        ("Wherever I can make things for an audience", "make:2 arts:0.5")]),
    ("An AI tool gives you an answer. What\u2019s your first thought?", [
        ("Is it right? I\u2019d check.", "dig:1.5"),
        ("Could it hurt someone?", "argue law:0.5 care:0.5"),
        ("How does it work?", "numbers tech:0.5"),
        ("Could it save people time?", "plan:1.5"),
        ("I\u2019d rather work it out myself.", "make:0.5 fix hands:0.5")]),
]
# The last question sets which jobs can come up (careers.py "school"), not the match
SCHOOL_Q = ("How much school after high school sounds right today?", [
    ("Less than four years: a job, an apprenticeship or a two-year degree", "none some"),
    ("A four-year college degree", "none some college"),
    ("College and then more school", "none some college grad"),
    ("I\u2019m not sure yet", "any")])

L, AM, WA, PA, HO, GO = careers.L, careers.AM, careers.WA, careers.PA, careers.HO, careers.GO
WE, DU, GR, SR, OK, LE = careers.WE, careers.DU, careers.GR, careers.SR, careers.OK, careers.LE
BH, KL, RO, SA, TO, DI = careers.BH, careers.KL, careers.RO, careers.SA, careers.TO, careers.DI
WH, SP, ZE, OS, KU, GH = careers.WH, careers.SP, careers.ZE, careers.OS, careers.KU, careers.GH

GUESTS = {
    L: "health:3 plan:2 care", AM: "health:3 dig:2 numbers", WA: "health:3 care:2 numbers", PA: "health:3 tech care:2 plan", HO: "health:3 law dig argue", GO: "tech:3 health:2 fix:2",
    WE: "law:3 tech argue:3", DU: "law:3 money dig argue:2", GR: "law:3 tech dig:2 care", SR: "tech:2 arts:2 law:2 make care", OK: "law:3 argue:2 care:2", LE: "law:2 learn:3 plan:2",
    BH: "money:3 dig:2 plan", KL: "money:3 law argue:2 numbers", RO: "money:2 tech:2 arts dig make", SA: "tech:3 hands argue:2 make", TO: "learn:3 tech:2 care:2 dig", DI: "money:3 tech numbers:3",
    WH: "space:3 arts:2.5 make:3", SP: "space:3 learn dig:2 fix", ZE: "space:3 learn make care", OS: "space:3 tech numbers:3", KU: "space:3 tech hands fix:3", GH: "space:2 tech:2 hands dig plan make",
}
JOBS = {
    "registered-nurse": "health:3 care:3", "respiratory-therapist": "health:3 care:2 fix", "medical-receptionist": "health:3 plan:2 care", "medical-scribe": "health:3 make dig",
    "pediatrician": "health:3 care:2 dig learn:0.5", "emergency-physician": "health:3 care:2 plan", "nurse-practitioner": "health:3 care:3 dig:0.5", "physician-assistant": "health:3 care:2 fix",
    "veterinarian": "health:3 care:2 hands fix:0.5", "health-informatics-specialist": "health:3 tech:2 numbers", "hospital-manager": "health:3 plan:3", "chief-information-officer": "tech:3 health plan:3",
    "epidemiologist": "health:3 dig:3", "biostatistician": "health:3 numbers:3", "biomedical-engineer": "health:2 tech:2 fix:3", "clinical-psychologist": "health:3 care:2 dig learn:0.5",
    "community-organizer": "law:3 argue:2 plan:2", "lawyer": "law:3 argue:3", "judge": "law:3 dig argue:2", "judicial-law-clerk": "law:3 dig:2 make", "policy-analyst": "law:3 money dig:2 argue",
    "ai-auditor": "law:2 tech:3 dig:2", "journalist": "arts:2 law:2 dig:2 make:2 argue",
    "rideshare-driver": "money hands:2 care plan", "bank-loan-officer": "money:3 care:2", "research-assistant": "learn:2 health money space dig:3 numbers", "high-school-teacher": "learn:3 care:2 make",
    "school-counselor": "learn:3 care:3", "college-professor": "learn:3 dig:3", "economist": "money:3 dig:2 numbers", "ethnographer": "money:2 learn arts dig:2 care", "financial-analyst": "money:3 numbers:3",
    "management-consultant": "money:3 plan:3", "project-manager": "tech:3 plan:3", "software-developer": "tech:3 numbers:3", "information-security-analyst": "tech:3 law:2 dig numbers",
    "computer-scientist": "tech:3 numbers:2 dig:2", "electrical-engineer": "tech:3 space hands fix:3", "chemical-engineer": "tech:2 space:2 fix:2 dig", "physicist": "space:3 dig:3 numbers", "astronomer": "space:3 numbers:2 dig",
    "electrician": "hands:3 tech fix:3", "plumber": "hands:3 fix:3", "machinist": "hands:3 space:2 numbers fix:2", "farm-equipment-mechanic": "hands:3 tech:2 fix:3", "farmer": "hands:3 care plan fix",
    "chef": "hands:3 arts:2 make:2 plan", "cartoonist": "arts:3 make:3", "musician": "arts:3 make:2 learn", "podcast-producer": "arts:3 tech plan make:2", "writer": "arts:3 dig:2 make:2",
}

def tags(s):
    out = {}
    for t in s.split():
        k, _, n = t.partition(":")
        if k not in TOPICS and k not in WAYS: sys.exit(f"career_quiz.py: unknown tag {k}")
        out[k] = float(n or 1)
    return out

def data():
    """What the page's script needs. Words shown to students are in the page itself."""
    missing = [c["slug"] for c in careers.CAREERS if c["slug"] not in JOBS]
    if missing: print("CAREER QUIZ: add these jobs to JOBS in career_quiz.py:", ", ".join(missing))
    return {"topics": TOPICS, "ways": WAYS, "answers": [[tags(t) for _, t in qs] for _, qs in QUESTIONS], "school": [s for _, s in SCHOOL_Q[1]], "majors": connect.quiz_majors(JOBS)[0],
            "guests": {s: tags(t) for s, t in GUESTS.items()},
            "jobs": {s: {"tags": tags(t), "school": careers.BY[s]["school"], "guests": careers.guests_of(careers.BY[s])} for s, t in JOBS.items()}}

def _plain(s): return html.unescape(re.sub(r"<[^>]+>", "", s))

def _guest(g):
    ep = g["episode"]; mins = teach_this.length(ep); name = e(g["name"]); url = f'guests/{g["slug"]}.html'
    star = ' <a class="fn" href="#family-note" aria-label="Family member, see note below">*</a>' if g["family"] else ""
    before = BEFORE.get((g["q"], g["ep"]))
    note = f'<p class="cq-before"><strong>Before you listen:</strong> {e(before)}</p>' if before else ""
    return (f'<li class="cq-guest" data-guest="{g["slug"]}"{" data-family" if g["family"] else ""} hidden><h4><a href="{url}">{name}</a>{star}</h4><p class="cq-role">{e(g["role_short"])} \u00b7 {mins} minutes</p>'
            f'<p>{e(_plain(ep["focus"]))}</p><p class="cq-why" hidden></p>{note}<p class="cq-go"><a class="btn solid" href="{url}">Hear this episode<span class="sr-only">: {name}</span></a></p></li>')

def _job(c):
    return (f'<li class="cq-job" data-job="{c["slug"]}" hidden><h4><a href="{careers.href(c)}">{e(c["name"])}</a></h4><p>{e(careers.blurb(c))}</p>'
            f'<p class="cq-school">{careers.SCHOOL[c["school"]]}</p></li>')

def body(series, gs, qr):
    new = [g["name"] for g in gs if g["slug"] not in GUESTS]
    if new: print("CAREER QUIZ: add to GUESTS in career_quiz.py so the quiz can suggest them:", ", ".join(new))
    total = len(QUESTIONS) + 1
    steps = ""
    for i, (q, opts) in enumerate(QUESTIONS + [SCHOOL_Q]):
        li = "".join(f'<label class="cq-opt"><input type="radio" name="q{i + 1}" value="{n}"/><span>{e(t)}</span></label>' for n, (t, _) in enumerate(opts))
        steps += f'<fieldset class="cq-step" {"" if i == 0 else "hidden"}><legend tabindex="-1"><span class="cq-num">Question {i + 1} of {total}</span> {e(q)}</legend><div class="cq-opts">{li}</div></fieldset>\n'
    quizzes = "".join(f'<li><a href="{next(h for t, h, n in s["res"] if "quiz" in t)}">{e(s["title"])}</a></li>' for s in series.values())
    fam = series[1]["family"]
    blob = json.dumps(data(), ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    return f'''<main id="main">
<div class="hero"><div class="wrap">
  <p class="eyebrow">For students</p>
  <h1>Career quiz</h1>
  <p class="lede">Not sure what you want to do? Answer {total} questions, and we\u2019ll suggest an episode to start with and jobs to look up.</p>
</div></div>
<section id="cq-quiz" aria-label="Quiz"><div class="wrap">
  <noscript><p class="note">This quiz needs JavaScript. These four work on paper too:</p><ul class="t-list">{quizzes}</ul></noscript>
  <noscript><style>#cq-form {{ display: none; }}</style></noscript>
  <form id="cq-form">
    <div class="cq-bar" aria-hidden="true"><span></span></div>
{steps}    <p class="cq-error" id="cq-error" role="alert"></p>
    <div class="btns"><button class="btn" type="button" id="cq-back" hidden>Back</button><button class="btn solid" type="submit" id="cq-next">Next</button></div>
    <p class="fine">There are no wrong answers. We never see what you pick.</p>
  </form>
</div></section>
<section id="cq-result" aria-labelledby="cq-title" hidden><div class="wrap">
  <h2 id="cq-title" tabindex="-1"></h2>
  <p>Here\u2019s where we\u2019d start. This is a suggestion, not a test, so skip anything that isn\u2019t you.</p>
  <h3 class="cq-h">Listen to this first</h3>
  <ul class="cq-list" id="cq-first"></ul>
  <h3 class="cq-h">Then try</h3>
  <ul class="cq-list two" id="cq-more"></ul>
  <h3 class="cq-h">Jobs to look up</h3>
  <p class="cq-mix" id="cq-mix" hidden>You weren\u2019t sure about school, so this list has a mix.</p>
  <ul class="cq-list jobs" id="cq-jobs"></ul>
  <div id="cq-majors-box" hidden><h3 class="cq-h">Majors to explore</h3>
  <ul class="mj-chips" id="cq-majors"></ul></div>
  <p class="note" id="family-note" hidden>* {e(fam)}</p>
  <div class="btns"><button class="btn" type="button" id="cq-print">Print my results</button><button class="btn" type="button" id="cq-change">Change my answers</button><button class="btn" type="button" id="cq-again">Start over</button><a class="btn" href="careers.html">See all {len(careers.CAREERS)} jobs</a></div>
  <p class="fine">Want a tested career assessment? Try the U.S. Department of Labor\u2019s free <a href="https://www.mynextmove.org/explore/ip">O*NET Interest Profiler</a>.</p>
  <div class="cq-print"><div class="cq-qr" aria-hidden="true">{qr}</div><p>Paths of Curiosity in an AI World, a free podcast about careers and AI.<br/>pathsofcuriosity.com/career-quiz.html</p></div>
</div></section>
<div id="cq-store" hidden><ul>{"".join(_guest(g) for g in gs if g["slug"] in GUESTS)}</ul><ul>{"".join(_job(careers.BY[s]) for s in JOBS)}</ul><ul>{connect.quiz_majors(JOBS)[1]}</ul></div>
</main>
<script type="application/json" id="cq-data">{blob}</script>
'''
