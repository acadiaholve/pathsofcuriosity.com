"""The Teach This page (teach-this.html): guides, one-class plan, episodes by school subject."""
from guest_pick import spot, clip
import html
import clip_guide, lessons
from guest_quotes import said
e = html.escape

# Minutes per episode, from Apple Podcasts. Add new episodes here when they come out (episode 7 is the recap).
# Every page that lists episodes shows these. For 2027, use the series key: ("y2q1", 1): 30
MINUTES = {(1, 1): 21, (1, 2): 18, (1, 3): 32, (1, 4): 31, (1, 5): 33, (1, 6): 20, (1, 7): 37,
           (2, 1): 38, (2, 2): 39, (2, 3): 35, (2, 4): 44, (2, 5): 36, (2, 6): 38, (2, 7): 26,
           (3, 1): 45, (3, 2): 51, (3, 3): 33, (3, 4): 52, (3, 5): 25, (3, 6): 37, (3, 7): 36,
           (4, 1): 34, (4, 2): 35, (4, 3): 30, (4, 4): 34, (4, 5): 27, (4, 6): 44, (4, 7): 37,
            ("y2q1", 1): 34}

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
LEAD = [("Before", "Get ready", "Listen to an episode you like and find its <a href=\"clip-guide.html\">short clip</a>. At a school or library, ask permission first."),
        ("5 min", "Ask", "Read out the clip\u2019s question. Everyone shares a guess."),
        ("6 min", "Play", "Play the clip, then ask who changed their mind."),
        ("20 min", "Do", "Run the group activity from that series\u2019 <a href=\"#guides\">guide</a>."),
        ("10 min", "Wrap up", "Everyone names one job they want to look up. Hand out the <a href=\"teach/Student_Reflection_Page.pdf\" data-track=\"Student Reflection Page|view\">Student Reflection Page</a> to keep.")]

# Heading, its button on the Lessons page (SUBJECTS in lessons.py), then the episodes. A guest can be under more than one.
SUBJECTS = [
    ("Biology and health", "biology", [((1, 3), "AI in the ICU"), ((1, 4), "AI tools for kids\u2019 hospitals"), ((1, 5), "medical privacy and research"), ((1, 6), "devices that notice you\u2019re sick")]),
    ("Physics and space", "physics", [((4, 1), "new particles at CERN"), ((4, 3), "colliding black holes"), ((4, 6), "quantum computing")]),
    ("Chemistry", "chemistry", [((4, 2), "how stars made the elements")]),
    ("Statistics and math", "statistics", [((1, 3), "how often an alarm is right"), ((3, 6), "why we distrust algorithms"), ((3, 1), "testing a nudge in Kenya"), ((4, 1), "finding a signal in the noise")]),
    ("Computer science", "computer-science", [((4, 5), "quantum sensors and dark matter"), ((4, 4), "galaxies on a supercomputer"), ((2, 3), "AI that searches evidence")]),
    ("Civics and government", "civics", [((2, 1), "phones, police and privacy"), ((2, 5), "fighting unfair algorithms"), ((2, 4), "who controls the internet")]),
    ("History", "history", [((2, 1), "the Fourth Amendment meets the smartphone"), ((3, 4), "the Luddites and their machines")]),
    ("English and media", "english", [((2, 4), "writing and storytelling about tech"), ((3, 3), "turning 5,000 miles of rides into a book")]),
    ("Economics and business", "economics", [((3, 1), "nudges and defaults"), ((3, 2), "fair lending"), ((2, 2), "when an app is the boss")]),
    ("Psychology and sociology", "psychology", [((3, 6), "why we distrust algorithms"), ((3, 3), "riding along with Uber drivers"), ((3, 5), "technology and poverty"), ((3, 4), "who gains from smart devices")]),
    ("Advisory and careers", "advisory", [((1, 2), "keeping humans in charge of AI"), ((1, 1), "running a hospital"), ((2, 6), "what law students need now")]),
]

PLAN = [(5, "Ask", "Read out the guide\u2019s opening question. Students write a quick guess."),
        (25, "Play", "Students fill in the Listening Sheet as they go."),
        (10, "Talk", "Use the discussion prompt, first in pairs, then together."),
        (10, "Compare", "Pass out the Path Finder. Which turn surprised you?")]

