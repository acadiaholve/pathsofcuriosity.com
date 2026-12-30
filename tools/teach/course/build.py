"""Build the semester course: a course guide for teachers, a student pack and a syllabus to edit, each as PDF and Word.
Usage: python3 tools/teach/course/build.py OUTDIR   (needs qrcode, python-docx and node with Playwright)
The words are in plan.py. Lesson titles, warnings and standards are read from tools/teach/lessons, so rebuild after changing a lesson."""
import json, pathlib, subprocess, sys, tempfile
HERE = pathlib.Path(__file__).resolve().parent; LES = HERE.parent/"lessons"
sys.path[:0] = [str(HERE), str(LES)]
import html_out, word_out
from lib import BANK, GUESTS, LESSONS, SERIES, clock, light, grid, q, norm, turns, video
from plan import *
import careers, teach_this
from listening_notes import BEFORE

SITE = "https://pathsofcuriosity.com/"
C = dict(title=TITLE, qr=(SITE+"course.html?src=qr", "QR code to the course page on pathsofcuriosity.com"))
BY = {L["slug"]: L for L in LESSONS}
UNIT = {k: SERIES[k] for k in UNITS}
JOB = {j["slug"]: j["name"] for j in careers.CAREERS}
START_CLIP = (772, 1010)
CLASSES = [(w, d, c) for w, W in enumerate(WEEKS, 1) for d, c in enumerate(W["classes"], 1)]
NUMBER = {(w, d): i for i, (w, d, c) in enumerate(CLASSES, 1)}
assert len(CLASSES) == 54 and sorted(c[1] for *_, c in CLASSES if c[0] == "lesson") == sorted(BY), "every lesson must be taught once"
for name, (_, _, s) in STEPS.items(): assert (sum(x[0] for x in s), sum(x[1] for x in s)) == (50, 45), name
for u, (_, s) in SHARE.items(): assert (sum(x[0] for x in s), sum(x[1] for x in s)) == (50, 45), u
assert sum(p for _, p, _ in GRADES) == 100
_said = norm(" ".join(p for _, _, ps in turns(BY["berkeley-dietvorst"]) for p in ps))
assert "Knowing a prediction doesn't tell us the decision yet." in _said

def name(c):
    """Short name for the overview."""
    k, x = c
    if k == "lesson": return BY[x]["title"]
    if k == "careers": return "Careers class"
    if k == "kit": return f"Activity kit: {KITS[x][0]}"
    if k == "plan": return f"Project: {PROJECTS[x]['name']}"
    if k == "make": return "Make the project"
    if k == "share": return "Share the project"
    if k == "check": return "Unit check"
    return STEPS[f"{k}{x}"][0]

def top(label, right, title, sub="", line=""): return ("top", f"Teach This · {label}", right, title, sub, line)
def steps(s):
    rows, a, b = [["50 min", "45 min", "Do this"]], 0, 0
    for x, y, t in s: rows.append([f"**{a} to {a+x}**", f"{b} to {b+y}", t]); a += x; b += y
    return light(rows, [12, 12, 76])
def percent(points, of, lowest): return round(60 + 40*(points-lowest)/(of-lowest))

def weeks_of(unit): return [w for w, W in enumerate(WEEKS, 1) if W["unit"] == unit]
def stop(t): return t + ("" if t[-1] in "?!" else ".")
def fam(L): return "*" if L["g"].get("family") else ""

