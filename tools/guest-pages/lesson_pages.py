"""One page for each lesson: lessons/<guest>.html. The Lessons page (lessons.py) still lists every lesson in one place and links here.

Everything comes from the lesson's own entry in tools/teach/lessons/q1.py to q4.py, so the page always matches the printed teacher pack.
A new lesson also needs a line in LESSON_TOPIC in search_text.py: the words a teacher would type to find it.
"""
import html
import clip_guide, lessons, search_text
import lib  # tools/teach/lessons/lib.py; lessons.py puts that folder on the path
from standards import BANK
e = html.escape
t = lambda s: e(lessons.text(s))

def title(L):
    return f"{search_text.LESSON_TOPIC[L['slug']]} lesson plan for high school{search_text.SUFFIX}"

def desc(L):
    about = lessons.text(L["sub"].removeprefix("A lesson on "))
    return f"Free lesson for grades 9 to 12 on {about}. Teacher pack, student worksheet and clips, in PDF and Word."

def files(g, up):
    li = ""
    for k, name in lessons.FILES:
        f = f'{up}teach/lessons/{g["slug"]}_{k}'; track = f'Lesson {e(g["name"])} {k}'; sr = f'<span class="sr-only">{name} </span>'
        li += f'<li><span>{name}</span> <a href="{f}.pdf" data-track="{track}|view">{sr}PDF</a> <a href="{f}.docx" download data-track="{track}|download">{sr}Word</a></li>'
    return f'<ul class="lesson-files">{li}</ul>'

def clip_list(L, ep):
    li = ""
    for i, ((a, z), (first, _)) in enumerate(zip(lib.TIMES[L["slug"]]["clips"], L["clips"]), 1):
        li += f'''<li><a href="{e(clip_guide.video(ep, a))}" data-track="Lesson clip: {e(L["g"]["name"])}|youtube">Play clip {i}<span class="sr-only"> on YouTube</span></a> <span>{clip_guide.clock(a)} to {clip_guide.clock(z)}, about {lib.length((a, z))}. Starts with \u201c{t(first).rstrip(".,")}\u2026\u201d</span></li>'''
    return f'<ol class="lp-clips">{li}</ol>'

def steps(L):
    plan = lib.plan_minutes(L)[1]
    do = [("Ask", t(L["opener"])), ("Play clip 1", "Students answer the Part 1 questions."), ("Work it out", f"Part 2 of the worksheet: {t(L['p2t'])}{'' if L['p2t'][-1] == '?' else '.'}"),
          ("Play clips 2 and 3", "Students fill in the Part 3 table."), ("Talk", "Choose one or two questions from the teacher pack."),
          ("Write", f"{t(L['p4'])} One paragraph."), ("Look ahead", f"Read how {e(L['short'])} got here.")]
    return '<ol class="lp-steps">' + "".join(f'<li><span class="min">{b - a} min</span><div><h3>{h}</h3><p>{d}</p></div></li>' for (a, b), (h, d) in zip(plan, do)) + "</ol>"

def standards(L):
    """The codes, grouped by set, as listed at the end of the teacher pack"""
    sets = {}
    for k in ["sl1", "sl3", "whst1"] + [k for k, _ in L["std"]] + ["asca"]:
        name, codes, short = BANK[k]; sets.setdefault(name, []).append(f"<strong>{e(codes)}</strong> {t(short)}" if codes else t(short))
    return '<dl class="lp-std">' + "".join(f"<dt>{e(n)}</dt>" + "".join(f"<dd>{x}</dd>" for x in xs) for n, xs in sets.items()) + "</dl>"

