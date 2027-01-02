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
    if t["slug"]: who = f'<p><a href="guests/{t["slug"]}.html">{e(_who(t, G)[0])}</a>, {e(t["job"] if t["job"][1].isupper() else t["job"][0].lower() + t["job"][1:])}</p><p>{e(t["about"])} {_play(t, G)}.</p>'
    else: who = "<p>No clip here. Every job on this table is open to people without a four-year degree.</p>"
    return f'<li><span class="m">Table {t["n"]}</span><h3>{e(t["name"])}</h3><div>{who}<p><strong>Talk about it:</strong> {e(t["ask"])}</p><p><strong>Jobs:</strong> {jobs}</p></div></li>'

def day(k, D, G, J):
    """One ready-made day: who visits, the downloads, and the clips and tables in a fold-out"""
    T, pre, n = D["together"], D["pre"], "Career Day" if k == 1 else f"Career Day {k}"
    names = [_who(t, G)[0] for t in [T, *D["tables"]] if t["slug"]]
    assert all(J[s]["school"] == "none" for s in D["tables"][4]["jobs"])
    kit = "".join(f"<dt>{t}</dt><dd>" + " \u00b7 ".join(f'<a href="{F}{pre}{f}" data-track="{n} {t}|{"view" if f.endswith("pdf") else "download"}"{"" if f.endswith("pdf") else " download"}>{l}<span class="sr-only"> of the day {k} {t.lower()}</span></a>' for l, f in fs) + "</dd>" for t, fs in CAREER_DAY)
    know = f'<p><strong>Know first:</strong> {e(D["know"])}</p>' if D["know"] else ""
    return f'''<section class="wide" aria-labelledby="day-{k}">
  <h2 id="day-{k}">Day {k}</h2>
  <p>With {e(", ".join(names[:-1]))} and {e(names[-1])}.</p>
  <div class="btns"><a class="btn ink" href="{F}{D["zip"]}.zip" download data-track="{n} Kit|download">Download the day {k} kit (ZIP)</a><a class="btn" href="{F}{pre}Organizer_Guide.pdf" data-track="{n} Organizer Guide|view">Organizer guide (PDF)<span class="sr-only">, day {k}</span></a></div>
  <details class="cd-more"><summary>See the clips and the five tables<span class="sr-only"> for day {k}</span></summary>
  <ol class="v-plan"><li><span class="m">Everyone</span><h3>{e(T["title"])}</h3><div><p>{e(T["who"])} {_play(T, G)}. Please stop it there.</p><p><strong>Listen for:</strong> {e(T["listen"])}</p><p><strong>Talk about it:</strong> {e(T["ask"])}</p></div></li>{"".join(table(t, G, J) for t in D["tables"])}</ol>{know}</details>
  <details class="cd-more"><summary>Take one piece<span class="sr-only"> of the day {k} kit</span></summary><dl class="know-list v-know">{kit}</dl></details>
</section>'''

def every(G):
    """A sign for each guest, under the four headings"""
    out = ""; first = {t["slug"]: t for t in KIT.TABLES if t["slug"]}
    for q, field in KIT.FIELDS.items():
        li = ""
        for s, g in G.items():
            t = KIT.SIGNS.get(s) or first.get(s)
            if g["q"] != q or not t: continue
            fn = '<a href="year-1.html#family-note" aria-label="Family member, see note">*</a>' if g["family"] else ""
            know = f'<span class="cd-know">Know first: {e(t["know"])}.</span>' if t.get("know") else "" if s != "clarence-okoh" else '<span class="cd-know">Know first: talks about unfair treatment by race, gender and disability.</span>'
            li += f'<li><a href="{F}signs/{s}.pdf" data-track="Career Day Sign {html.escape(g["name"])}|view">{e(_who(t, G)[0])}<span class="sr-only"> table sign, PDF</span></a>{fn}<span>{e(t["title"])}</span>{know}</li>'
        out += f'<div><h3>{field}</h3><ul>{li}</ul></div>'
    return out

def body(hero, plan):
    G = {g["slug"]: g for g in guests()}; J = {c["slug"]: c for c in careers.CAREERS}
    assert sum(m for m, _, _ in KIT.PLAN) == 45
    pics = "".join(f'<li><a href="{F}{f}" data-track="Career Day {n}|view"><img src="img/career-day/{i}.webp" alt="{alt}" width="556" height="720" loading="lazy"/><span>{n} (PDF)</span></a></li>' for i, f, n, alt in PICTURES)
    return f'''<main id="main" class="v mint">
{hero("For counselors, teachers and librarians", "Career Day in a Box", "A free 45-minute career day for grades 9 to 12, with no speakers to book. Guests visit on video, and students move between five tables.", "tables")}
<section class="wide" aria-labelledby="get">
  <h2 id="get">Two ready-made days</h2>
  <p>Each kit has slides, a poster, table signs, a student passport, printed clips and emails to families. Ran <a href="#day-1">day 1</a> already? Every guest in <a href="#day-2">day 2</a> is new. You can also <a href="#swap">swap in any of our {len(KIT.SIGNS) + 4} guests</a>.</p>
  <ul class="cd-pics">{pics}</ul>
  <p>Free, with no account. The poster and signs are light on ink, and they come in black and white too.</p>
</section>
{"".join(day(k, D, G, J) for k, D in KIT.DAYS.items())}
<section class="wide tint" aria-labelledby="swap">
  <h2 id="swap">Swap in any guest</h2>
  <p>Print a guest\u2019s sign and put it on any table. Each one has a clip to scan, a question, jobs to explore, and the words of the clip on the next page.</p>
  <div class="cd-all">{every(G)}</div>
  <p>Or print <a href="{F}Every_Guest_Signs.pdf" data-track="Career Day Every Sign|view">every sign (PDF)</a>, also in <a href="{F}Every_Guest_Signs_low-ink.pdf" data-track="Career Day Every Sign|view">black and white<span class="sr-only"> (PDF)</span></a>.</p>
</section>
<section class="wide" aria-labelledby="plan">
  <h2 id="plan">The plan: 45 minutes</h2>
  {plan([(m, t, f"<p>{e(d)}</p>") for m, t, d in KIT.PLAN])}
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
  <p>These kits are new, and no school or library has tried them yet, so the times are our best guess. <a href="feedback.html">Tell us how it goes</a>.</p>
  <p>They support four <a href="counselors.html#standards">ASCA student standards</a>. You can copy or change them, as long as they stay free and keep our credit line (<a href="https://creativecommons.org/licenses/by-nc-sa/4.0/">CC BY-NC-SA 4.0</a>).</p>
  <p>Shorter on time? See the <a href="counselors.html#group">25-minute group lesson</a> and the <a href="games.html">one-minute career games</a>.</p>
</section>
</div></main>'''