def guide():
    b = [top("Course guide", "For teachers and families", TITLE, SUB, "18 weeks · 3 classes a week · Grades 9 to 12"),
         ("facts", [("Grades", "9 to 12"), ("Time", "54 classes, 50 or 45 minutes"), ("Fits", "Career elective, advisory, computer science and society, homeschool"), ("Cost", "Free, no account")]),
         ("h2", "The big question"), ("p", BIG),
         ("h2", "By the end, students can"), ("ul", GOALS),
         ("h2", "What this is"),
         ("p", "Paths of Curiosity in an AI World is a podcast where students ask people how AI is changing their work and how they got there. This course puts the 24 interviews from Year 1 in order and adds projects, grading and a plan for every class. The lessons, activity kits and career library are already on the site, and this guide tells you when to use each one."),
         ("box", "**This is new.** No class has tried the course, the lessons or the kits yet. The timings and the scoring are our best guess, so change what doesn't work and tell us at pathsofcuriosity.com/feedback.html."),
         ("ul", ["**You don't need to know about AI.** Each teacher pack has the answers and the facts to have ready.",
                 "**Students don't need an AI tool or an account.** Nothing in the course asks them to use a chatbot.",
                 "**The math is mostly percents and averages.** A few lessons use probability and work it through step by step."]),
         ("break",), top("Course guide", "The plan", "How it fits together"),
         ("p", "The four units can be taught in any order. Each one takes four weeks and follows the same pattern, so students soon know what to expect."),
         light([["In every unit", "Classes", "What happens"],
                ["**Lessons**", "6", "Short clips from an interview, an activity and one paragraph"],
                ["**Careers class**", "1", "A quiz, a guest's path and two real jobs to compare"],
                ["**Activity kit**", "1", "Cards to sort, roles to play and a decision to make"],
                ["**Project**", "3", "One to plan, one to make and one to share"],
                ["**Unit check**", "1", "One question to answer with evidence from two guests"]], [26, 12, 62]),
         ("p", "Week 1 teaches students to listen and to make a case. Alongside the units, each student interviews an adult about their work and turns it into Your Episode, which they share in week 18."),
         ("h2", "Fit it to your schedule"),
         light([["If you have", "Do this"],
                ["**Three classes a week**", "Teach the plan as written."],
                ["**Five classes a week**", "Add the two extra days listed for each week."],
                ["**90-minute blocks**", "Teach two classes in each block. The plan takes 27 blocks."],
                ["**Nine weeks**", "Teach week 1 and any two units. Skip Your Episode or make it optional."],
                ["**One class a week**", "Teach one lesson from each week and assign another as homework. Skip the projects."],
                ["**Fewer days than you hoped**", "Give up the careers class first and send it home. Then drop a lesson. Keep the project."]], [32, 68]),
         ("h2", "Hours"),
         ("p", "Three classes a week come to about 40 to 45 hours in class, and five come to about 68 to 75. Homework adds about an hour a week. A Carnegie unit, the usual measure of high school credit, typically stands for 120 hours of study, so half a credit is about 60. Your school or state decides what counts."),
         ("small", "Source for the hours: Carnegie Foundation, carnegiefoundation.org/what-is-the-carnegie-unit."),
         ("break",), top("Course guide", "The plan", "The semester on one page")]
    rows = [["Week", "Class 1", "Class 2", "Class 3"]]
    for w, W in enumerate(WEEKS, 1):
        cells = [name(c) + (f" ({BY[c[1]]['g']['name'].split()[-1]}{fam(BY[c[1]])})" if c[0] == "lesson" else "") for c in W["classes"]]
        rows.append([f"**{w}**"] + cells)
    b += [("small", "Week 1: getting started. " + " ".join(f"Weeks {weeks_of(u)[0]} to {weeks_of(u)[-1]}: {UNIT[u]}." for u in UNITS) + " Week 18: Your Episode. * The hosts' aunt and uncle."),
          light(rows, [8, 33, 33, 26])]
    b += [("break",), top("Course guide", "Before you start", "Get ready"),
          ("h2", "Two weeks before"),
          ("ul", ["Fill in the syllabus. It is a Word file, so you can change anything.",
                  "Check that YouTube, Spotify or Apple Podcasts plays at your school. If not, print the clip transcripts. Every lesson works without sound.",
                  "Read \"Know before you teach\" near the end of this guide and decide what to tell families.",
                  "Ask your school what it needs before a student interviews or records an adult."]),
          ("h2", "What to print for each student"),
          light([["What", "How much", "When"],
                 ["**Student pack**", "Once, or one unit at a time", "Week 1"],
                 ["**Lesson worksheets**", "Two sheets each, printed on both sides", "The day before each lesson"],
                 ["**Listening Sheet**", "One for each week with homework listening", "Week 1, in a stack"],
                 ["**Activity kit**", "One student sheet each. One set of cards for each group", "Once a unit. Keep the cards in envelopes"]], [28, 40, 32]),
          ("p", "Everything is at pathsofcuriosity.com/lessons.html and pathsofcuriosity.com/teach-this.html. The course pages use little ink as they are, and the kits have a low-ink version."),
          ("h2", "Homework"),
          ("p", "About an hour a week. In most weeks, students pick one of that week's interviews and hear all of it with the Listening Sheet. The interviews run from 19 to 52 minutes. Students who would rather read can use the transcripts. In project weeks, homework goes to the project or to Your Episode."),
          ("h2", "Make it work for everyone"),
          ("ul", ["**Reading instead of listening:** each interview has a full transcript, and each lesson has its clips in print.",
                  "**Writing:** a paragraph can be typed, dictated or said out loud to you. Score it the same way.",
                  "**More support:** each teacher pack has sentence starters and says which step to do together.",
                  "**More challenge:** each worksheet has an extra page.",
                  "**A student who misses class:** the worksheet and printed clips are enough to catch up at home.",
                  "**No one to interview:** Your Episode has a version that uses our interviews instead."])]
    def plan(title, need, s, *more): return [("h2", title), ("p", f"**You need:** {need}"), steps(s), *more]
    b += [("break",), top("Getting started", "Week 1", "Listen, ask and make a case"), ("p", "Three classes that set up everything else. None of them is graded.")] + week(1)[2:]
    b += plan("Class 1. " + STEPS["start1"][0], *STEPS["start1"][1:])
    b += plan("Class 2. " + STEPS["start2"][0], *STEPS["start2"][1:],
              ("small", f"Watch: {video(BY['berkeley-dietvorst'], START_CLIP[0]).replace('https://www.', '')} · Read: pathsofcuriosity.com/transcripts/berkeley-dietvorst.html. This interview comes back in week 11 with other clips."))
    b += plan("Class 3. " + STEPS["start3"][0], *STEPS["start3"][1:], ("h3", "The two samples"), ("ul", SAMPLE_NOTES))
    for u, U in UNITS.items():
        ws = weeks_of(u)
        b += [("break",), top(f"Unit {u}", f"Weeks {ws[0]} to {ws[-1]}", UNIT[u]), ("p", f"**The unit question:** {U['ask']}"), ("small", U["note"])]
        for w in ws: b += ([("break",)] if w == ws[2] else []) + week(w)   # two weeks on a page
    b += [("break",), top("The last week", "Week 18", "Share and look back"), ("p", "Everyone shares Your Episode, and then looks back at what they wrote in week 1.")] + week(18)[2:]
    for i in (1, 2, 3): b += plan(f"Class {51+i}. " + STEPS[f"end{i}"][0], *STEPS[f"end{i}"][1:])
    b.append(("p", "Please don't send us students' recordings or names. We'd love to hear from you about how it went: pathsofcuriosity.com/feedback.html."))
    # plans for classes that come up in every unit and aren't lessons or kits
    b += [("break",), top("Class plans", "Once in every unit", "Careers, projects and unit checks"), ("p", "The lessons and kits have their own plans. These are the plans for the other classes in each unit.")]
    b += plan("Careers class", *STEPS["careers"][1:])
    b.append(light([["Unit", "The question", "Jobs to start with"]] + [[f"**{u}**", f"{a} {t}", ", ".join(JOB[j] for j in js)] for u, (a, t, js) in CAREERS.items()], [8, 46, 46]))
    b += plan("Project, class 1. " + STEPS["plan"][0], *STEPS["plan"][1:]); b += plan("Project, class 2. " + STEPS["make"][0], *STEPS["make"][1:])
    for u, (t, s) in SHARE.items(): b += plan(f"Project, class 3, unit {u}. {t}", "The finished projects.", s)
    b += plan("Unit check", *STEPS["check"][1:])
    # grading
    b += [("break",), top("Grading", "Scoring guides", "How to grade the course"),
          light([["Part", "Share", "How"]] + [[f"**{a}**", f"{p}%", h] for a, p, h in GRADES], [30, 10, 60]),
          ("h2", "Lesson paragraphs: 9 points"), ("p", "Each teacher pack has this guide with details for that lesson."),
          light([["", "Got it (3)", "Almost (2)", "Not yet (1)"]] + [[f"**{a}**", x, y, z] for a, x, y, z in PARA], [14, 34, 28, 24]),
          ("h2", "Projects: 12 points"), ("p", "Two rows are the same every time. The other two are different for each project and are on the project page in the student pack."),
          light([["", "Got it (3)", "Almost (2)", "Not yet (1)"]] + [[f"**{a}**", x, y, z] for a, x, y, z in SHARED_RUB], [16, 34, 26, 24]),
          ("h2", "Your Episode: 15 points"),
          light([["", "Got it (3)", "Almost (2)", "Not yet (1)"]] + [[f"**{a}**", x, y, z] for a, x, y, z in EPISODE_RUB], [18, 36, 25, 21]),
          ("h2", "Turn points into a percent"),
          ("p", "A 1 means \"not yet,\" so a paragraph with all 1s earns 60%, not 33%. If your school grades differently, use its scale."),
          light([["Paragraph"] + [str(n) for n in range(9, 2, -1)], ["**Percent**"] + [str(percent(n, 9, 3)) for n in range(9, 2, -1)]], [23]+[11]*7),
          light([["Project"] + [str(n) for n in range(12, 3, -1)], ["**Percent**"] + [str(percent(n, 12, 4)) for n in range(12, 3, -1)]], [19]+[9]*9),
          light([["Episode"] + [str(n) for n in range(15, 4, -1)], ["**Percent**"] + [str(percent(n, 15, 5)) for n in range(15, 4, -1)]], [23]+[7]*11),
          ("h2", "Keep grading small"),
          ("ul", ["Score one paragraph closely each week and check the rest for being done.", "Give one comment, about the lowest row.", "Let students rewrite one paragraph in each unit for a new score."])]
    # homeschool
    b += [("break",), top("At home", "For homeschool families", "Teach it with one student or a few"),
          ("p", "The course works at a kitchen table. You don't need to prepare a talk. Read the teacher pack, play the clips together and ask the questions."),
          ("h2", "A week at home"),
          ("ul", ["**Three sessions of about 45 minutes,** one for each class in the plan. A lesson often goes faster with one student, so there is time to talk.", "**One full interview** in the car or on a walk.", "**One work session** for the project or Your Episode."]),
          ("h2", "Lessons that need a small change"),
          light([["Lesson", "With one student"]] + [[f"**{BY[s]['title']}** ({BY[s]['g']['name'].split()[-1]}{fam(BY[s])})", t] for s, t in SOLO], [44, 56]),
          ("p", "Where another lesson says \"pairs,\" be the partner. Where it says \"take a vote,\" ask someone at home."),
          ("h2", "The activity kits"),
          ("p", "The kits are written for groups of four to six, so they are a good reason to invite friends or a co-op. With one student, do the card sort and compare it with the AI's answers. Then have your student read all the role cards, speak for the two roles that disagree most and make the final decision."),
          ("h2", "The projects"),
          ("p", "One person can do every project. Ask for one guest or source fewer. For the sharing class, have your student present to family, and let everyone ask a question."),
          ("h2", "Keep a record"),
          ("p", "Save the syllabus, the four projects, the career notebook, the finished episode and a few scored paragraphs. Together they show what your student did if you need to report it. Rules differ by state, so check yours.")]
    # know before
    warn = [L for *_, c in CLASSES if c[0] == "lesson" for L in [BY[c[1]]] if L.get("warn")]
    wk = {c[1]: w for w, _, c in CLASSES if c[0] == "lesson"}
    b += [("break",), top("Know before you teach", "Heavier subjects", "What some interviews cover"),
          ("p", "Most of the course sticks to work, school and science. These lessons need a word before you start. The opinions are the guests' own."),
          ("h2", "In the lesson clips"), light([["Week", "Guest", "What to know"]] + [[f"**{wk[L['slug']]}**", L["g"]["name"], L["warn"]] for L in warn], [9, 23, 68]),
          ("h2", "In the full interviews, for homework"),
          light([["Week", "Guest", "What comes up"]] + [[f"**{wk[s]}**", GUESTS[s]["name"], t] for s, t in sorted(((next(L["slug"] for L in LESSONS if (L["q"], L["ep"]) == k), t) for k, t in BEFORE.items()), key=lambda x: wk[x[0]])], [9, 23, 68]),
          ("p", "A student can always choose a different interview for homework.")]
    # standards
    seen = {}
    for w, _, c in CLASSES:
        if c[0] == "lesson":
            for k, _ in BY[c[1]]["std"]: seen.setdefault(k, set()).add(w)
    allw = "Every lesson"
    rows = [["Standard", "In short", "Weeks"]]
    def row(k, w): s, code, t = BANK[k]; return [f"**{s}**  \n{code}", t, w]
    where = {k: ", ".join(map(str, sorted(v))) for k, v in seen.items()} | dict(sl1=allw, sl3=allw, whst1=allw, asca=allw, sl4="5, 9, 13, 17, 18")
    research = [["**Common Core Literacy**  \nWHST.9-10.7, WHST.11-12.7", "Do short and longer research projects to answer a question", "4 and 5, 8 and 9, 12 and 13, 16 to 18"],
             ["**Common Core Literacy**  \nWHST.9-10.8, WHST.11-12.8", "Gather information from more than one trustworthy source", "4 and 5, 8 and 9, 16 and 17"]]
    for k in BANK:
        if k in where: rows.append(row(k, where[k]))
        if k == "whst1": rows += research
    b += [("break",), top("Standards", "Where they come up", "Standards in the course"),
          ("p", "We matched these ourselves, lesson by lesson. Each teacher pack shows the part of the lesson where a standard comes up. The descriptions are short summaries in our words, so use the official documents for the full text."),
          light(rows, [42, 40, 18]), ("small", "(+) marks math that Common Core sets for students taking advanced courses. We list NGSS practices, and \"supports\" means a lesson helps with a performance expectation but doesn't teach all of it. Health science, computer science and career rows depend on which standards your state uses.")]
    return b

