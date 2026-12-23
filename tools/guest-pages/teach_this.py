"""The Teach This page (teach-this.html): guides, one-class plan, episodes by school subject."""
import html
e = html.escape

# Minutes per episode, from Apple Podcasts. Add new episodes here when they come out.
MINUTES = {(1, 1): 24, (1, 2): 19, (1, 3): 32, (1, 4): 31, (1, 5): 33, (1, 6): 20,
           (2, 1): 38, (2, 2): 39, (2, 3): 35, (2, 4): 44, (2, 5): 38, (2, 6): 41,
           (3, 1): 45, (3, 2): 51, (3, 3): 33, (3, 4): 52, (3, 5): 25, (3, 6): 37,
           (4, 1): 34, (4, 2): 35, (4, 3): 30, (4, 4): 34, (4, 5): 27, (4, 6): 44}

# (classes it fits, one activity in the guide)
GUIDES = {1: ("Biology, health, computer science", "The AI and the doctor disagree about a patient. Students decide what happens next."),
          2: ("Civics, government, debate", "Students play judge, lawyers and expert in a hearing on using AI in court."),
          3: ("Economics, psychology, statistics", "Students design two nudges for the school library and plan how to test them."),
          4: ("Physics, chemistry, space science", "Groups decide if a \u201cdiscovery\u201d is a real signal or just noise.")}

SUBJECTS = [
    ("Biology and health", [((1, 3), "AI in the ICU"), ((1, 4), "AI tools for kids\u2019 hospitals"), ((1, 5), "medical privacy and research"), ((1, 6), "devices that notice you\u2019re sick")]),
    ("Physics and space", [((4, 1), "new particles at CERN"), ((4, 2), "how stars made the elements"), ((4, 3), "colliding black holes"), ((4, 6), "quantum computing")]),
    ("Computer science", [((4, 5), "quantum sensors and dark matter"), ((4, 4), "galaxies on a supercomputer"), ((2, 3), "AI that searches evidence")]),
    ("Civics and government", [((2, 1), "phones, police and privacy"), ((2, 5), "fighting unfair algorithms"), ((2, 4), "who controls the internet")]),
    ("Economics and business", [((3, 1), "nudges and defaults"), ((3, 2), "fair lending"), ((2, 2), "when an app is the boss")]),
    ("Psychology and sociology", [((3, 6), "why we distrust algorithms"), ((3, 3), "riding along with Uber drivers"), ((3, 5), "technology and poverty"), ((3, 4), "who gains from smart devices")]),
    ("Advisory and careers", [((1, 2), "keeping humans in charge of AI"), ((1, 1), "running a hospital"), ((2, 6), "what law students need now")]),
]

PLAN = [(5, "Ask", "Read out the guide\u2019s opening question. Students write a quick guess."),
        (25, "Play", "Start the episode. Students fill in the Listening Sheet as they go."),
        (10, "Talk", "Use the discussion prompt, first in pairs, then together."),
        (10, "Compare", "Pass out the Path Finder. Which turn surprised you?")]

