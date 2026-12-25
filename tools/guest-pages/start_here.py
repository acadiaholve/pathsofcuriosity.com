"""The student Start here page (start-here.html) and the career facts list the counselor handout points to.

Career facts link to My Next Move (mynextmove.org), the U.S. Department of Labor's free career site
for students: each page shows pay, education and job outlook. Codes checked Dec 23, 2026.
Add careers here when a new series comes out; each needs at least one series number.
"""
import html
e = html.escape

ONET = "https://www.mynextmove.org/profile/summary/"

# series number -> careers on that series' map: (name shown, O*NET code)
CAREERS = {
    1: [("Pediatrician", "29-1221.00"), ("Emergency medicine physician", "29-1214.00"), ("Critical care nurse", "29-1141.03"),
        ("Health informatics specialist", "15-1211.01"), ("Health services manager", "11-9111.00"), ("Data scientist", "15-2051.00"),
        ("Epidemiologist", "19-1041.00")],
    2: [("Lawyer", "23-1011.00"), ("Paralegal", "23-2011.00"), ("Law professor", "25-1112.00"), ("Political scientist", "19-3094.00"),
        ("Information security analyst", "15-1212.00"), ("Journalist", "27-3023.00")],
    3: [("Economist", "19-3011.00"), ("Survey researcher", "19-3022.00"), ("Sociologist", "19-3041.00"),
        ("Market research analyst", "13-1161.00"), ("Operations research analyst", "15-2031.00"),
        ("UX and digital interface designer", "15-1255.00"), ("Data scientist", "15-2051.00")],
    4: [("Physicist", "19-2012.00"), ("Astronomer", "19-2011.00"), ("Computer and information research scientist", "15-1221.00"),
        ("Software developer", "15-1252.00"), ("Electrical engineer", "17-2071.00"), ("Museum curator", "25-4012.00"),
        ("Writer and author", "27-3043.00")],
}

STEPS = [
    ("Find your spark", "Take a five-minute quiz for any series. Your result names the guests to hear first."),
    ("Hear from someone who does it", "Open a guest\u2019s page and play their episode. Every guest talks about a real day at work and how AI is changing it."),
    ("See how they got there", "Read the guest\u2019s Path Finder on the same page. It shows the turns from college to today, including the detours."),
    ("Keep going", "Pick a book the guests recommend from the Guest Bookshelf, then look up a job in the career library."),
]

def body(series, q_icon):
    quiz = lambda s: next(h for t, h, n in s["res"] if "quiz" in t)
    cmap = lambda s: next(h for t, h, n in s["res"] if t == "Career Landscape Map")
    quizzes = "".join(f'<li><a class="pick" href="{quiz(s)}" data-track="{"" if q == 1 else f"Q{q} "}Whats Your Spark|view"><span class="q-tile" aria-hidden="true">{q_icon(q, 26)}</span><span>{e(s["title"])}</span></a></li>' for q, s in series.items())
    steps = "".join(f'<li><h3>{e(t)}</h3><p>{e(d)}</p></li>' for t, d in STEPS)
    facts = ""
    for q, s in series.items():
        if q not in CAREERS: continue
        li = "".join(f'<li><a href="{ONET}{code}">{e(name)}</a></li>' for name, code in CAREERS[q])
        facts += f'<div><h3>{e(s["title"])}</h3><ul>{li}</ul><p class="fine"><a href="{cmap(s)}">See the full career map<span class="sr-only"> for {e(s["title"])}</span></a></p></div>'
    return f'''<main id="main">
<div class="hero"><div class="wrap">
  <p class="eyebrow">For students</p>
  <h1>Start here</h1>
  <p class="lede">Curious where AI fits in your future? Four steps take you from a five-minute quiz to the real people, paths and books behind a career.</p>
</div></div>
<section aria-labelledby="steps"><div class="wrap">
  <h2 id="steps">Four steps</h2>
  <ol class="student-steps">{steps}</ol>
  <p class="alt-plan"><strong>Not sure where to start?</strong> Try <a href="guests/mayank-goel.html">Mayank Goel</a>. In 20 minutes, you\u2019ll hear what your earbuds could one day tell your doctor.</p>
  <p class="alt-plan"><strong>Finished listening?</strong> Use the <a href="teach/Student_Reflection_Page.pdf" data-track="Student Reflection Page|view">Student Reflection Page (PDF)</a> to note what surprised you, a job to look into and your next step. Type in it or print it. It\u2019s yours, and nothing you write is sent to us.</p>
  <p class="alt-plan"><strong>Want to share it?</strong> <a href="teach-this.html#lead">Lead a session</a> for a club or study group with our 40-minute plan.</p>
</div></section>
<section class="band alt" aria-labelledby="quiz"><div class="wrap">
  <h2 id="quiz">Step 1: pick a quiz</h2>
  <p>Choose the series that sounds most interesting. You can take them all.</p>
  <ul class="picks">{quizzes}</ul>
  <div class="btns"><a class="btn" href="year-1.html#guests">Browse all 24 guests</a><a class="btn" href="bookshelf.html">Guest Bookshelf</a></div>
</div></section>
<section aria-labelledby="finder"><div class="wrap">
  <h2 id="finder">Have a question about AI?</h2>
  <p>\u201cWill AI take people\u2019s jobs?\u201d \u201cWhat should you study?\u201d See what different guests said about the same question, in their own words.</p>
  <div class="btns"><a class="btn gold" href="topic-finder.html">Open the topic finder</a></div>
</div></section>
<section class="band alt" aria-labelledby="ask"><div class="wrap">
  <h2 id="ask">Ask a guest</h2>
  <p>What would you ask someone who works with AI every day? Send us your question and we may ask it in an upcoming interview. We don\u2019t ask for your name or email.</p>
  <div class="btns"><a class="btn gold" href="index.html#ask">Send a question</a></div>
</div></section>
<section aria-labelledby="careers"><div class="wrap">
  <h2 id="careers">Check the facts on a career</h2>
  <p>Our career library shows what a job is like, what it pays, how people get in, what guests said about it and something to try.</p>
  <div class="btns"><a class="btn gold" href="careers.html">Open the career library</a><a class="btn" href="careers.html#no-degree">Jobs without a four-year degree</a></div>
  <details class="more-facts"><summary>Jobs from the career maps, on My Next Move</summary>
  <p>Each link opens <strong>My Next Move</strong>, the U.S. Department of Labor\u2019s free career site, with pay, the education you need and how many jobs are expected.</p>
  <div class="facts-grid">{facts}</div></details>
</div></section>
<section class="band alt" aria-labelledby="adults"><div class="wrap">
  <h2 id="adults">For counselors and teachers</h2>
  <p>Use these steps in a one-on-one or a class. The <a href="teach/Counselor_Guide.pdf" data-track="Counselor Guide|view">one-page counselor guide (PDF)</a> has a 15-minute plan, and <a href="teach-this.html">Teach This</a> has class guides and handouts.</p>
</div></section>
</main>'''