def week(w):
    W = WEEKS[w-1]; rows = [["Class", "What you teach", "Open"]]
    for d, c in enumerate(W["classes"], 1):
        k, x = c; n = NUMBER[(w, d)]
        if k == "lesson":
            L = BY[x]; t = f"**{stop(L['title'])}** Lesson with {L['g']['name']}{fam(L)}"; link = ("link", "Teacher pack", f"{SITE}teach/lessons/{x}_teacher-pack.pdf")
        elif k == "kit": t = f"**{stop(KITS[x][0])}** Activity kit. {KITS[x][1]}"; link = ("link", "Activity kit", f"{SITE}teach/Q{x}_Activity_Kit.pdf")
        elif k == "careers": t = f"**Careers class.** {CAREERS[x][0]}"; link = ("link", "Career library", f"{SITE}careers.html")
        elif k == "plan": t = f"**Start the project: {stop(PROJECTS[x]['name'])}** {PROJECTS[x]['one']}"; link = "Student pack"
        elif k == "make": t = "**Make it.** Groups build the project."; link = "Student pack"
        elif k == "share": t = f"**{SHARE[x][0]}.** Groups share, then each student writes a paragraph."; link = "The projects"
        elif k == "check": t = f"**Unit check.** {UNITS[x]['ask']}"; link = "Unit notes"
        else: t = f"**{STEPS[f'{k}{x}'][0]}**"; link = {"start": "Student pack", "end": "Episodes"}[k]
        rows.append([f"**{n}**", t, link])
    return [("h2", f"Week {w}"), light(rows, [9, 71, 20]), ("p", f"**At home:** {W['home']}"), ("p", "**If you meet every day:**"), ("ul", W["extra"])]

