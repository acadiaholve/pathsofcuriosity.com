"""find.html (pick what you need: a short clip, an activity, a full class or a handout) and substitute.html (a plan for a substitute teacher).
New material? Add a line to THINGS and it joins the finder. Lessons and clips join by themselves.
Listed in visitor_pages.py. js/find.js does the filtering; without it, and on paper, everything shows.
"""
import html
import clip_guide, lessons
from site_data import SERIES, episodes, guests
e = html.escape
V = "teach/visitors/"
KINDS = [("clip", "Short clip", "about 10 minutes"), ("activity", "Activity", "5 to 30 minutes"), ("class", "Full class", "45 to 50 minutes"), ("handout", "Something to print", "1 or 2 pages each"), ("big", "Event or longer", "a career day or a whole series")]
WHO = [("t", "Teachers"), ("c", "Counselors")]
ALL = ""  # fits any subject

# kind, name, time, one line, link, who (t, c), subjects (ids from lessons.SUBJECTS; "" fits any subject)
THINGS = [
 ("activity", "Career quiz", "5 min", "Seven questions, then an episode to hear and five jobs to look up.", "career-quiz.html", "tc", "advisory"),
 ("activity", "One-on-one with a student", "15 min", "A quiz, a career map, one guest\u2019s path and a next step.", "counselors.html#one", "c", "advisory"),
 ("activity", "AI and choosing a major", "15 min", "A conversation with one student, and what to watch for.", "majors/for-counselors.html", "c", "advisory"),
 ("activity", "Group lesson for counselors", "25 min", "A quiz, a clip and one job to look up.", "counselors.html#group", "c", "advisory"),
 ("activity", "Undecided? Cross one out", "30 min", "A workshop for college students who haven\u2019t chosen a major.", "undecided.html", "c", "advisory"),
 ("activity", "Which word is it?", "10 min", "Six short scenes. Students pick the AI word that fits.", "ai-words.html#which", "tc", "computer-science english"),
 ("activity", "Three-major challenge", "20 min", "Pick a major you like, one you\u2019re curious about and one you\u2019ve never heard of.", "majors/challenge.html", "tc", "advisory"),
 ("activity", "Games from real jobs", "10 min", "Do a small part of a job, from nurse to machinist.", "games.html", "tc", "advisory"),
 ("activity", "The Trust Question", "20 min", "The AI and the doctor disagree about a patient. Students decide what happens next.", "Q1%20Resources/Q1_Educator_Guide.pdf#page=3", "t", "biology computer-science"),
 ("activity", "AI in the Courtroom", "20 min", "Students play judge, lawyers and expert in a hearing on using AI in court.", "Q2%20Resources/Q2_Educator_Guide.pdf#page=3", "t", "civics english"),
 ("activity", "The Nudge Test", "20 min", "Students design two nudges for the school library and plan how to test them.", "Q3%20Resources/Q3_Educator_Guide.pdf#page=3", "t", "economics psychology statistics"),
 ("activity", "Signal or Noise?", "20 min", "Groups decide how they would check a \u201cdiscovery\u201d before believing it.", "Q4%20Resources/Q4_Educator_Guide.pdf#page=3", "t", "physics chemistry statistics"),
 ("class", "A plan for a substitute", "45 min", "No prep, and no need to know the show. One clip and one page to hand out.", "substitute.html", "t", ALL),
 ("class", "Who does the job?", "45 min", "Students guess what AI does at work, then argue about it.", "who-does-the-job.html", "tc", "advisory english"),
 ("class", "The Trust Question: full kit", "45 min", "Pick which patients to check first, then decide when an alarm should ring. Slides included.", "teach-this.html#q1", "t", "biology statistics computer-science"),
 ("class", "AI in the Courtroom: full kit", "45 min", "Sort messages for a court case, then hold a hearing. Slides included.", "teach-this.html#q2", "t", "civics english"),
 ("class", "The Nudge Test: full kit", "45 min", "Decide which nudges are fair, and test one with dice. Slides included.", "teach-this.html#q3", "t", "economics psychology statistics"),
 ("class", "Signal or Noise? full kit", "45 min", "Look for a real signal, then decide whether to announce it. Slides included.", "teach-this.html#q4", "t", "physics statistics"),
 ("class", "Play a full episode", "50 min", "A plan for listening in class, with a sheet to fill in.", "teach-this.html#plan", "t", ALL),
 ("handout", "AI words in plain English", "2 pages", "21 words, and a quiz on the back.", V + "AI_Words_low-ink.pdf", "tc", "computer-science english"),
 ("handout", "Use AI for schoolwork, and still learn", "1 page", "Five habits and six things to ask.", V + "Using_AI_for_Schoolwork_low-ink.pdf", "tc", ALL),
 ("handout", "More ways in than four years of college", "1 page", "Apprenticeships, community college, certificates and the military.", V + "More_Ways_In_low-ink.pdf", "tc", "advisory"),
 ("handout", "Paying for college or training", "1 page", "What to do first, and the free official tools.", V + "Paying_for_College_or_Training_low-ink.pdf", "c", "advisory economics"),
 ("handout", "What to try this year", "2 pages", "24 small things for grades 9 to 12, each from a guest.", V + "What_to_Try_This_Year_low-ink.pdf", "tc", "advisory"),
 ("handout", "My plan, on one page", "1 page", "One job, one way in and one next step. Good for a counselor meeting.", V + "My_Plan_low-ink.pdf", "c", "advisory"),
 ("handout", "My map", "1 page", "Students put their own classes, jobs and moments on a path.", V + "My_Map_low-ink.pdf", "tc", "advisory"),
 ("handout", "Email someone whose job you like", "1 page", "Five blanks to fill in, and how to stay safe.", V + "Email_Someone_low-ink.pdf", "tc", "advisory english"),
 ("handout", "Three-major challenge card", "1 page", "Pick three, vote, and bring it to a counselor.", "teach/majors/Three_Major_Challenge_low-ink.pdf", "tc", "advisory"),
 ("handout", "Pre-med, pre-law and other plans", "1 page for each plan", "Which majors fit, and what each plan asks for.", "teach/majors/Pre-med_Pre-law_and_Other_Plans_low-ink.pdf", "c", "advisory"),
 ("handout", "All 100 college majors", "1 page for each major", "What you study, what AI is doing and the jobs.", "teach/majors/Majors_Guide_low-ink.pdf", "tc", "advisory"),
 ("handout", "Counselor guide", "1 page", "How to run a 15-minute meeting with our tools.", "teach/Counselor_Guide.pdf", "c", "advisory"),
 ("handout", "Listening sheet", "1 page", "Fits any episode.", "teach/Listening_Sheet.pdf", "t", ALL),
 ("handout", "Reflection page", "1 page", "For after an episode. Students keep it.", "teach/Student_Reflection_Page.pdf", "tc", ALL),
 ("handout", "Questions to ask at home", "1 page", "For families. Good with a newsletter.", V + "Questions_at_Home_low-ink.pdf", "c", "advisory"),
 *[("handout", f"Career map: {SERIES[q]['title']}", "3 pages", "Jobs in the field, and some you can start without a four-year degree.", f"Q{q}%20Resources/Q{q}_Career_Landscape_Map_low-ink.pdf", "tc", "advisory " + s) for q, s in ((1, "biology"), (2, "civics"), (3, "economics psychology"), (4, "physics"))],
 *[("handout", f"Path Finders: {SERIES[q]['title']}", "6 cards", "Each guest\u2019s path from college to today.", f"teach/Path_Finders_Q{q}_class_set.pdf", "tc", "advisory " + s) for q, s in ((1, "biology"), (2, "civics"), (3, "economics psychology"), (4, "physics"))],
 ("big", "Career Day in a Box", "45 min", "Five tables, and guests who visit on video. Everything to print is in the kit.", "counselors.html#career-day", "tc", "advisory"),
 ("big", "Teach a whole series", "2 weeks or more", "Episodes as homework, discussion in class and a reflection at the end.", "teach-this.html#guides", "t", ALL),
 ("big", "Student-led session", "40 min", "For a club, a study group or a library meetup.", "teach-this.html#lead", "tc", ALL),
]

