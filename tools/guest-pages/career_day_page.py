"""The Career Day in a Box page (career-day.html). visitor_pages.py lists it.

The plan, clips, questions and jobs come from tools/teach/career_day/content.py, so the page always matches the printed kit.
The pictures come from tools/teach/career_day/pictures.py.
"""
import html, importlib.util, pathlib
import careers, clip_guide
from counselors import CAREER_DAY
from site_data import guests
e = lambda s: html.escape(s, quote=False)
HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("career_day_content", HERE.parent / "teach" / "career_day" / "content.py")
KIT = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(KIT)
F = "teach/career-day/"
NEED = ["A screen with sound for the whole group", "One phone, tablet or laptop at each of tables 1 to 4", "A passport and a pencil for each student", "A helper for every one or two tables, if you can"]
FIT = [("30 minutes", "Visit one table instead of three. Students take the rest of the job list home."),
       ("Library drop-in", "Skip the slides. Put out the signs and a stack of passports, and let teens visit in any order."),
       ("No video", "Use the printed clips. They have the same words to read."),
       ("Everyone", "Turn on captions. Leave wide paths between tables, or keep students seated and pass the signs around.")]
PICTURES = [("poster", "Career_Day_Poster.pdf", "Poster", "The poster, with blanks for your date, time and place"),
            ("table-sign", "Table_Signs.pdf", "Table signs", "The sign for the health table: a clip to scan, a question, and jobs to explore"),
            ("passport", "Student_Passport.pdf", "Student passport", "The student passport, with room for notes at three tables")]

def _who(t, G):
    g = G[t["slug"]]; dr = "Dr. " if g["short"].startswith("Dr.") else ""
    return dr + g["name"], g["episode"]

def _play(t, G):
    name, ep = _who(t, G)
    return f'<a href="{html.escape(clip_guide.video(ep, t["start"]))}" data-track="Clip: {html.escape(G[t["slug"]]["name"])}|youtube">Play the clip<span class="sr-only"> with {e(name)} on YouTube</span></a>, {clip_guide.clock(t["start"])} to {clip_guide.clock(t["stop"])}'

def table(t, G, J):
    jobs = ", ".join(f'<a href="{careers.href(J[s])}">{e(J[s]["name"].lower() if J[s]["name"][1:].islower() else J[s]["name"])}</a>' for s in t["jobs"])
    who = ""
    if t["slug"]: who = f'<p><a href="guests/{t["slug"]}.html">{e(_who(t, G)[0])}</a>, {e(t["job"][0].lower() + t["job"][1:])}</p><p>{e(t["about"])} {_play(t, G)}.</p>'
    else: who = "<p>No clip here. Every job on this table is open to people without a four-year degree.</p>"
    return f'<li><span class="m">Table {t["n"]}</span><h3>{e(t["name"])}</h3><div>{who}<p><strong>Talk about it:</strong> {e(t["ask"])}</p><p><strong>Jobs:</strong> {jobs}</p></div></li>'

def body(hero, plan):
    G = {g["slug"]: g for g in guests()}; J = {c["slug"]: c for c in careers.CAREERS}; T = KIT.TOGETHER
    assert all(J[s]["school"] == "none" for s in KIT.TABLES[4]["jobs"]) and sum(m for m, _, _ in KIT.PLAN) == 45
    pics = "".join(f'<li><a href="{F}{f}" data-track="Career Day {n}|view"><img src="img/career-day/{i}.webp" alt="{alt}" width="556" height="720" loading="lazy"/><span>{n} (PDF)</span></a></li>' for i, f, n, alt in PICTURES)
    kit = "".join(f"<dt>{t}</dt><dd>" + " \u00b7 ".join(f'<a href="{F}{f}" data-track="Career Day {t}|{"view" if f.endswith("pdf") else "download"}"{"" if f.endswith("pdf") else " download"}>{l}<span class="sr-only"> of the {t.lower()}</span></a>' for l, f in fs) + "</dd>" for t, fs in CAREER_DAY)
    return f'''<main id="main" class="v mint">
{hero("For counselors, teachers and librarians", "Career Day in a Box", "A free 45-minute career day for grades 9 to 12, with no speakers to book. Guests visit on video, and students move between five tables.", "tables")}
<section class="wide" aria-labelledby="get">
  <h2 id="get">Get the kit</h2>
  <p>Everything to print and show, in one download. No account needed.</p>
  <div class="btns"><a class="btn ink" href="{F}Career_Day_in_a_Box.zip" download data-track="Career Day Kit|download">Download the whole kit (ZIP)</a><a class="btn" href="{F}Organizer_Guide.pdf" data-track="Career Day Organizer Guide|view">Organizer guide (PDF)</a></div>
  <ul class="cd-pics">{pics}</ul>
  <h3>Or take one piece</h3>
  <dl class="know-list v-know">{kit}</dl>
</section>
<section class="wide" aria-labelledby="plan">
  <h2 id="plan">The plan: 45 minutes</h2>
  {plan([(m, t, f"<p>{e(d)}</p>") for m, t, d in KIT.PLAN])}
</section>
<section class="wide tint" aria-labelledby="together">
  <h2 id="together">The clip everyone watches</h2>
  <p><a href="guests/{T["slug"]}.html">Jennifer Leonard</a>{e(T["who"].removeprefix("Jennifer Leonard"))} {_play(T, G)}. Please stop it there.</p>
  <p><strong>Listen for:</strong> {e(T["listen"])}</p>
  <p><strong>Then ask:</strong> {e(T["ask"])}</p>
</section>
<section class="wide" aria-labelledby="tables">
  <h2 id="tables">The five tables</h2>
  <p>Students visit three. At each one they play the clip, talk about one question and fill in a stop in their passport.</p>
  <ol class="v-plan">{"".join(table(t, G, J) for t in KIT.TABLES)}</ol>
  <p><strong>Know first:</strong> the clip at table 2 talks about unfair treatment by race, gender and disability.</p>
</section>
<section aria-labelledby="need">
  <h2 id="need">What you\u2019ll need</h2>
  <ul class="v-list">{"".join(f"<li>{x}</li>" for x in NEED)}</ul>
  <p class="v-note">Open each clip before students arrive, so any YouTube ad has played. The organizer guide has a full checklist.</p>
</section>
<section aria-labelledby="fit">
  <h2 id="fit">Make it fit</h2>
  <dl class="cd-fit">{"".join(f"<dt>{a}</dt><dd>{b}</dd>" for a, b in FIT)}</dl>
</section>
<section class="wide" aria-labelledby="after">
  <h2 id="after">Good to know</h2>
  <p>This kit is new, and no school or library has tried it yet, so the times are our best guess. <a href="feedback.html">Tell us how it goes</a>.</p>
  <p>It supports four <a href="counselors.html#standards">ASCA student standards</a>. You can copy or change it, as long as it stays free and keeps our credit line (<a href="https://creativecommons.org/licenses/by-nc-sa/4.0/">CC BY-NC-SA 4.0</a>).</p>
  <p>Shorter on time? See the <a href="counselors.html#group">25-minute group lesson</a> and the <a href="games.html">one-minute career games</a>.</p>
</section>
</div></main>'''