def body(g, gs, series, guest_href):
    up = "../"; L = lessons.LESSONS[g["slug"]]; q = g["q"]
    warn = f'<p class="before"><strong>Before you play it:</strong> {t(L["warn"])}</p>' if L.get("warn") else ""
    _, quote, ask, _ = L["talk"][0]; at = lib.TIMES[L["slug"]]["quotes"][0]
    need = f'<p class="alt-plan"><strong>You\u2019ll also need:</strong> {t(" ".join(L["need"]))}</p>' if L.get("need") else ""
    more = "".join(f'<li><a href="{x["slug"]}.html">{t(lessons.LESSONS[x["slug"]]["title"])}</a><span>{e(lessons.LESSONS[x["slug"]]["fits"])}</span></li>'
                   for x in gs if x["q"] == q and x is not g and x["slug"] in lessons.LESSONS)
    fam = f'<p class="note" id="family-note"><span aria-hidden="true">* </span>{e(series[1]["family"])}</p>' if g["family"] else ""
    return f'''<main id="main">
<div class="hero"><div class="wrap">
  <p class="eyebrow"><a href="{up}lessons.html" style="color:inherit">All lessons</a> \u00b7 {e(series[q]["title"])}</p>
  <h1>{t(L["title"])}</h1>
  <p class="lede">{t(L["sub"])}. For grades 9 to 12, in one 45 or 50-minute class.</p>
  <p class="lesson-fits lp-fits">{e(L["fits"])}</p>
  <p class="meta lp-who">With <a href="{up}{guest_href(g)}">{e(g["name"])}</a>{clip_guide._fn(g)}, {t(L.get("role") or g["role_short"])}</p>
  {warn}
</div></div>
<section aria-labelledby="get"><div class="wrap lp-two">
  <div><h2 id="big">The big question</h2><p>{t(L["big"])}</p>
    <h3 class="know">By the end, students can</h3><ul class="lp-can">{"".join(f"<li>{t(x)}</li>" for x in L["can"])}</ul></div>
  <div class="lp-get"><h2 id="get">Get the lesson</h2>{files(g, up)}
    <p class="fine">Free, with no account. The teacher pack has the answers and a scoring guide.</p></div>
</div></section>
<section class="band alt" aria-labelledby="clips"><div class="wrap">
  <h2 id="clips">The three clips</h2>{clip_list(L, g["episode"])}
  <p class="fine">Can\u2019t play video? The printed clips have every word.</p>
</div></section>
<section aria-labelledby="steps"><div class="wrap">
  <h2 id="steps">The class, in 50 minutes</h2>{steps(L)}
  <p class="fine">The teacher pack also has a 45-minute plan and a 20-minute version.</p>{need}
  <p class="alt-plan"><strong>This lesson is new.</strong> No class has tried it yet, so the timings are our best guess. Used it? <a href="{up}feedback.html">Tell us how it went</a>.</p>
</div></section>
<section class="band alt" aria-labelledby="talk"><div class="wrap">
  <h2 id="talk">A question to talk about</h2>
  <figure class="c-quote lp-quote"><blockquote><p>\u201c{t(quote).replace("\u201c", "\u2018").replace("\u201d", "\u2019")}\u201d</p></blockquote>
  <figcaption>{e(g["name"])}, at <a href="{e(clip_guide.video(g["episode"], at))}">{clip_guide.clock(at)}<span class="sr-only"> on YouTube</span></a></figcaption></figure>
  <p>{t(ask)}</p>
</div></section>
<section aria-labelledby="std"><div class="wrap">
  <h2 id="std">Standards</h2>{standards(L)}
  <p class="fine">The descriptions are short summaries in our words. The teacher pack shows where each one fits.</p>
</div></section>
<section class="band alt" aria-labelledby="more"><div class="wrap">
  <h2 id="more">More lessons in {e(series[q]["title"])}</h2><ul class="t-list">{more}</ul>
  <div class="btns"><a class="btn gold" href="{up}lessons.html">All {len(lessons.LESSONS)} lessons</a><a class="btn" href="{up}{guest_href(g)}">Hear the full interview</a></div>
  <p class="fine">You can copy or change this lesson, as long as it stays free and keeps our credit line (<a href="https://creativecommons.org/licenses/by-nc-sa/4.0/">CC BY-NC-SA 4.0</a>).</p>
  {fam}
</div></section>
</main>'''
