"""The page for school counselors (counselors.html): a one-on-one, an advisory lesson, a note for families."""
import html
import clip_guide
from guest_quotes import said
from guest_pick import INTO, clip, into, spot
e = html.escape

# About 25 minutes, for an advisory period or a small group
PLAN = [(6, "Quiz", "Everyone takes one Spark quiz, on a phone or on paper."),
        (4, "Compare", "In pairs: does your result sound like you? What did it miss?"),
        (10, "Play and talk", "Play one short clip, then ask the question that goes with it."),
        (5, "Next step", "Each student writes down one job to look up and one person to ask about it.")]

# Career Day in a Box: made by tools/teach/career_day/build.py
CAREER_DAY = [("Slides", [("PowerPoint", "Career_Day_Slides.pptx"), ("PDF", "Career_Day_Slides.pdf"), ("Low-ink", "Career_Day_Slides_low-ink.pdf")]),
              ("Poster", [("PDF", "Career_Day_Poster.pdf"), ("Low-ink", "Career_Day_Poster_low-ink.pdf")]),
              ("Table signs", [("PDF", "Table_Signs.pdf"), ("Low-ink", "Table_Signs_low-ink.pdf")]),
              ("Student passport", [("PDF", "Student_Passport.pdf")]),
              ("Printed clips", [("PDF", "Printed_Clips.pdf")]),
              ("Emails to families", [("Word", "Emails_to_Families.docx")])]

# Wording from the ASCA Student Standards: Mindsets & Behaviors for Student Success (2021)
ASCA = [("M 6", "Understanding that postsecondary education and life-long learning are necessary for long-term success"),
        ("B-LS 1", "Critical-thinking skills to make informed decisions"),
        ("B-LS 7", "Long- and short-term academic, career and social/emotional goals"),
        ("B-LS 9", "Decision-making informed by gathering evidence, getting others\u2019 perspectives and recognizing personal bias")]
ASCA_PDF = "https://www.isbe.net/Documents/mindsets-behaviors-2021.pdf"

def body(series, turn, guest_href):
    steps = "".join(f'<li><span class="min">{m} min</span><h3>{t}</h3><p>{e(d)}</p></li>' for m, t, d in PLAN)
    picks = ""
    for q, likes in INTO.items():  # one clip under each heading, a different guest on every visit
      ways = []
      for g in into(turn, q):
        c = clip(g)
        if not c: continue
        fn = '<a href="year-1.html#family-note" aria-label="Family member, see note">*</a>' if g["family"] else ""
        heads = f' Heads-up: {e(c["heads_up"][0].lower() + c["heads_up"][1:])}' if c["heads_up"] else ""
        ways.append(f'<strong>{e(c["title"])}</strong> Guest: <a href="{guest_href(g)}">{e(g["name"])}</a>{fn}. <a href="{e(clip_guide.video(g["episode"], c["start"]))}" data-track="Clip: {e(g["name"])}|youtube">Play from {clip_guide.clock(c["start"])}<span class="sr-only"> on YouTube, {e(g["name"])}</span></a>, about {clip_guide.minutes(c)} minutes.{heads}')
      picks += f'<div><h3>{e(likes)}</h3><p>{spot(f"clip-pick-{q}", ways, f'''<a href="clip-guide.html#q{q}">See clips for this interest</a>.''')}</p></div>'
    kit = "".join(f"<dt>{t}</dt><dd>" + " \u00b7 ".join(f'<a href="teach/career-day/{f}" data-track="Career Day {t}|{"view" if f.endswith("pdf") else "download"}"{"" if f.endswith("pdf") else " download"}>{l}<span class="sr-only"> of the {t.lower()}</span></a>' for l, f in fs) + "</dd>" for t, fs in CAREER_DAY)
    asca = "".join(f"<dt>{c}</dt><dd>{e(t)}</dd>" for c, t in ASCA)
    quizzes = "".join(f'<li><a class="btn" href="{next(h for t, h, n in s["res"] if "quiz" in t)}" data-track="{"" if q == 1 else f"Q{q} "}Whats Your Spark|view">{e(s["title"])}</a></li>' for q, s in series.items())
    return f'''<main id="main">
