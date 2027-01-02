"""The Lessons page (lessons.html): one full-class lesson for each Year 1 interview.

The lessons are written in tools/teach/lessons/q1.py to q4.py and built into teach/lessons/ by build.py there.
"""
import html, pathlib, sys
import clip_guide
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "teach" / "lessons"))
import q1, q2, q3, q4
e = html.escape
LESSONS = {L["slug"]: L for m in (q1, q2, q3, q4) for L in m.LESSONS}
FILES = [("teacher-pack", "Teacher pack"), ("student-worksheet", "Student worksheet"), ("clip-transcript", "Printed clips")]

# "What do you teach?" buttons, and the subjects in each lesson\u2019s "fits" line that belong to each. Teach This links here too (lessons.html#for-statistics).
SUBJECTS = [("statistics", "Statistics and math", "statistics, math, research methods"), ("computer-science", "Computer science", "computer science"),
            ("civics", "Civics and law", "civics, government, law"), ("history", "History", "u.s. history, world history"),
            ("economics", "Economics and money", "economics, personal finance"), ("english", "English and media", "english, media literacy"),
            ("psychology", "Psychology and sociology", "psychology, sociology, global studies, education"), ("biology", "Biology and health", "biology, health science"),
            ("physics", "Physics and space", "physics, physical science, astronomy, earth and space science"), ("chemistry", "Chemistry", "chemistry"),
            ("environment", "Environmental science", "environmental science"), ("arts", "Art and philosophy", "art and design, philosophy"),
            ("advisory", "Advisory and careers", "advisory, career readiness")]
def subjects_of(L):
    """The button ids a lesson belongs to. Stops the build if a lesson names a subject no button covers."""
    out = []
    for x in (x.strip().lower() for x in L["fits"].split(",")):
        k = next((k for k, _, words in SUBJECTS if x in words.split(", ")), None)
        if not k: sys.exit(f"lessons.py: add the subject \u201c{x}\u201d to SUBJECTS")
        if k not in out: out.append(k)
    return out
def for_subject(k): return [s for s, L in LESSONS.items() if k in subjects_of(L)]

def href(slug): return f"lessons/{slug}.html"

def text(s):
    """Straight quotes in the lesson files become curly ones, and **bold** marks go away."""
    out, open_ = "", True
    for ch in s.replace("**", "").replace("'", "\u2019"):
        if ch == '"': ch = "\u201c" if open_ else "\u201d"; open_ = not open_
        out += ch
    return out

def body(series, gs, q_icon, guest_href):
    missing = {g["slug"] for g in gs} ^ set(LESSONS)
    if missing: print("lessons.py: guests and lessons don\u2019t match:", ", ".join(sorted(missing)))
    blocks = ""
    for i, q in enumerate(series):
        li = ""
        for g in (g for g in gs if g["q"] == q and g["slug"] in LESSONS):
            L = LESSONS[g["slug"]]; title = text(L["title"])
            links = ""
            for k, name in FILES:
                f = f'teach/lessons/{g["slug"]}_{k}'; sr = f'<span class="sr-only"> for {e(title)}</span>'
                links += f'<li><span>{name}</span> <a href="{f}.pdf" data-track="Lesson {e(g["name"])} {k}|view"><span class="sr-only">{name} </span>PDF{sr}</a> <a href="{f}.docx" download data-track="Lesson {e(g["name"])} {k}|download"><span class="sr-only">{name} </span>Word{sr}</a></li>'
            warn = f'<p class="clip-heads"><strong>Before you play it:</strong> {e(text(L["warn"]))}</p>' if L.get("warn") else ""
            li += f'''<li class="clip lesson" id="{g["slug"]}" data-s="{" ".join(subjects_of(L))}">
      <div class="clip-text"><h3><a href="{href(g["slug"])}">{e(title)}</a></h3>
        <p class="clip-who"><a href="{guest_href(g)}">{e(g["name"])}</a>{clip_guide._fn(g)}</p>
        <p class="lesson-fits">{e(L["fits"])}</p>
        <p>{e(text(L["big"]))}</p>{warn}</div>
      <ul class="lesson-files">{links}</ul>
    </li>'''
        blocks += f'''<section{' class="band alt"' if i % 2 else ""} aria-labelledby="q{q}"><div class="wrap" data-fold="{li.count('<li class="clip lesson"')} lessons">
  <h2 id="q{q}" class="clip-h"><span class="q-tile sm" aria-hidden="true">{q_icon(q, 22)}</span>{e(series[q]["title"])}</h2>
  <ul class="clips">{li}</ul>
</div></section>
'''
    nav = "".join(f'<a class="btn" href="#q{q}">{e(series[q]["short"])}</a>' for q in series)
    pick = "".join(f'<button type="button" class="btn" data-s="{k}" aria-pressed="false">{e(n)} <span class="pick-n">{len(for_subject(k))}<span class="sr-only"> lesson{"s" * (len(for_subject(k)) > 1)}</span></span></button>' for k, n, _ in SUBJECTS)
    return f'''<main id="main">
<div class="hero"><div class="wrap">
  <p class="eyebrow">For teachers</p>
  <h1>AI and career lesson plans</h1>
  <p class="lede">{len(LESSONS)} free lessons for high school, one for every Year 1 interview. Play three short clips, do an activity and write one paragraph.</p>
  <nav class="qnav" aria-label="Jump to a series">{nav}</nav>
</div></div>
<section class="subj-sec" id="subjects" aria-labelledby="teach" hidden><div class="wrap">
  <h2 id="teach">What do you teach?</h2>
  <div class="subj-pick" role="group" aria-labelledby="teach">{pick}</div>
  <div class="pick-on" hidden><p role="status"></p><button type="button" class="btn">Show every lesson</button></div>
</div></section>
<section aria-labelledby="in" class="pick-off"><div class="wrap">
  <h2 id="in">What you get</h2>
  <div class="ways">
    <div><h3>Teacher pack</h3><p>A 45 or 50-minute plan, discussion questions, answers, a scoring guide and standards.</p></div>
    <div><h3>Student worksheet</h3><p>Listening questions, an activity, a short argument and a page for early finishers. Prints on two sheets.</p></div>
    <div><h3>Printed clips</h3><p>The words of all three clips, in case the video is blocked or a student is absent.</p></div>
  </div>
  <p class="alt-plan"><strong>These are new.</strong> No class has tried them yet, so the timings are our best guess. Used one? <a href="feedback.html">Tell us how it went</a>.</p>
</div></section>
{blocks}<section aria-labelledby="also"><div class="wrap">
  <h2 id="also">Need something shorter or longer?</h2>
  <p><a href="find.html">Find something to use</a> lists every clip, activity, lesson and handout in one place. The <a href="clip-guide.html">clip guide</a> takes ten minutes. An <a href="teach-this.html#kits">activity kit</a> covers a whole series. You can copy or change the lessons, as long as they stay free and keep our credit line (<a href="https://creativecommons.org/licenses/by-nc-sa/4.0/">CC BY-NC-SA 4.0</a>).</p>
  <p class="note" id="family-note"><span aria-hidden="true">* </span>{e(series[1]["family"])}</p>
  <div class="btns"><a class="btn" href="teach-this.html">Back to Teach This</a><a class="btn" href="feedback.html">Tell us how it went</a></div>
</div></section>
</main>'''