def things():
    out = [(k, n, t, d, h, w, s) for k, n, t, d, h, w, s in THINGS]
    for slug, L in lessons.LESSONS.items():
        link = lessons.href(slug) if hasattr(lessons, "href") else f"lessons.html#{slug}"
        out.append(("class", lessons.text(L["title"]), "45 or 50 min", lessons.text(L["big"]), link, "t", " ".join(lessons.subjects_of(L))))
    slugs = _slugs()
    for c in clip_guide.clips():
        s = slugs[(c["q"], c["ep"])]
        out.append(("clip", c["title"], "10 min", c["question"], f"clip-guide.html#{s}", "tc", " ".join(lessons.subjects_of(lessons.LESSONS[s]))))
    ids = {k for k, *_ in lessons.SUBJECTS}
    for x in out: assert set(x[6].split()) <= ids, x
    return out

def _slugs(): return {(g["q"], g["ep"]): g["slug"] for g in guests()}

def find_page(hero, pdf_link):
    rows = things()
    li = "".join(f'<li data-k="{k}" data-w="{w}" data-s="{s}"><h3><a href="{h}">{e(n)}</a></h3><p class="f-t">{next(a for i, a, _ in KINDS if i == k)} \u00b7 {t}</p><p>{e(d)}</p></li>' for k, n, t, d, h, w, s in rows)
    kinds = "".join(f'<button type="button" class="btn" data-k="{k}" aria-pressed="false">{n}<span>{t}</span></button>' for k, n, t in KINDS)
    who = "".join(f'<label><input type="radio" name="f-who" value="{k}"/> {n}</label>' for k, n in WHO)
    subs = "".join(f'<option value="{k}">{e(n)}</option>' for k, n, _ in lessons.SUBJECTS)
    return f'''<main id="main" class="v lilac">
{hero("For teachers and counselors", "Find something to use", f"{len(rows)} free things for your next class or meeting. No account needed.", "drawers")}
<section class="wide" aria-labelledby="need"><h2 id="need">What do you need?</h2>
  <div id="f-box" hidden><div class="f-k" role="group" aria-labelledby="need">{kinds}</div>
  <div class="f-row"><fieldset><legend>For</legend><label><input type="radio" name="f-who" value="" checked/> Everyone</label>{who}</fieldset>
  <p><label for="f-s">Subject</label> <select id="f-s"><option value="">Any subject</option>{subs}</select></p></div>
  <p class="f-n"><strong id="f-n" role="status"></strong> <button type="button" class="btn" id="f-x" hidden>Start over</button></p></div>
  <ul class="f-list">{li}</ul><p><button type="button" class="btn ink" id="f-more" hidden></button></p>
</section>
<section class="wide" aria-labelledby="else"><h2 id="else">Browse instead</h2><p><a href="teach-this.html">Teach This</a> has guides for each series. <a href="counselors.html">Counselors</a> has plans for one student or a group. <a href="families.html">Families</a> has questions for home.</p></section>
</div></main>'''

