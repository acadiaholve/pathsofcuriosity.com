"""The page for school counselors (counselors.html): a one-on-one, an advisory lesson, a note for families."""
import html
import clip_guide
e = html.escape

# About 25 minutes, for an advisory period or a small group
PLAN = [(6, "Quiz", "Everyone takes one Spark quiz, on a phone or on paper."),
        (4, "Compare", "In pairs: does your result sound like you? What did it miss?"),
        (10, "Play and talk", "Play one short clip, then ask the question that goes with it."),
        (5, "Next step", "Each student writes down one job to look up and one person to ask about it.")]

CLIPS = [((3, 6), "College planning"), ((2, 6), "First jobs"), ((1, 2), "Using AI wisely")]

# Wording from the ASCA Student Standards: Mindsets & Behaviors for Student Success (2021)
ASCA = [("M 6", "Understanding that postsecondary education and life-long learning are necessary for long-term success"),
        ("B-LS 1", "Critical-thinking skills to make informed decisions"),
        ("B-LS 7", "Long- and short-term academic, career and social/emotional goals"),
        ("B-LS 9", "Decision-making informed by gathering evidence, getting others\u2019 perspectives and recognizing personal bias")]
ASCA_PDF = "https://www.isbe.net/Documents/mindsets-behaviors-2021.pdf"

def body(series, eps, gs, guest_href):
    by = {(g["q"], g["ep"]): g for g in gs}
    ep_by = {(x["q"], x["ep"]): x for x in eps}
    clip = {(c["q"], c["ep"]): c for c in clip_guide.clips()}
    steps = "".join(f'<li><span class="min">{m} min</span><h3>{t}</h3><p>{e(d)}</p></li>' for m, t, d in PLAN)
    picks = ""
    for k, topic in CLIPS:
        c, g = clip[k], by[k]
        heads = f' Heads-up: {e(c["heads_up"][0].lower() + c["heads_up"][1:])}' if c["heads_up"] else ""
        picks += f'<div><h3>{e(topic)}</h3><p><strong>{e(c["title"])}</strong> Guest: <a href="{guest_href(g)}">{e(g["name"])}</a>. <a href="{e(clip_guide.video(ep_by[k], c["start"]))}" data-track="Clip: {e(g["name"])}|youtube">Play from {clip_guide.clock(c["start"])}<span class="sr-only"> on YouTube, {e(g["name"])}</span></a>, about {clip_guide.minutes(c)} minutes.{heads}</p></div>'
    asca = "".join(f"<dt>{c}</dt><dd>{e(t)}</dd>" for c, t in ASCA)
    quizzes = "".join(f'<li><a class="btn" href="{next(h for t, h, n in s["res"] if "quiz" in t)}" data-track="{"" if q == 1 else f"Q{q} "}Whats Your Spark|view">{e(s["title"])}</a></li>' for q, s in series.items())
    return f'''<main id="main">
<div class="hero"><div class="wrap">
  <p class="eyebrow">For school counselors and college advisors</p>
  <h1>Counselors</h1>
  <p class="lede">Free ways to help a student picture a career they haven\u2019t met yet.</p>
  <nav class="qnav" aria-label="On this page"><a class="btn" href="#one">One-on-one</a><a class="btn" href="#group">Group lesson</a><a class="btn" href="#undecided">Undecided students</a><a class="btn" href="#standards">Standards</a><a class="btn" href="#send">Note for families</a></nav>
</div></div>
<section aria-labelledby="one"><div class="wrap">
  <h2 id="one">With one student: 15 minutes</h2>
  <p>Take a quiz, open the career map, read one guest\u2019s Path Finder and choose a next step. The one-page guide has the timing.</p>
  <p>If college isn\u2019t the plan, or isn\u2019t the plan yet, open the <a href="careers.html#no-degree">jobs that don\u2019t need a four-year degree</a>. Each page prints for a student to take home.</p>
  <div class="btns"><a class="btn gold" href="teach/Counselor_Guide.pdf" data-track="Counselor Guide|view">Counselor guide (PDF)</a><a class="btn" href="careers.html">Career library</a><a class="btn" href="majors.html">AI and 100 college majors</a><a class="btn" href="teach-this.html#guides">Maps and Path Finders</a></div>
</div></section>
<section class="band alt" aria-labelledby="group"><div class="wrap">
  <h2 id="group">With a group: 25 minutes</h2>
  <ol class="plan four-up">{steps}</ol>
  <h3 class="know">Pick a quiz</h3>
  <p>If students don\u2019t have a topic in mind, use the <a href="career-quiz.html">career quiz</a>. It covers all four series.</p>
  <ul class="btns" style="list-style:none;margin-top:12px">{quizzes}</ul>
  <h3 class="know">Clips that work well</h3>
  <div class="ways">{picks}</div>
  <p class="fine">The clip titles are ours, not quotes. Find one for every guest in the <a href="clip-guide.html">clip guide</a>.</p>
  <p class="alt-plan"><strong>Did it help?</strong> Ask the same question at the start and the end: \u201cName a job you\u2019d like to know more about, and say why.\u201d Compare the two answers.</p>
  <p class="alt-plan"><strong>About the quiz:</strong> it starts a conversation, but it isn\u2019t a tested career assessment. For one, try the U.S. Department of Labor\u2019s free <a href="https://www.mynextmove.org/explore/ip">O*NET Interest Profiler</a>.</p>
</div></section>
<section aria-labelledby="undecided"><div class="wrap doc">
  <h2 id="undecided">College advisors: undecided students</h2>
  <p>Before you meet, ask the student to do the <a href="majors/challenge.html">three-major challenge</a> and bring the card. Then:</p>
  <ul>
    <li><strong>Compare.</strong> Put two of the three <a href="majors/compare.html">side by side</a>: what you study, the jobs and the pay.</li>
    <li><strong>Hear from someone who switched.</strong> One elective changed <a href="guests/jathan-sadowski.html">Jathan Sadowski</a>’s major, and one physics class changed <a href="guests/brian-oshea.html">Brian O’Shea</a>’s.</li>
    <li><strong>Try before choosing.</strong> Each major’s page has one free thing to do. Pick one, and one class to look at next term.</li>
  </ul>
  <p>Use your own school’s catalog for requirements and deadlines. We only cover the majors themselves.</p>
  <div class="btns"><a class="btn gold" href="majors/for-counselors.html">A 15-minute conversation about majors</a></div>
</div></section>
<section class="band alt" aria-labelledby="standards"><div class="wrap">
  <h2 id="standards">Standards it supports</h2>
  <p>From the <a href="{ASCA_PDF}">ASCA Student Standards: Mindsets &amp; Behaviors for Student Success (PDF)</a>. We matched these ourselves, and ASCA hasn\u2019t reviewed them.</p>
  <dl class="know-list">{asca}</dl>
</div></section>
<section aria-labelledby="send"><div class="wrap">
  <h2 id="send">A note for families</h2>
  <p>Copy this into your newsletter or an email home.</p>
  <blockquote class="paste"><p>Wondering how AI will change the jobs your student is thinking about? Paths of Curiosity in an AI World is a free podcast made by two students. They ask doctors, lawyers, physicists and others what their work is like and how they got there. Every series has a five-minute quiz and a career map. There is no account to make. Start with the page for families: pathsofcuriosity.com/families</p></blockquote>
  <div class="btns"><a class="btn" href="families.html">See the families page</a><a class="btn" href="feedback.html">Tell us how it went</a></div>
</div></section>
</main>'''
