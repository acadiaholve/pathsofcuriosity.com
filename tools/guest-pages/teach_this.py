"""The Teach This page (teach-this.html): guides, one-class plan, episodes by school subject."""
import html
import clip_guide
e = html.escape

# Minutes per episode, from Apple Podcasts. Add new episodes here when they come out (episode 7 is the recap).
# Every page that lists episodes shows these. For 2027, use the series key: ("y2q1", 1): 30
MINUTES = {(1, 1): 24, (1, 2): 19, (1, 3): 32, (1, 4): 31, (1, 5): 33, (1, 6): 20, (1, 7): 37,
           (2, 1): 38, (2, 2): 39, (2, 3): 35, (2, 4): 44, (2, 5): 38, (2, 6): 41, (2, 7): 27,
           (3, 1): 45, (3, 2): 51, (3, 3): 33, (3, 4): 52, (3, 5): 25, (3, 6): 37, (3, 7): 36,
           (4, 1): 34, (4, 2): 35, (4, 3): 30, (4, 4): 34, (4, 5): 27, (4, 6): 44}

def length(ep):
    """Minutes for an episode from episodes.json, or None if they aren\u2019t listed yet."""
    return MINUTES.get((ep.get("key") or ep["q"], ep["ep"]))

# (classes it fits, one activity in the guide: kind, minutes, its name in the guide, what students do, PDF page)
GUIDES = {1: ("Biology, health, computer science", ("Group debate", 20, "The Trust Question", "The AI and the doctor disagree about a patient. Students decide what happens next.", 3)),
          2: ("Civics, government, debate", ("Role play", 20, "AI in the Courtroom", "Students play judge, lawyers and expert in a hearing on using AI in court.", 3)),
          3: ("Economics, psychology, statistics", ("Design challenge", 20, "The Nudge Test", "Students design two nudges for the school library and plan how to test them.", 3)),
          4: ("Physics, chemistry, space science", ("Group challenge", 20, "Signal or Noise?", "Groups decide how they would check a \u201cdiscovery\u201d before believing it.", 3))}

# Full-class activity kits in teach/ (built by tools/teach/activity_kits): title, what students do
KITS = {1: ("The Trust Question", "A hospital AI warns when a patient may have sepsis. Students pick which patients to check first, then decide when its alarm should ring."),
        2: ("AI in the Courtroom", "A company wants AI to sort two million messages for a court case. Students sort some by hand, then hold a hearing."),
        3: ("The Nudge Test", "An AI suggests ways to get more students to borrow library books. Students decide which are fair and test one with dice."),
        4: ("Signal or Noise?", "Two detectors listen for ripples from space. Students look for a real signal, then decide whether to announce it.")}

# For a student leading other students: about 40 minutes with a clip and one activity
LEAD = [("Before", "Get ready", "Pick an episode you liked and listen to all of it. Choose its short part in the <a href=\"clip-guide.html\">clip guide</a>. If you\u2019re meeting at a school or library, ask a teacher or librarian first."),
        ("5 min", "Ask", "Read out the question that goes with the clip. Everyone shares a quick guess."),
        ("6 min", "Play", "Play the clip, then ask who changed their mind."),
        ("20 min", "Do", "Run the group activity from that series\u2019 <a href=\"#guides\">guide</a>. Keep time, and let the group do most of the talking."),
        ("10 min", "Wrap up", "Everyone names one job they want to look up. Hand out the <a href=\"teach/Student_Reflection_Page.pdf\" data-track=\"Student Reflection Page|view\">Student Reflection Page</a> to keep.")]

SUBJECTS = [
    ("Biology and health", [((1, 3), "AI in the ICU"), ((1, 4), "AI tools for kids\u2019 hospitals"), ((1, 5), "medical privacy and research"), ((1, 6), "devices that notice you\u2019re sick")]),
    ("Physics and space", [((4, 1), "new particles at CERN"), ((4, 2), "how stars made the elements"), ((4, 3), "colliding black holes"), ((4, 6), "quantum computing")]),
    ("Computer science", [((4, 5), "quantum sensors and dark matter"), ((4, 4), "galaxies on a supercomputer"), ((2, 3), "AI that searches evidence")]),
    ("Civics and government", [((2, 1), "phones, police and privacy"), ((2, 5), "fighting unfair algorithms"), ((2, 4), "who controls the internet")]),
    ("Economics and business", [((3, 1), "nudges and defaults"), ((3, 2), "fair lending"), ((2, 2), "when an app is the boss")]),
    ("Psychology and sociology", [((3, 6), "why we distrust algorithms"), ((3, 3), "riding along with Uber drivers"), ((3, 5), "technology and poverty"), ((3, 4), "who gains from smart devices")]),
    ("Advisory and careers", [((1, 2), "keeping humans in charge of AI"), ((1, 1), "running a hospital"), ((2, 6), "what law students need now")]),
]

