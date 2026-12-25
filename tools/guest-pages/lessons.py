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
            li += f'''<li class="clip lesson" id="{g["slug"]}">
      <div class="clip-text"><h3>{e(title)}</h3>
        <p class="clip-who"><a href="{guest_href(g)}">{e(g["name"])}</a>{clip_guide._fn(g)}</p>
        <p class="lesson-fits">{e(L["fits"])}</p>
        <p>{e(text(L["big"]))}</p>
        <p class="clip-q"><strong>What students write about</strong>{e(text(L["p4"]))}</p>{warn}</div>
      <ul class="lesson-files">{links}</ul>
    </li>'''
        blocks += f'''<section{' class="band alt"' if i % 2 else ""} aria-labelledby="q{q}"><div class="wrap">
  <h2 id="q{q}" class="clip-h"><span class="q-tile sm" aria-hidden="true">{q_icon(q, 22)}</span>{e(series[q]["title"])}</h2>
  <ul class="clips">{li}</ul>
</div></section>
'''
    nav = "".join(f'<a class="btn" href="#q{q}">{e(series[q]["short"])}</a>' for q in series)
    return f'''<main id="main">
<div class="hero"><div class="wrap">
  <p class="eyebrow">For teachers</p>
  <h1>Lessons</h1>
  <p class="lede">One full class for every Year 1 interview. Play three short clips, do an activity and write one paragraph. Free, with nothing to sign up for.</p>
  <nav class="qnav" aria-label="Jump to a series">{nav}</nav>
</div></div>
<section aria-labelledby="in"><div class="wrap">
  <h2 id="in">What you get</h2>
  <div class="ways">
    <div><h3>Teacher pack</h3><p>Plans for 50 and 45 minutes, discussion questions with a quote and its time, the answers, a scoring guide and standards.</p></div>
    <div><h3>Student worksheet</h3><p>Two sheets, printed on both sides: listening questions, an activity, a short argument and an extra page for early finishers.</p></div>
    <div><h3>Printed clips</h3><p>The words of all three clips, for a blocked video, an absent student or a substitute.</p></div>
  </div>
  <p class="alt-plan"><strong>These are new.</strong> No class has tried them yet, so the timings are our best guess. If you use one, <a href="feedback.html">tell us how it went</a>.</p>
</div></section>
{blocks}<section aria-labelledby="also"><div class="wrap">
  <h2 id="also">Need something shorter or longer?</h2>
  <p>The <a href="clip-guide.html">clip guide</a> takes ten minutes. An <a href="teach-this.html#kits">activity kit</a> covers a whole series with role cards and slides. The <a href="course.html">semester course</a> puts all 24 lessons in order. Copy the lessons or change them, as long as they stay free and keep our credit line (<a href="https://creativecommons.org/licenses/by-nc-sa/4.0/">CC BY-NC-SA 4.0</a>).</p>
  <p class="note" id="family-note"><span aria-hidden="true">* </span>{e(series[1]["family"])}</p>
  <div class="btns"><a class="btn" href="teach-this.html">Back to Teach This</a><a class="btn" href="feedback.html">Tell us how it went</a></div>
</div></section>
</main>'''