def project_pages(u):
    P = PROJECTS[u]; ws = weeks_of(u)
    return [("break",), top(f"Unit {u} project", f"Weeks {ws[2]} and {ws[3]}", P["name"], P["one"], "Groups of three, or on your own if your teacher agrees"),
            ("p", P["why"]), ("h2", P["pick_h"]), ("ul", P["pick"]), ("h2", "What goes on the page"), ("ol", P["parts"]), ("h2", "What to use"), ("p", P["need"]),
            ("h2", "How it is scored"), light([["", "Got it (3)", "Almost (2)", "Not yet (1)"]] + [[f"**{a}**", x, y, z] for a, x, y, z in P["rub"]+SHARED_RUB], [16, 34, 26, 24]),
            ("break",), ("h2", f"Planner: {P['name']}"), ("fields", [("Name", 52), ("Date", 24), ("Class", 24)])] + [q(f"{i}. {t}", n) for i, (t, n) in enumerate(P["plan"], 1)] + [
            q("Before you hand it in: what is the weakest part, and how did you fix it?", 2), q("On your own: what did you do for this project?", 2)]

def notebook(u):
    a, t, js = CAREERS[u]
    return [("break",), top("Career notebook", f"Unit {u} · {UNIT[u]}", a, t, "Yours to keep. Only finishing it is graded, not what you say."), ("fields", [("Name", 52), ("Date", 24), ("Class", 24)]),
            q("The turn in a guest's path that surprised me, and why:", 2),
            ("p", "**Compare two jobs** from pathsofcuriosity.com/careers.html. One must be a job that doesn't always need a four-year degree. Some to start with: " + ", ".join(JOB[j].lower() if JOB[j] != "AI auditor" else JOB[j] for j in js) + "."),
            grid([["", "Job 1:", "Job 2:"], ["**Part of the day I'd like**", "", ""], ["**Part I wouldn't**", "", ""], ["**Training, and how long it takes**", "", ""], ["**Typical pay**", "", ""], ["**What AI could change**", "", ""]], [24, 38, 38], h=46),
            q(f"{a} What I found out:", 3), q("One small thing I could do about it, and when:", 2)]