def body(series, gs, q_icon, guest_href):
    by = {(g["q"], g["ep"]): g for g in gs}
    rows = ""
    for q, s in series.items():
        fits, act = GUIDES[q]
        r = {t: h for t, h, n in s["res"]}
        name = "Teach This" if q == 1 else f"Q{q} Teach This"
        pre = "" if q == 1 else f"Q{q} "
        quiz, cmap = next(h for t, h in r.items() if "quiz" in t), r["Career Landscape Map"]
        pdf, word = next(h for t, h in r.items() if "(PDF)" in t), next(h for t, h in r.items() if "docx" in t)
        sr = f'<span class="sr-only"> for {e(s["title"])}</span>'
        rows += f'''<li class="kit">
      <span class="q-tile" aria-hidden="true">{q_icon(q, 30)}</span>
      <div class="kit-text"><h3>{e(s["title"])}</h3><p class="kit-fits">{e(fits)}</p><p>{e(act)}</p></div>
      <div class="kit-links">
        <p class="kit-main"><a class="btn solid" href="{pdf}" data-track="{name}|view">Open the guide{sr}</a><span><a href="{word}" download data-track="{name}|download">Word<span class="sr-only"> guide{sr}</span></a> <a href="{pdf.replace(".pdf", "_low-ink.pdf")}" data-track="{name}|download-lowink">Low-ink<span class="sr-only"> guide{sr}</span></a></span></p>
        <p class="kit-more"><span>Class slides:</span> <a href="teach/Class_Slides_Q{q}.pptx" download data-track="Class Slides Q{q}|download">PowerPoint<span class="sr-only"> slides{sr}</span></a> <a href="teach/Class_Slides_Q{q}.pdf" data-track="Class Slides Q{q}|view">PDF<span class="sr-only"> slides{sr}</span></a> <a href="teach/Class_Slides_Q{q}_low-ink.pdf" data-track="Class Slides Q{q}|download-lowink">Low-ink<span class="sr-only"> slides{sr}</span></a></p>
        <p class="kit-more"><span>For students:</span> <a href="{quiz}" data-track="{pre}Whats Your Spark|view">Spark quiz{sr}</a> <a href="{cmap}" data-track="{pre}Career Landscape Map|view">Career map{sr}</a> <a href="teach/Path_Finders_Q{q}_class_set.pdf" data-track="Path Finders Q{q} class set|view">Path Finders{sr}</a></p>
      </div></li>'''
    steps = "".join(f'<li style="--m:{m}"><span class="min">{m} min</span><h3>{t}</h3><p>{e(d)}</p></li>' for m, t, d in PLAN)
    subj = ""
    for name, items in SUBJECTS:
        li = ""
        for k, about in items:
            g = by[k]
            fn = '<a class="fn" href="#family-note" aria-label="Family member, see note below">*</a>' if g["family"] else ""
            li += f'<li><a href="{guest_href(g)}">{e(g["name"])}</a>{fn}<span>{e(about)} \u00b7&nbsp;{MINUTES[k]}&nbsp;min</span></li>'
        subj += f'<div><h3>{e(name)}</h3><ul>{li}</ul></div>'
    missing = set(by) - {k for _, it in SUBJECTS for k, _ in it}
    if missing: raise SystemExit(f"teach_this.py: add these episodes to SUBJECTS: {sorted(missing)}")
    return f'''<main id="main">
<div class="hero"><div class="wrap">
  <p class="eyebrow">For teachers, counselors, librarians and families</p>
  <h1>Teach This</h1>
  <p class="lede">Free guides and handouts for every series, ready for your next class. No account and no prep.</p>
  <nav class="qnav" aria-label="On this page"><a class="btn" href="#guides">Get a guide</a><a class="btn" href="#plan">One-class plan</a><a class="btn" href="clip-guide.html">Short clips</a><a class="btn" href="#subjects">Episodes by subject</a><a class="btn" href="#more">Other ways to use it</a></nav>
</div></div>
<section aria-labelledby="guides"><div class="wrap">
  <h2 id="guides">Pick a topic</h2>
  <p>Each guide has discussion prompts for every episode, timed activities, learning goals and standards. The class slides have one slide per guest, with a short clip to play and a question to ask.</p>
  <ul class="kits">{rows}</ul>
  <p class="fine">Path Finders are 4 \u00d7 6 cards, one per guest, that show the path from college to today.</p>
</div></section>
<section class="band alt" aria-labelledby="plan"><div class="wrap">
  <h2 id="plan">Use it in one class</h2>
  <p>A 50-minute plan that works with any episode.</p>
  <ol class="plan">{steps}</ol>
  <div class="btns"><a class="btn gold" href="teach/Listening_Sheet.pdf" data-track="Listening Sheet|view">Listening Sheet (PDF)</a><a class="btn" href="teach/Listening_Sheet.docx" download data-track="Listening Sheet|download">Listening Sheet (Word)</a></div>
  <p class="alt-plan"><strong>After listening?</strong> Students fill in the <a href="teach/Student_Reflection_Page.pdf" data-track="Student Reflection Page|view">Student Reflection Page (PDF)</a> on a computer or on paper: what surprised them, a job to learn more about and a next step. It\u2019s theirs to keep or share with you.</p>
  <p class="alt-plan"><strong>Only 10 minutes?</strong> The <a href="clip-guide.html">clip guide</a> has one short part of every interview, with a start time and a question to ask.</p>
  <p class="alt-plan"><strong>Rather read it?</strong> Every Year 1 interview has a full <a href="transcripts.html">transcript</a>.</p>
  <p class="alt-plan"><strong>Only 20 minutes?</strong> Take the Spark quiz, then read one Path Finder and share a result with a partner.</p>
  <p class="alt-plan"><strong>Two weeks or more?</strong> Assign one episode at a time as homework, talk about it in class, and finish with the guide\u2019s final reflection.</p>
</div></section>
<section aria-labelledby="subjects"><div class="wrap">
  <h2 id="subjects">What do you teach?</h2>
  <p>Start with an episode that fits your class. Each guest page has the listen links.</p>
  <div class="subjects">{subj}</div>
  <p class="note" id="family-note"><span aria-hidden="true">* </span>{e(series[1]["family"])}</p>
</div></section>
<section class="band alt" aria-labelledby="more"><div class="wrap">
  <h2 id="more">Other ways to use it</h2>
  <div class="ways">
    <div><h3>Counselors</h3><p>Open the career map in a one-on-one, find a job that sounds interesting, then hand over that guest\u2019s Path Finder. The <a href="teach/Counselor_Guide.pdf" data-track="Counselor Guide|view">one-page counselor guide</a> has a 15-minute plan, and <a href="start-here.html#careers">career facts</a> link to official pay and outlook figures.</p></div>
    <div><h3>Librarians</h3><p>Build a display from the <a href="bookshelf.html">Guest Bookshelf</a>, with a Path Finder next to each guest\u2019s book.</p></div>
    <div><h3>Families</h3><p>Listen together, take the quiz, and talk over one discussion prompt. A full series also works as a homeschool unit.</p></div>
  </div>
  <h3 class="know">Good to know</h3>
  <dl class="know-list">
    <dt>Right for students</dt><dd>Every episode is clean and has no ads. Guests talk about their own jobs, and nobody pays to have a book mentioned.</dd>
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