<div class="hero"><div class="wrap">
  <p class="eyebrow">For school counselors and college advisors</p>
  <h1>Career activities for school counselors</h1>
  <p class="lede">Free ways to help a student picture a career they haven\u2019t met yet, and see how AI is changing it.</p>
  <nav class="qnav" aria-label="On this page"><a class="btn solid" href="find.html">Find what you need</a><a class="btn" href="#one">One-on-one</a><a class="btn" href="#group">Group lesson</a><a class="btn" href="#career-day">Career day</a><a class="btn" href="#standards">Standards</a><a class="btn" href="#send">Note for families</a><a class="btn" href="undecided.html">Undecided college students</a></nav>
</div></div>
<section aria-labelledby="one"><div class="wrap">
  <h2 id="one">With one student: 15 minutes</h2>
  <p>Take a quiz, open the career map, read one guest\u2019s Path Finder and choose a next step. The one-page guide has the timing.</p>
  <p>College isn\u2019t the plan? Open the <a href="careers.html#no-degree">jobs that don\u2019t need a four-year degree</a>. Each page prints.</p>
  <p>\u201cI\u2019m pre-med.\u201d See <a href="majors.html#plans">which majors fit pre-med, pre-law and other plans</a>. Each one prints on a page.</p>
  <p>Thinking about more than one major? Ask for a <a href="majors/challenge.html">three-major challenge</a> card, then put two of them <a href="majors/compare.html">side by side</a>.</p>
  <div class="btns"><a class="btn gold" href="teach/Counselor_Guide.pdf" data-track="Counselor Guide|view">Counselor guide (PDF)</a><a class="btn" href="careers.html">Career library</a><a class="btn" href="majors.html">AI and 100 college majors</a><a class="btn" href="teach-this.html#guides">Maps and Path Finders</a></div>
  {said("nathan-wessler", "What has served me best is to make the best decision I can when that decision is in front of me.", "[Nathan Wessler], ACLU lawyer")}
</div></section>
<section class="band alt" aria-labelledby="group"><div class="wrap">
  <h2 id="group">With a group: 25 minutes</h2>
  <ol class="plan four-up">{steps}</ol>
  <h3 class="know">Pick a quiz</h3>
  <p>If students don\u2019t have a topic in mind, use the <a href="career-quiz.html">career quiz</a>. It covers all four series.</p>
  <ul class="btns" style="list-style:none;margin-top:12px">{quizzes}</ul>
  <h3 class="know">Pick a clip</h3>
  <p>Choose one that fits your students. The guests change each time you visit.</p>
  <div class="ways" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,360px),1fr))">{picks}</div>
  <p class="fine">The clip titles are ours, not quotes. Find one for every guest in the <a href="clip-guide.html">clip guide</a>.</p>
  <p class="alt-plan"><strong>Plans after high school?</strong> Two pages to hand out: <a href="other-ways.html">paths besides four years of college</a> and <a href="paying.html">paying for college or training</a>. Each prints on one page.</p>
  <p class="alt-plan"><strong>Want one page to take home?</strong> Students can fill in <a href="my-plan.html">a one-page plan</a> and print it. Nothing they type is saved.</p>
  <p class="alt-plan"><strong>College students?</strong> Run the <a href="undecided.html">30-minute workshop for undecided students</a>.</p>
  <p class="alt-plan"><strong>Did it help?</strong> Ask the same question at the start and the end: \u201cName a job you\u2019d like to know more about, and say why.\u201d Compare the two answers.</p>
  <p class="alt-plan"><strong>About the quiz:</strong> it starts a conversation, but it isn\u2019t a tested career assessment. For one, try the U.S. Department of Labor\u2019s free <a href="https://www.mynextmove.org/explore/ip">O*NET Interest Profiler</a>.</p>
</div></section>
<section aria-labelledby="career-day"><div class="wrap">
  <h2 id="career-day">Career Day in a Box</h2>
  <p>A 45-minute career day for a school or library, with no speakers to book. Guests visit on video, and students move between five tables. One table is all jobs that don\u2019t need a four-year degree.</p>
  <div class="btns"><a class="btn gold" href="teach/career-day/Career_Day_in_a_Box.zip" download data-track="Career Day Kit|download">Download the whole kit (ZIP)</a><a class="btn" href="teach/career-day/Organizer_Guide.pdf" data-track="Career Day Organizer Guide|view">Organizer guide (PDF)</a></div>
  <h3 class="know">Or take one piece</h3>
  <dl class="know-list">{kit}</dl>
  <p class="fine">This kit is new, and no school or library has tried it yet. <a href="feedback.html">Tell us how it goes</a>.</p>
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
