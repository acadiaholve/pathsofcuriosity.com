"""The student Start here page (start-here.html) and the career facts list the counselor handout points to.

Career facts link to My Next Move (mynextmove.org), the U.S. Department of Labor's free career site
for students: each page shows pay, education and job outlook. Codes checked Dec 23, 2026.
Add careers here when a new series comes out; each needs at least one series number.
"""
import html
from guest_quotes import said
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
    ("Find your spark", "<a href=\"career-quiz.html\">Take the career quiz</a>. Your result names a guest to hear first and jobs to look up."),
    ("Hear from someone who does it", "<a href=\"year-1.html#guests\">Pick a guest</a> and play their episode."),
    ("See how they got there", "On the same page, read the guest\u2019s Path Finder: the path from college to today, with all its turns. Then <a href=\"my-map.html\">make your own</a>."),
    ("Keep going", "Look up a job in the <a href=\"careers.html\">career library</a>, <a href=\"games.html\">play a game</a>, or pick a book from the <a href=\"bookshelf.html\">Guest Bookshelf</a>."),
]

def body(series, q_icon, pick):
    quiz = lambda s: next(h for t, h, n in s["res"] if "quiz" in t)
    cmap = lambda s: next(h for t, h, n in s["res"] if t == "Career Landscape Map")
    quizzes = "".join(f'<li><a class="pick" href="{quiz(s)}" data-track="{"" if q == 1 else f"Q{q} "}Whats Your Spark|view"><span class="q-tile" aria-hidden="true">{q_icon(q, 26)}</span><span>{e(s["title"])}</span></a></li>' for q, s in series.items())
    steps = "".join(f'<li><h3>{e(t)}</h3><p>{d}</p></li>' for t, d in STEPS)
    facts = ""
    for q, s in series.items():
        if q not in CAREERS: continue
        li = "".join(f'<li><a href="{ONET}{code}">{e(name)}</a></li>' for name, code in CAREERS[q])
        facts += f'<div><h3>{e(s["title"])}</h3><ul>{li}</ul><p class="fine"><a href="{cmap(s)}">See the full career map<span class="sr-only"> for {e(s["title"])}</span></a></p></div>'
    return f'''<main id="main">
<div class="hero"><div class="wrap">
  <p class="eyebrow">For students</p>
  <h1>Start here</h1>
  <p class="lede">Curious where AI fits in your future? Start with these four steps.</p>
</div></div>
<section aria-labelledby="steps"><div class="wrap">
  <h2 id="steps" class="sr-only">Four steps</h2>
  <ol class="student-steps">{steps}</ol>
  <p class="alt-plan"><strong>Not sure where to start?</strong> {pick}</p>
  <p class="alt-plan"><strong>Finished listening?</strong> Use the <a href="teach/Student_Reflection_Page.pdf" data-track="Student Reflection Page|view">Student Reflection Page (PDF)</a> to note what surprised you and your next step. It\u2019s yours. Nothing you write is sent to us.</p>
  <p class="alt-plan"><strong>In grades 9 to 12?</strong> See <a href="this-year.html">what to try this year</a>, then put <a href="my-plan.html">your plan on one page</a>.</p>
  <p class="alt-plan"><strong>Like someone\u2019s job?</strong> <a href="email-someone.html">Write them a short email</a>. We\u2019ll help you with the words.</p>
  <p class="alt-plan"><strong>Not sure about four years of college?</strong> See <a href="other-ways.html">more ways in</a>, and <a href="paying.html">how to pay for college or training</a>.</p>
  <p class="alt-plan"><strong>Want to understand AI better?</strong> Start with <a href="ai-words.html">AI words in plain English</a>, then <a href="ai-for-school.html">use it for schoolwork and still learn</a>.</p>
  <p class="alt-plan"><strong>Want to share it?</strong> <a href="teach-this.html#lead">Lead a session</a> for a club or study group. It takes 40 minutes.</p>
</div></section>
<section class="band alt" aria-labelledby="quiz"><div class="wrap">
  <h2 id="quiz">Still deciding?</h2>
  {said("maura-grossman", "When I was at Brown University, I had no idea what I wanted to be when I grew up.", "[Dr. Maura Grossman], who became a psychologist, then a lawyer, then a computer science professor")}
  <p class="alt-plan">The <a href="career-quiz.html">career quiz</a> covers everything. If you have a favorite topic, take its five-minute quiz.</p>
  <ul class="picks">{quizzes}</ul>
</div></section>
<section aria-labelledby="questions"><div class="wrap">
  <h2 id="questions">Got a question?</h2>
  <div class="ways">
    <div><h3 id="finder">See what our guests said</h3><p>\u201cWill AI take people\u2019s jobs?\u201d \u201cWhat should you study?\u201d Read their answers in the <a href="topic-finder.html">topic finder</a>.</p></div>
    <div><h3 id="ask">Ask an expert</h3><p>What would you ask about their job, their path, or AI? <a href="index.html#ask">Send us your question</a>, and we may ask it in a future interview. We don\u2019t ask for your name or email.</p></div>
  </div>
</div></section>
<section class="band alt" aria-labelledby="careers"><div class="wrap">
  <h2 id="careers">Look up a job</h2>
  <p>What the work is like, what it pays and how people get in.</p>
  <div class="btns"><a class="btn gold" href="careers.html">Open the career library</a><a class="btn" href="careers.html#no-degree">Jobs without a four-year degree</a><a class="btn" href="majors.html">AI and 100 college majors</a></div>
  <details class="more-facts"><summary>More jobs, on My Next Move</summary>
  <p>Each link opens the U.S. Department of Labor\u2019s free career site.</p>
  <div class="facts-grid">{facts}</div></details>
</div></section>
</main>'''