CARD = "**I heard:**  \n  \n  \n**A part I'll remember:**  \n  \n  \n  \n  \n**A question I still have:**  \n  \n  \n  \n**From:**"

def pack():
    b = [top("Student pack", "For students", TITLE, "Everything you need besides the worksheets", "Your name: ______________________________"),
         ("p", f"**The big question:** {BIG}"),
         ("p", "In this course you'll hear from 24 people whose work is changing because of AI. Some are excited about it, and some are worried. You'll test their ideas, argue about them and decide what you think. Then you'll interview someone yourself."),
         ("h2", "What you'll do"),
         light([["", "What it is", "Share of your grade"], ["**Lessons**", "Short clips, an activity and one paragraph", "30%, with unit checks"], ["**Four projects**", " · ".join(P["name"] for P in PROJECTS.values()), "40%"], ["**Your Episode**", "You interview an adult about their work and share it", "20%"], ["**Career notebook**", "Six pages about jobs and next steps", "10%, for finishing it"]], [22, 53, 25]),
         ("h2", "If you use AI in this course"),
         ("ul", ["You never have to. No part of the course needs it.", "Ask your teacher first, and say how you used it.", "Check what it tells you. Several guests explain how it can be wrong and sound sure.", "Never put someone else's words, name or voice into an AI tool without asking them.", "Write your own paragraphs. The point is to find out what you think."]),
         ("h2", "You can always"),
         ("ul", ["Disagree with a guest. You need a reason, not permission.", "Read a transcript instead of listening.", "Keep your private life private. Nobody can make you share a story about your health, your money or your family."]),
         ("break",), top("Student pack", "Week 1", "How to make your case"),
         ("p", "Every lesson ends with one paragraph. It has three jobs to do."),
         light([["", "Got it (3)", "Almost (2)", "Not yet (1)"]] + [[f"**{a}**", x, y, z] for a, x, y, z in PARA], [14, 34, 28, 24]),
         ("h2", "Score these two"), ("p", "The question was: \"Should a student listen to an AI that says not to apply to their dream school?\" Give each paragraph a 1, 2 or 3 for each row."),
         ]
    for t, s in SAMPLES: b += [("h3", t), ("p", s), grid([["", "Claim", "Evidence", "Other side", "Total"], [f"**{t}**", "", "", "", ""]], [24, 19, 19, 19, 19], h=20)]
    b += [("break",), ("h2", "Now write your own"), ("p", "Should a student listen to an AI that says not to apply to their dream school?"), ("lines", 18),
          ("h2", "Trade with a partner"), ("ul", ["Underline the claim.", "Circle the evidence.", "Put a star by the answer to the other side.", "Add whatever is missing."])]
    b += [("break",), top("Career notebook", "Week 1", "Where I'm starting", "", "Yours to keep. Your teacher will give this page back in the last week."), ("fields", [("Name", 52), ("Date", 24), ("Class", 24)]),
          q("1. A job I'd like to know more about, and why:", 4), q("2. How I think AI will change that job:", 4), q("3. What I think a person will still have to do in that job:", 4), ("h2", "After class"), q("A job someone told me about that sounded better than I expected:", 2), q("One question I'd ask anyone about their work:", 2)]
    for u in UNITS: b += notebook(u) + project_pages(u)
    b += [("break",), top("Your Episode", "All semester", "Interview someone about their work", "Find a person, ask good questions and tell their story", "Due in week 18"),
          ("p", "You've heard Acadia interview 24 people. Now it's your turn. Your person doesn't have to work with AI. A plumber, a nurse, a chef or a bus driver all have something to say about how work is changing."),
          ("h2", "The steps"), light([["When", "Step", "What you do"]] + [[f"**{a}**", c, d] for a, c, d in EPISODE_STEPS], [16, 16, 68]),
          ("h2", "Choose how to tell it"), ("ul", ["**Sound:** 3 to 5 minutes, with your voice and theirs", "**Writing:** a story of about two pages", "**Poster:** six panels with pictures you made, plus a 2-minute talk"]),
          ("h2", "Stay safe and be fair"),
          ("ul", ["Choose an adult your family or school already knows. Don't contact strangers online.", "Tell a parent or guardian and your teacher who it is, when you'll talk and how.", "Talk at school, at home with an adult nearby, or by phone or video with an adult nearby.", "Ask before you record, every time. If they say no, take notes.", "They can skip any question or change their mind later. If they do, take that part out.", "Leave out private things, such as where they live.", "Share it in class only. Posting it online needs a yes from them and from a parent or guardian."]),
          ("box", "**No one to interview?** Use two of our interviews and one job page. Write six questions you would ask both guests, find their answers in the transcripts and tell the story of what they agree and disagree about. It counts the same."),
          ("break",), ("h2", "How it is scored"), light([["", "Got it (3)", "Almost (2)", "Not yet (1)"]] + [[f"**{a}**", x, y, z] for a, x, y, z in EPISODE_RUB], [18, 36, 25, 21]),
          ("h2", "Step 1. Choose your person"), ("fields", [("Name", 52), ("Date", 24), ("Class", 24)]),
          q("The job, and why I'm curious about it:", 3), q("My person, and how my family or school knows them:", 2), q("The parent or guardian who knows about this interview:", 1), q("When and where we'll talk, and which adult will be nearby:", 2),
          ("break",), top("Your Episode", "Step 2", "Ask your person"),
          ("h2", "What to say"), ("box", "Hi, I'm ______________, a student at ______________. For a class project, I'm interviewing someone about their work and how AI is or isn't changing it. Would you talk with me for about 15 minutes? You can skip any question. I'd share it only with my class. Thank you!"),
          ("h2", "Eight good questions"), ("p", "Ask about real moments. Start with \"what,\" \"how\" or \"tell me about.\" Use some of these, and write the rest yourself."),
          ("ul", ["What did you do at work yesterday?", "How did you end up in this job? Was there a turn you didn't expect?", "What is one thing a computer or AI does in your work now that a person used to do?", "What part of your job should always be done by a person? Why?"]),
          *[q(f"{i}.", 1) for i in range(1, 9)],
          ("break",), top("Your Episode", "Step 3", "Permission and notes"),
          ("p", "Fill in this form with the person you interview."), ("box", "I agree to be interviewed by ____________________________ for a class project.  \n☐ They may take notes.  ☐ They may record my voice.  ☐ They may play the recording in class.  \nThey may use my:  ☐ full name  ☐ first name only  ☐ job, but not my name  \nNothing will be posted online unless I agree to that separately. I can change my mind.  \n  \nSigned ____________________________   Date ______________"),
          ("h2", "Notes"), ("p", "Write down exact words when something surprises you, and put quotation marks around them."), ("lines", 16),
          ("break",), top("Your Episode", "Steps 4 and 5", "Plan it and finish it"),
          grid([["Part", "What goes here", "My best quote or detail"], ["**Hook**", "The most surprising moment. Start here, not with \"Hi, my name is.\"", ""], ["**The job**", "What a real day is like", ""], ["**The path**", "How they got here, with a turn that surprised them, or something hard and what they did next", ""], ["**AI**", "What is changing, and what still takes a person", ""], ["**Ending**", "What you'll remember, or what you want to know next", ""]], [14, 40, 46], h=62),
          ("h2", "Before you finish"), ("ul", ["I checked every quote against my notes or recording.", "I looked up one fact and wrote down where I found it.", "I took out anything they asked me to leave out.", "Someone listened to it or read it, and I fixed one thing."]),
          q("The fact I checked, and where I found it:", 2), q("What my listener said, and what I changed:", 3),
          ("break",), top("Your Episode", "Week 18", "Listener cards"), ("p", "Fill in one card for each person who shares, then cut them out and give them away."),
          grid([["Listener card 1", "Listener card 2", "Listener card 3"], [CARD]*3, [CARD]*3], [33, 34, 33], h=215),
          ("break",), top("Career notebook", "Week 18", "Where I'm going", "", "Answer the first three before you look at your page from week 1."), ("fields", [("Name", 52), ("Date", 24), ("Class", 24)]),
          q("1. A job I'd like to know more about now, and why:", 3), q("2. How I think AI will change that job:", 3), q("3. What I think a person will still have to do in that job:", 3), q("4. What changed since week 1? Who or what changed it?", 3),
          q("5. One thing I'll do this month:", 2), q("6. One thing I'll do this year, and someone who could help me:", 2), ("small", "Your answers are yours. To keep going, try pathsofcuriosity.com/start-here.html.")]
    return b