# ---------- substitute.html ----------
# One clip from each series that runs under eight minutes, needs no warning first and asks something any class can answer
SUB = [(1, 2), (2, 5), (3, 1), (4, 3)]
STEPS = [(5, "Start", "Hand out the student page. Students do the first box on their own, quietly."),
 (5, "Ask", "Read out the question for the clip you picked. Students write a guess before they hear anything."),
 (8, "Play", "Play the clip, and stop at the time shown."),
 (7, "Pairs", "Partners compare their guesses. Did the clip change anyone\u2019s mind? They fill in box three."),
 (15, "Write", "Students finish the page alone: three questions they\u2019d ask this guest, and one job they want to look up."),
 (5, "Share", "Ask three volunteers for their best question. Collect the pages for the teacher.")]
SNAGS = [("The video won\u2019t play", "Hand out <a href=\"teach/visitors/AI_Words_low-ink.pdf\">AI words in plain English</a>. Students do the quiz on page two, then write a scene for a partner to guess."),
 ("You have only 20 minutes", "Do Ask, Play and Pairs."),
 ("You have extra time", "Play a second clip, or let students try <a href=\"games.html\">a game from a real job</a>."),
 ("A student asks something you can\u2019t answer", "\u201cI don\u2019t know. Write it down for your teacher\u201d is a good answer."),
 ("A student needs to read it", "Every interview has a <a href=\"transcripts.html\">transcript</a>.")]

def sub_clips():
    got = {(c["q"], c["ep"]): c for c in clip_guide.clips()}; eps = {(x["q"], x["ep"]): x for x in episodes()}; gs = {(g["q"], g["ep"]): g for g in guests()}
    for k in SUB: assert not got[k]["heads_up"] and not gs[k]["family"], k
    return [(got[k], gs[k], clip_guide.video(eps[k], got[k]["start"])) for k in SUB]