# The one clip we suggest to a teacher who is new here
TRY_FIRST = (1, 2)

PLAN = [(5, "Ask", "Read out the guide\u2019s opening question. Students write a quick guess."),
        (25, "Play", "Play a short episode or the first 25 minutes. Students fill in the Listening Sheet as they go."),
        (10, "Talk", "Use the discussion prompt, first in pairs, then together."),
        (10, "Compare", "Pass out the Path Finder. Which turn surprised you?")]

def body(series, gs, q_icon, guest_href):
    by = {(g["q"], g["ep"]): g for g in gs}
    rows = ""
    for q, s in series.items():
        fits, (kind, mins, act, does, page) = GUIDES[q]
        r = {t: h for t, h, n in s["res"]}
        name = "Teach This" if q == 1 else f"Q{q} Teach This"
        pre = "" if q == 1 else f"Q{q} "
        quiz, cmap = next(h for t, h in r.items() if "quiz" in t), r["Career Landscape Map"]
        pdf, word = next(h for t, h in r.items() if "(PDF)" in t), next(h for t, h in r.items() if "docx" in t)
        sr = f'<span class="sr-only"> for {e(s["title"])}</span>'
        rows += f'''<li class="kit">
      <span class="q-tile" aria-hidden="true">{q_icon(q, 30)}</span>
      <div class="kit-text"><h3>{e(s["title"])}</h3><p class="kit-fits">{e(fits)}</p>
        <div class="kit-act"><p class="kit-kind">{kind} \u00b7 {mins} min</p><p><strong>{e(act)}</strong> {e(does)}</p><p><a href="{pdf}#page={page}" data-track="{name}|view-activity">See the activity<span class="sr-only">, {e(act)}</span> (guide, page {page})</a></p></div></div>
      <div class="kit-links">
        <p class="kit-main"><a class="btn solid" href="{pdf}" data-track="{name}|view">Open the guide{sr}</a><span><a href="{word}" download data-track="{name}|download">Word<span class="sr-only"> guide{sr}</span></a> <a href="{pdf.replace(".pdf", "_low-ink.pdf")}" data-track="{name}|download-lowink">Low-ink<span class="sr-only"> guide{sr}</span></a></span></p>
        <p class="kit-more"><span>Class slides:</span> <a href="teach/Class_Slides_Q{q}.pptx" download data-track="Class Slides Q{q}|download">PowerPoint<span class="sr-only"> slides{sr}</span></a> <a href="teach/Class_Slides_Q{q}.pdf" data-track="Class Slides Q{q}|view">PDF<span class="sr-only"> slides{sr}</span></a> <a href="teach/Class_Slides_Q{q}_low-ink.pdf" data-track="Class Slides Q{q}|download-lowink">Low-ink<span class="sr-only"> slides{sr}</span></a></p>
        <p class="kit-more"><span>For students:</span> <a href="{quiz}" data-track="{pre}Whats Your Spark|view">Spark quiz{sr}</a> <a href="{cmap}" data-track="{pre}Career Landscape Map|view">Career map{sr}</a> <a href="teach/Path_Finders_Q{q}_class_set.pdf" data-track="Path Finders Q{q} class set|view">Path Finders{sr}</a></p>
      </div></li>'''
    steps = "".join(f'<li style="--m:{m}"><span class="min">{m} min</span><h3>{t}</h3><p>{e(d)}</p></li>' for m, t, d in PLAN)
    lead = "".join(f'<li><span class="min">{m}</span><h3>{t}</h3><p>{d}</p></li>' for m, t, d in LEAD)
    kits = ""
    for q, (name, does) in KITS.items():
        sr, k = f'<span class="sr-only"> for {e(name)}</span>', f"teach/Q{q}_Activity"
        kits += f'''<li class="kit">
      <span class="q-tile" aria-hidden="true">{q_icon(q, 30)}</span>
      <div class="kit-text"><h3>{e(name)}</h3><p class="kit-fits">{e(series[q]["title"])}</p><p>{e(does)}</p></div>
      <div class="kit-links">
        <p class="kit-main"><a class="btn solid" href="{k}_Kit.pdf" data-track="Activity Kit Q{q}|view">Open the kit{sr}</a><span><a href="{k}_Kit_low-ink.pdf" data-track="Activity Kit Q{q}|download-lowink">Low-ink<span class="sr-only"> kit{sr}</span></a></span></p>
        <p class="kit-more"><span>Slides:</span> <a href="{k}_Slides.html" data-track="Activity Slides Q{q}|view">With timers<span class="sr-only">, slides{sr}</span></a> <a href="{k}_Slides.pdf" data-track="Activity Slides Q{q}|download">PDF<span class="sr-only"> slides{sr}</span></a></p>
      </div></li>'''
    subj = ""
    for name, items in SUBJECTS:
        li = ""
        for k, about in items:
            g = by[k]
            fn = '<a class="fn" href="#family-note" aria-label="Family member, see note below">*</a>' if g["family"] else ""
            li += f'<li><a href="{guest_href(g)}">{e(g["name"])}</a>{fn}<span>{e(about)} \u00b7&nbsp;{MINUTES[k]}&nbsp;min</span></li>'
        subj += f'<div><h3>{e(name)}</h3><ul>{li}</ul></div>'
    fits_class = sorted((m, k) for k, m in MINUTES.items() if k in by and m <= 25)
    short = ", ".join(f'<a href="{guest_href(by[k])}">{e(by[k]["name"])}</a>{"*" if by[k]["family"] else ""} ({m}&nbsp;min)' for m, k in fits_class)
    c = next(c for c in clip_guide.clips() if (c["q"], c["ep"]) == TRY_FIRST)
    tg = by[TRY_FIRST]
    vid = clip_guide.video(tg["episode"], c["start"])
    missing = set(by) - {k for _, it in SUBJECTS for k, _ in it}
    if missing: raise SystemExit(f"teach_this.py: add these episodes to SUBJECTS: {sorted(missing)}")
    return f'''<main id="main">
<div class="hero"><div class="wrap">
  <p class="eyebrow">For teachers, counselors, librarians, families and student leaders</p>
  <h1>Teach This</h1>
  <p class="lede">Free guides and handouts for every series, ready for your next class. No account, and very little prep.</p>
  <nav class="qnav" aria-label="On this page"><a class="btn" href="#guides">Guides and activities</a><a class="btn" href="#kits">Activity kits</a><a class="btn" href="lessons.html">Lessons</a><a class="btn" href="#plan">One-class plan</a><a class="btn" href="clip-guide.html">Short clips</a><a class="btn" href="#subjects">Episodes by subject</a><a class="btn" href="#lead">For student leaders</a><a class="btn" href="#more">Other ways to use it</a></nav>
</div></div>
<section class="try-first" aria-labelledby="first"><div class="wrap">
  <h2 id="first">New here? Try this first</h2>
  <p>It takes about 10 minutes and needs one screen. Play {clip_guide.minutes(c)} minutes of <a href="{guest_href(tg)}">{e(tg["name"])}</a>, then ask your class:</p>
  <p class="try-q">{e(c["question"])}</p>
  <div class="btns"><a class="btn solid" href="{e(vid)}" data-track="Clip: {e(tg["name"])}|youtube">Play from {clip_guide.clock(c["start"])}<span class="sr-only"> on YouTube, {e(tg["name"])}</span></a><span class="stop-at">Stop at {clip_guide.clock(c["stop"])}</span><a class="btn" href="clip-guide.html">Pick a different clip</a></div>
</div></section>
<section class="band alt" aria-labelledby="guides"><div class="wrap">
  <h2 id="guides">Pick a topic</h2>
  <p>Each guide has discussion prompts for every episode, group activities, learning goals and standards. The class slides have one slide per guest, with a short clip to play and a question to ask.</p>
  <ul class="kits">{rows}</ul>
  <p class="alt-plan"><strong>Want more activities?</strong> Every guide also has Design the Job (25 min), where students redesign a career for 2035. The Science &amp; Discovery guide adds Check the AI (20 min), where students hunt for mistakes in an AI\u2019s answer.</p>
  <p class="fine">Path Finders are 4 \u00d7 6 cards, one per guest, that show the path from college to today.</p>
</div></section>
<section aria-labelledby="kits"><div class="wrap">
  <h2 id="kits">Activity kits</h2>
  <p>Print one and go. Each kit fills a 45-minute class with a short story, cards to sort, six roles to play and a decision to argue about. It has the teacher plan, answers, student sheet, a page of real jobs and a note for families.</p>
  <ul class="kits">{kits}</ul>
  <p class="alt-plan"><strong>These are new.</strong> No class has tried them yet, so the timings are our best guess. If you use one, <a href="feedback.html">tell us how it went</a>.</p>
</div></section>
<section class="band alt" aria-labelledby="lessons"><div class="wrap">
  <h2 id="lessons">A lesson for every interview</h2>
  <p>All {len(by)} interviews have their own 45 or 50-minute lesson: a teacher pack with answers and a scoring guide, a student worksheet, and the clips in print in case the video is blocked. Every file comes as a PDF and in Word.</p>
  <div class="btns"><a class="btn gold" href="lessons.html">Find a lesson</a></div>
</div></section>
<section aria-labelledby="plan"><div class="wrap">
  <h2 id="plan">Use it in one class</h2>
  <p>A 50-minute plan. {len(fits_class)} interviews fit the 25-minute play slot whole: {short}. For a longer one, play the first 25 minutes, use its <a href="clip-guide.html">short clip</a>, or have students finish it at home.</p>
  <ol class="plan">{steps}</ol>
  <div class="btns"><a class="btn gold" href="teach/Listening_Sheet.pdf" data-track="Listening Sheet|view">Listening Sheet (PDF)</a><a class="btn" href="teach/Listening_Sheet.docx" download data-track="Listening Sheet|download">Listening Sheet (Word)</a></div>
  <p class="alt-plan"><strong>After listening?</strong> Students fill in the <a href="teach/Student_Reflection_Page.pdf" data-track="Student Reflection Page|view">Student Reflection Page (PDF)</a> on a computer or on paper: what surprised them, a job to learn more about and a next step. It\u2019s theirs to keep or share with you.</p>
  <p class="alt-plan"><strong>Only 10 minutes?</strong> The <a href="clip-guide.html">clip guide</a> has one short part of every interview, with a start time and a question to ask.</p>
  <p class="alt-plan"><strong>Rather read it?</strong> Every Year 1 interview has a full <a href="transcripts.html">transcript</a>, and the <a href="topic-finder.html">topic finder</a> shows what different guests said about one question.</p>
  <p class="alt-plan"><strong>Only 20 minutes?</strong> Take the Spark quiz, then read one Path Finder and share a result with a partner.</p>
  <p class="alt-plan"><strong>Two weeks or more?</strong> Assign one episode at a time as homework, talk about it in class, and finish with the guide\u2019s final reflection.</p>
</div></section>
<section class="band alt" aria-labelledby="subjects"><div class="wrap">
  <h2 id="subjects">What do you teach?</h2>
  <p>Start with an episode that fits your class. Each guest page has the listen links.</p>
  <div class="subjects">{subj}</div>
  <p class="note" id="family-note"><span aria-hidden="true">* </span>{e(series[1]["family"])}</p>
</div></section>
<section aria-labelledby="lead"><div class="wrap">
  <h2 id="lead">Students: lead a session</h2>
  <p>Want to run this for a club, a study group or a library meetup? You don\u2019t need to be an expert. Your job is to ask good questions and make sure everyone gets a turn. This plan takes about 40 minutes.</p>
  <ol class="plan lead">{lead}</ol>
  <p class="alt-plan"><strong>Nobody talking?</strong> Give pairs one minute to talk first, then ask again.</p>
  <p class="alt-plan"><strong>Got a question you can\u2019t answer?</strong> Say so, write it down and look it up together. You can also <a href="index.html#ask">send it to us</a> for an upcoming guest.</p>
</div></section>
<section class="band alt" aria-labelledby="more"><div class="wrap">
  <h2 id="more">Other ways to use it</h2>
  <div class="ways">
    <div><h3>Counselors</h3><p>Open the career map in a one-on-one, find a job that sounds interesting, then hand over that guest\u2019s Path Finder. The <a href="teach/Counselor_Guide.pdf" data-track="Counselor Guide|view">one-page counselor guide</a> has a 15-minute plan, and the <a href="counselors.html">counselors page</a> adds a 25-minute group lesson and a note for families.</p></div>
    <div><h3>Librarians</h3><p>Build a display from the <a href="bookshelf.html">Guest Bookshelf</a>, with a Path Finder next to each guest\u2019s book.</p></div>
    <div><h3>Families</h3><p>The <a href="families.html">families page</a> has first episodes to try, questions to ask and what to know before you listen. A full series also works as a homeschool unit.</p></div>
  </div>
  <h3 class="know">Good to know</h3>
  <dl class="know-list">
    <dt>Right for students</dt><dd>We have no ads or sponsors, and nobody pays to have a book mentioned. YouTube and podcast apps may show their own ads, so start the video before class. A few episodes cover heavier subjects or share strong opinions: see <a href="families.html#before">what to know before you listen</a>.</dd>
    <dt>Standards</dt><dd>The guides list Common Core speaking and listening standards and the ASCA student standards. Q2 and Q3 add the C3 Framework, and Q4 adds NGSS.</dd>
    <dt>Sharing</dt><dd>Copy it, post it for your class or change it, as long as it stays free and keeps our credit line (<a href="https://creativecommons.org/licenses/by-nc-sa/4.0/">CC BY-NC-SA 4.0</a>).</dd>
  </dl>
</div></section>
<section aria-labelledby="tell"><div class="wrap">
  <h2 id="tell">Used it with students?</h2>
  <p>Two minutes of feedback tells us what to make next. We\u2019d also love to hear from schools and libraries that want to work with us.</p>
  <div class="btns"><a class="btn gold" href="feedback.html">Tell us how it went</a><a class="btn" href="index.html#contact">Get in touch</a></div>
</div></section>
</main>'''