def body(series, gs, q_icon, guest_href, turn):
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
        k, ksr = f"teach/Q{q}_Activity", f'<span class="sr-only"> for {e(act)}</span>'
        rows += f'''<li class="kit" id="q{q}">
      <span class="q-tile" aria-hidden="true">{q_icon(q, 30)}</span>
      <div class="kit-text"><h3>{e(s["title"])}</h3><p class="kit-fits">{e(fits)}</p>
<div class="kit-act"><p class="kit-kind">Activity kit \u00b7 45 min</p><p><strong>{e(act)}</strong> {e(KITS[q][1])}</p>
          <p><a href="{k}_Kit.pdf" data-track="Activity Kit Q{q}|view">Open the kit{ksr}</a> <a href="{k}_Slides.html" data-track="Activity Slides Q{q}|view">Slides with timers{ksr}</a> <a href="{pdf}#page={page}" data-track="{name}|view-activity">{mins}-minute version{ksr}</a></p></div></div>
      <div class="kit-links">
        <p class="kit-main"><a class="btn solid" href="{pdf}" data-track="{name}|view">Open the guide{sr}</a><span><a href="teach/Class_Slides_Q{q}.pptx" download data-track="Class Slides Q{q}|download">Class slides{sr}</a></span></p>
        <p class="kit-more"><span>From the interviews:</span> <a href="lessons.html#q{q}">Lessons{sr}</a> <a href="clip-guide.html#q{q}">Short clips{sr}</a></p>
        <p class="kit-more"><span>For students:</span> <a href="{quiz}" data-track="{pre}Whats Your Spark|view">Spark quiz{sr}</a> <a href="{cmap}" data-track="{pre}Career Landscape Map|view">Career map{sr}</a> <a href="teach/Path_Finders_Q{q}_class_set.pdf" data-track="Path Finders Q{q} class set|view">Path Finders{sr}</a></p>
        <details class="more-facts kit-formats"><summary>Word, PDF and low-ink copies{sr}</summary>
          <p class="kit-more"><span>Guide:</span> <a href="{word}" download data-track="{name}|download"><span class="sr-only">Guide in </span>Word{sr}</a> <a href="{pdf.replace(".pdf", "_low-ink.pdf")}" data-track="{name}|download-lowink">Low-ink<span class="sr-only"> guide</span>{sr}</a></p>
          <p class="kit-more"><span>Class slides:</span> <a href="teach/Class_Slides_Q{q}.pdf" data-track="Class Slides Q{q}|view">PDF<span class="sr-only"> class slides</span>{sr}</a> <a href="teach/Class_Slides_Q{q}_low-ink.pdf" data-track="Class Slides Q{q}|download-lowink">Low-ink<span class="sr-only"> class slides</span>{sr}</a></p>
          <p class="kit-more"><span>Activity kit:</span> <a href="{k}_Kit_low-ink.pdf" data-track="Activity Kit Q{q}|download-lowink">Low-ink<span class="sr-only"> kit</span>{ksr}</a> <a href="{k}_Slides.pdf" data-track="Activity Slides Q{q}|download"><span class="sr-only">Kit </span>slides PDF{ksr}</a></p></details>
      </div></li>'''
    steps = "".join(f'<li style="--m:{m}"><span class="min">{m} min</span><h3>{t}</h3><p>{e(d)}</p></li>' for m, t, d in PLAN)
    lead = "".join(f'<li><span class="min">{m}</span><h3>{t}</h3><p>{d}</p></li>' for m, t, d in LEAD)
    subj = ""
    for name, key, items in SUBJECTS:
        li = ""
        for k, about in items:
            g = by[k]
            fn = '<a class="fn" href="#family-note" aria-label="Family member, see note below">*</a>' if g["family"] else ""
            li += f'<li><a href="{guest_href(g)}">{e(g["name"])}</a>{fn}<span>{e(about)} \u00b7&nbsp;{MINUTES[k]}&nbsp;min</span></li>'
        n = len(lessons.for_subject(key))
        subj += f'<div><h3>{e(name)}</h3><ul>{li}</ul><p class="subj-go"><a href="lessons.html#for-{key}">{n} {"lessons" if n > 1 else "lesson"}<span class="sr-only"> for {e(name)}</span></a></p></div>'
    fits_class = sorted((m, k) for k, m in MINUTES.items() if k in by and m <= 25)
    short = ", ".join(f'<a href="{guest_href(by[k])}">{e(by[k]["name"])}</a>{"*" if by[k]["family"] else ""} ({m}&nbsp;min)' for m, k in fits_class)
    # "Try this first" shows a different guest's clip on every visit
    tries = []
    for tg in turn:
        c = clip(tg)
        if not c: continue
        fn = '<a class="fn" href="#family-note" aria-label="Family member, see note below">*</a>' if tg["family"] else ""
        heads = f'<p class="alt-plan"><strong>Before you play it:</strong> {e(c["heads_up"])}</p>' if c["heads_up"] else ""
        tries.append(f'''<p>Ten minutes, one screen. Play {clip_guide.minutes(c)} minutes of <a href="{guest_href(tg)}">{e(tg["name"])}</a>{fn}, then ask your class:</p>
  <p class="try-q">{e(c["question"])}</p>{heads}
  <div class="btns"><a class="btn solid" href="{e(clip_guide.video(tg["episode"], c["start"]))}" data-track="Clip: {e(tg["name"])}|youtube">Play from {clip_guide.clock(c["start"])}<span class="sr-only"> on YouTube, {e(tg["name"])}</span></a><span class="stop-at">Stop at {clip_guide.clock(c["stop"])}</span><a class="btn" href="clip-guide.html">Pick a different clip</a></div>''')
    try_first = spot("try-clip", tries, '<p>Play a short clip, then ask your class one question.</p><div class="btns"><a class="btn solid" href="clip-guide.html">Pick a clip</a></div>', "div")
    missing = set(by) - {k for *_, it in SUBJECTS for k, _ in it}
    if missing: raise SystemExit(f"teach_this.py: add these episodes to SUBJECTS: {sorted(missing)}")
    link = [f'<a href="teach/Path_Finders_Q{q}_class_set.pdf" data-track="Path Finders Q{q} class set|view">{e(s["title"])}</a>' for q, s in series.items()]
    sets = ", ".join(link[:-1]) + " or " + link[-1]
    return f'''<main id="main">
<div class="hero"><div class="wrap">
  <p class="eyebrow">For teachers</p>
  <h1>Teach This</h1>
  <p class="lede">Free lesson plans, career activities and handouts for high school. No account needed.</p>
  <nav class="qnav" aria-label="On this page"><a class="btn solid" href="find.html">Find what you need</a><a class="btn" href="#time">Choose by time</a><a class="btn" href="#guides">Guides and kits</a><a class="btn" href="lessons.html">Lessons</a><a class="btn" href="#subjects">Episodes by subject</a><a class="btn" href="#librarians">For librarians</a><a class="btn" href="#lead">For student leaders</a></nav>
</div></div>
<section class="try-first" aria-labelledby="first"><div class="wrap">
  <h2 id="first">New here? Try this first</h2>
  {try_first}
</div></section>
<section class="band alt" aria-labelledby="time"><div class="wrap">
  <h2 id="time">How much time do you have?</h2>
  <dl class="know-list by-time">
    <dt>10 minutes</dt><dd>Play a <a href="clip-guide.html">short clip</a> and ask one question.</dd>
    <dt>A substitute</dt><dd>Leave the <a href="substitute.html">substitute plan</a>. It needs no prep.</dd>
    <dt>20 minutes</dt><dd>Take a <a href="#guides">Spark quiz</a>, then read one Path Finder with a partner.</dd>
    <dt id="lessons">One class</dt><dd>Teach a <a href="lessons.html">ready-made lesson</a>, run an <a href="#guides">activity kit</a>, try <a href="who-does-the-job.html">Who does the job?</a> with the majors guide, or <a href="#plan">play a full episode</a>.</dd>
    <dt>Two weeks or more</dt><dd>Assign episodes as homework, talk about them in class, and finish with the <a href="#guides">guide\u2019s</a> reflection.</dd>
  </dl>
  <p class="alt-plan"><strong>The lessons and kits are new.</strong> No class has tried them yet, so the timings are our best guess.</p>
  {said("natalie-pageler", "it\u2019s important not only to teach people about the newest tools, but to teach people how to constantly learn.", "[Dr. Natalie Pageler], children\u2019s doctor")}
</div></section>
<section aria-labelledby="guides"><div class="wrap">
  <h2 id="guides">Pick a topic</h2>
  <p><strong>Guides</strong> have discussion prompts, activities and standards. <strong id="kits">Activity kits</strong> fill one class. <strong>Path Finders</strong> are cards that show each guest\u2019s path from college to today. <strong>Spark quizzes</strong> help students pick a guest.</p>
  <ul class="kits">{rows}</ul>
</div></section>
<section class="band alt" aria-labelledby="plan"><div class="wrap">
  <h2 id="plan">Play a full episode in class</h2>
  <p>A 50-minute plan. These interviews fit whole: {short}. For a longer one, play the first 25 minutes.</p>
  <ol class="plan">{steps}</ol>
  <div class="btns"><a class="btn gold" href="teach/Listening_Sheet.pdf" data-track="Listening Sheet|view">Listening Sheet (PDF)</a><a class="btn" href="teach/Listening_Sheet.docx" download data-track="Listening Sheet|download">Listening Sheet (Word)</a></div>
  <p class="alt-plan"><strong>After listening?</strong> Students fill in the <a href="teach/Student_Reflection_Page.pdf" data-track="Student Reflection Page|view">Student Reflection Page (PDF)</a> to keep.</p>
  <p class="alt-plan"><strong>New words?</strong> Hand out <a href="ai-words.html">AI words in plain English</a>, and <a href="ai-for-school.html">how to use AI for schoolwork and still learn</a>.</p>
  <p class="alt-plan"><strong>Rather read it?</strong> Every interview has a <a href="transcripts.html">transcript</a>, and the <a href="topic-finder.html">topic finder</a> compares what guests said about one question.</p>
</div></section>
<section aria-labelledby="subjects"><div class="wrap">
  <h2 id="subjects">What do you teach?</h2>
  <p>Pick an episode, or open every lesson for your subject.</p>
  <div class="subjects">{subj}</div>
  <p class="note" id="family-note"><span aria-hidden="true">* </span>{e(series[1]["family"])}</p>
</div></section>
<section class="band alt" aria-labelledby="lead"><div class="wrap">
  <h2 id="lead">Students: lead a session</h2>
  <p>A 40-minute plan for a club, a study group or a library meetup. You don\u2019t need to be an expert.</p>
  <ol class="plan lead">{lead}</ol>
  <p class="alt-plan"><strong>Got a question you can\u2019t answer?</strong> Look it up together, or <a href="index.html#ask">send it to us</a> for a future guest.</p>
</div></section>
<section aria-labelledby="librarians"><div class="wrap">
  <h2 id="librarians">For librarians</h2>
  <p>For high school and early college readers. It\u2019s all free to print and share.</p>
  <div class="ways">
    <div><h3>Make a display</h3><p>Pick titles from the <a href="bookshelf.html">Guest Bookshelf</a> and put a Path Finder next to each guest\u2019s book. Print all six cards for {sets}.</p></div>
    <div><h3>Host a meetup</h3><p>Use the <a href="#lead">40-minute session plan</a>. A student can lead it. For a bigger event, there\u2019s <a href="career-day.html">Career Day in a Box</a>.</p></div>
    <div><h3>Help one student</h3><p>Start with the <a href="career-quiz.html">career quiz</a>, then look up a job in the <a href="careers.html">career library</a>.</p></div>
  </div>
</div></section>
<section class="band alt" aria-labelledby="more"><div class="wrap">
  <h2 id="more">Other ways to use it</h2>
  <div class="ways">
    <div><h3>Counselors</h3><p>The <a href="counselors.html">counselors page</a> has a 15-minute one-on-one, a 25-minute group lesson and <a href="career-day.html">Career Day in a Box</a>.</p></div>
    <div><h3>Families</h3><p>The <a href="families.html">families page</a> has a first episode to try and questions to ask. A full series also works as a homeschool unit.</p></div>
  </div>
  <h3 class="know">Good to know</h3>
  <dl class="know-list">
    <dt>Right for students</dt><dd>A few episodes cover heavier subjects: see <a href="families.html#before">what to know before you listen</a>. We have no ads, but YouTube may show its own, so start the video before class.</dd>
    <dt>Standards</dt><dd>The guides list Common Core speaking and listening standards and the ASCA student standards. Q2 and Q3 add the C3 Framework, and Q4 adds NGSS.</dd>
    <dt>Sharing</dt><dd>Copy it, post it for your class or change it, as long as it stays free and keeps our credit line (<a href="https://creativecommons.org/licenses/by-nc-sa/4.0/">CC BY-NC-SA 4.0</a>).</dd>
  </dl>
</div></section>
<section aria-labelledby="tell"><div class="wrap">
  <h2 id="tell">Used it with students?</h2>
  <p>Two minutes of feedback tells us what to make next.</p>
  <div class="btns"><a class="btn gold" href="feedback.html">Tell us how it went</a><a class="btn" href="index.html#contact">Get in touch</a></div>
</div></section>
</main>'''