def sub_page(hero, pdf_link):
    plan = "".join(f'<li><span class="m">{m} min</span><h3>{t}</h3><p>{d}</p></li>' for m, t, d in STEPS)
    clips = "".join(f'''<li><h3>{e(c["title"])}</h3><p class="f-t">{e(g["name"])} \u00b7 about {clip_guide.minutes(c)} minutes</p><p><strong>Ask:</strong> {e(c["question"])}</p>
<p class="sb-go"><a class="btn ink" href="{e(u)}" data-track="Clip: {e(g["name"])}|youtube">Play from {clip_guide.clock(c["start"])}<span class="sr-only"> on YouTube, {e(g["name"])}</span></a> <strong>Stop at {clip_guide.clock(c["stop"])}</strong></p></li>''' for c, g, u in sub_clips())
    snags = "".join(f"<dt>{a}</dt><dd>{b}</dd>" for a, b in SNAGS)
    return f'''<main id="main" class="v sun">
{hero("For substitute teachers", "A 45-minute class, ready to go", "No prep, and no need to know the show. You need one screen with sound, and a printed page for each student.", "bell")}
<section class="wide" aria-labelledby="first"><h2 id="first">Before the bell</h2><ol class="v-list"><li>Print the <a href="{V}Substitute_Plan_low-ink.pdf" data-track="Substitute Plan|view">plan and student page (PDF)</a>. Page one is yours, page two is for students.</li><li>Pick one clip below, and check that it plays.</li><li>Write its question on the board.</li></ol></section>
<section class="wide tint" aria-labelledby="pick"><h2 id="pick">Pick one clip</h2><p>They all work the same way, for any subject in grades 9 to 12.</p><ul class="sb-clips">{clips}</ul><p class="fine">YouTube may show an ad first, so start the video before class. The clip titles are ours, not quotes.</p></section>
<section class="wide" aria-labelledby="plan"><h2 id="plan">The plan</h2><ol class="v-plan">{plan}</ol></section>
<section class="wide" aria-labelledby="snag"><h2 id="snag">If something comes up</h2><dl class="know-list v-know">{snags}</dl></section>
<section class="wide" aria-labelledby="teacher"><h2 id="teacher">Teachers: leave this for your sub</h2><p>Print it, circle a clip and put it in your sub folder. It works on any day, before or after any lesson.</p>{pdf_link("Substitute_Plan_low-ink.pdf", "Plan and student page (PDF, 2 pages)")}<p class="alt-plan">This plan is new, so the timing is our best guess. <a href="feedback.html">Tell us how it went</a>.</p></section>
</div></main>'''

def sub_print():
    import re
    strip = lambda s: re.sub(r"<[^>]+>", "", s)
    plan = "".join(f'<tr><td style="width:.75in"><strong>{m} min</strong></td><td><strong>{t}.</strong> {d}</td></tr>' for m, t, d in STEPS)
    clips = "".join(f'<li style="margin-top:4pt"><strong>{e(c["title"])}</strong> {e(g["name"])}. Play {clip_guide.clock(c["start"])} to {clip_guide.clock(c["stop"])}.<br/>Ask: {e(c["question"])}</li>' for c, g, u in sub_clips())
    line = '<span class="ln full"></span>'
    return f'''<h1>A 45-minute class, ready to go</h1><p class="sub">For a substitute teacher. You need one screen with sound, and a copy of page two for each student.</p>
<h2>1. Pick one clip</h2><p>Scan the code on page two for links to all four videos, or open pathsofcuriosity.com/substitute.html.</p><ul style="font-size:10.5pt;line-height:1.3">{clips}</ul>
<h2>2. Follow the plan</h2><table style="font-size:10.5pt;line-height:1.3"><tbody>{plan}</tbody></table>
<h2>If something comes up</h2><ul style="font-size:10.5pt;line-height:1.3">{"".join(f"<li><strong>{a}:</strong> {strip(b)}</li>" for a, b in SNAGS[:4])}</ul>
<h2>Note for the teacher</h2>{line}{line}
<h1 class="new">What does AI change at work?</h1><p class="sub">Name: <span class="ln" style="width:2.6in"></span> Clip: <span class="ln" style="width:2.6in"></span></p>
<h2>1. Before the clip</h2><p>Think of a job you know well. One part I\u2019d let AI do:</p>{line}<p>One part I\u2019d keep for a person, and why:</p>{line}{line}
<h2>2. My guess</h2><p>My answer to the question on the board:</p>{line}{line}
<h2>3. After the clip</h2><p>One thing the guest said that I didn\u2019t expect, and how it fits my guess:</p>{line}{line}
<h2>4. Three questions I\u2019d ask this guest</h2>{line}{line}{line}
<h2>5. One job I want to look up</h2><p>Job: <span class="ln" style="width:2.2in"></span> What I want to find out: <span class="ln" style="width:2.6in"></span></p>'''