def syllabus():
    dates = [["Week", "Dates", "What we'll do", "Due"]]
    due = {5: "The AI label. Your Episode, step 1", 9: "Write the rule. Step 2", 13: "Count it yourself. Step 3", 15: "Step 4", 17: "How sure are we? Step 5", 18: "Your Episode"}
    for w, W in enumerate(WEEKS, 1):
        c = W["classes"]
        if w == 1: t = "Getting started: how to listen and how to make a case"
        elif w == 18: t = "Your Episode: share it and look back"
        elif c[0][0] == "make": t = f"Unit {W['unit']} project and unit check"
        else: t = " ".join(stop(BY[x]["title"]) for k, x in c if k == "lesson") + {"careers": " Careers class.", "kit": " Activity kit.", "plan": " Start the project."}[c[2][0]]
        dates.append([f"**{w}**", "", t, due.get(w, "")])
    return [top("Syllabus", "Change anything you like", TITLE, SUB, "Teacher: ________________   Class: ________________   Contact: ________________"),
            ("h2", "What this course is about"), ("p", f"{BIG} In this course, students hear from 24 people in health care, law, social science and science. They test ideas, argue with evidence, finish four projects and interview an adult about their own work."),
            ("h2", "By the end, you will be able to"), ("ul", GOALS),
            ("h2", "Grades"), light([["Part", "Share"]] + [[f"**{a}**", f"{p}%"] for a, p, _ in GRADES], [75, 25]),
            ("h2", "Homework"), ("p", "About an hour a week. In most weeks, you'll listen to or read one full interview of your choice. In other weeks, you'll work on a project or on Your Episode."),
            ("h2", "Using AI"), ("p", "You don't need an AI tool or an account for this course. If you want to use one, ask first, say how you used it and check what it told you. Write your own paragraphs."),
            ("h2", "For families"),
            ("ul", ["Everything is free at pathsofcuriosity.com. Students don't make an account or give the site their name.", "Some interviews touch on illness and death, policing, discrimination, money trouble or politics, and some guests have strong opinions. Students may disagree with any of them. To see what each one covers, go to pathsofcuriosity.com/families.html.", "Students interview an adult your family or the school already knows. You'll know who it is before it happens.", "YouTube and podcast apps may show their own ads."]),
            ("break",), ("h2", "The semester"), light(dates, [9, 16, 48, 27]),
            ("small", "The course is adapted from Paths of Curiosity in an AI World, a student podcast by Acadia and Alora Holve. Free to share and change with credit, not for sale (CC BY-NC-SA 4.0).")]

DOCS = {"Course_Guide": ("Course guide", guide), "Student_Pack": ("Student pack", pack), "Syllabus": ("Syllabus", syllabus)}

if __name__ == "__main__":
    out = pathlib.Path(sys.argv[1]).resolve(); out.mkdir(parents=True, exist_ok=True)
    tmp = pathlib.Path(tempfile.mkdtemp()); jobs = []
    for key, (title, make) in DOCS.items():
        blocks = make(); css = "teacher-pack" if key != "Student_Pack" else "student-pack"
        (tmp/f"{key}.html").write_text(html_out.page(C, css, title, blocks), encoding="utf-8")
        word_out.save(C, key, title, blocks, out/f"{key}.docx")
        jobs.append(dict(html=str(tmp/f"{key}.html"), pdf=str(out/f"{key}.pdf"), fit=False))
    (tmp/"jobs.json").write_text(json.dumps(jobs)); subprocess.run(["node", str(LES/"render.js"), str(tmp/"jobs.json")], check=True)
