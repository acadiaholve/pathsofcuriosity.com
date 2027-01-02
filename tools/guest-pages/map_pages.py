"""Two pages about the guests' maps: guest-maps.html (all of them, with filters) and my-map.html (a student makes their own).

Stops come from paths.py. NEW GUEST: add their first field to FIRST and, where true, their name to WAYS.
Facts only from paths.py, the transcript or an official bio. A guest whose college major we can't confirm stays out of FIRST.
The build names anyone left out of FIRST. visitor_pages.py lists both pages; looks are in css/visitors.css, scripts in js/guest-maps.js and js/my-map.js.
"""
import html, pathlib, re
import site_data
from paths import P
from guest_quotes import said
e = html.escape
ROOT = pathlib.Path(__file__).resolve().parents[2]

FIELDS = [("health", "Biology and health"), ("eng", "Engineering and computing"), ("sci", "Science and math"), ("hum", "Business and liberal arts")]
FIRST = {
    "christopher-longhurst": "health", "julia-adler-milstein": "health", "erin-holve": "health",
    "gabriel-wardi": "eng", "natalie-pageler": "eng", "mayank-goel": "eng", "ramesh-srinivasan": "eng", "brian-oshea": "eng", "noah-kurinsky": "eng",
    "jathan-sadowski": "sci", "kentaro-toyama": "sci", "daniel-whiteson": "sci", "artemis-spyrou": "sci", "michael-zevin": "sci", "shohini-ghose": "sci",
    "nathan-wessler": "hum", "jennifer-leonard": "hum", "alex-rosenblat": "hum", "berkeley-dietvorst": "hum"}
UNSURE = {"veena-dubal", "maura-grossman", "clarence-okoh", "syon-bhanot", "aaron-klein"}  # college major not confirmed
has = lambda g, pat: any(re.search(pat, s[2]) for s in P[g]["stops"] if s[0] == "studied")
SWITCHED = {"jathan-sadowski", "brian-oshea", "berkeley-dietvorst"}
WORKED = {"julia-adler-milstein", "nathan-wessler", "veena-dubal", "maura-grossman", "ramesh-srinivasan", "clarence-okoh", "syon-bhanot", "michael-zevin", "natalie-pageler"}
WAYS = [("switch", "Switched majors", lambda g: g in SWITCHED), ("work", "Worked, then went back to school", lambda g: g in WORKED),
        ("md", "Medical school", lambda g: has(g, r"\bMD\b")), ("law", "Law school", lambda g: has(g, r"\bJD\b")), ("phd", "Earned a PhD", lambda g: has(g, r"\bPhD\b") or g == "alex-rosenblat")]

PATH_ART = '<svg viewBox="0 0 250 150" width="250" height="150" aria-hidden="true"><path d="M24 128c52 6 30-50 76-48s26 46 66 34 8-64 50-82" fill="none" stroke="#0f38a0" stroke-width="5" stroke-dasharray="1 12" stroke-linecap="round"/><circle cx="24" cy="128" r="14" fill="#139a83"/><circle cx="100" cy="80" r="14" fill="#f2c14e"/><circle cx="166" cy="114" r="14" fill="#2f62d9"/><path d="M216 50V6" stroke="#0a1140" stroke-width="6" stroke-linecap="round"/><path d="M216 6h28l-8 10 8 10h-28z" fill="#d8453a"/></svg>'

def top(eyebrow, h1, lede):
    return f'''<div class="hero"><div class="wrap"><div class="txt">
  <p class="eyebrow">{eyebrow}</p>
  <h1>{h1}</h1>
  <p class="lede">{lede}</p>
</div>{PATH_ART}</div></div>
<div class="wrap v-grid">'''

def _guests(): return [g for g in site_data.guests() if g["slug"] in P and (ROOT / f"guests/{g['slug']}.html").exists()]

def maps_page():
    gs = _guests(); left = {g["slug"] for g in gs} - set(FIRST) - UNSURE
    if left: print(f"map_pages.py: add a first field, or UNSURE, for: {', '.join(sorted(left))}")
    bold = lambda s: s.replace("**", "")
    def one(g):
        s = g["slug"]; ways = " ".join(k for k, _, f in WAYS if f(s))
        star = '<a class="fn" href="#family-note" aria-label="Family member, see note below">*</a>' if g["family"] else ""
        li = "".join(f'<li><span>{e(bold(h))}</span>{f" <b>{t}</b>" if t and k != "today" else ""}</li>' for k, t, h, _ in P[s]["stops"])
        return f'<li data-first="{FIRST.get(s, "")}" data-ways="{ways}"><h3><a href="guests/{s}.html#pf">{e(g["name"])}</a>{star}</h3><ol class="v-turns">{li}</ol></li>'
    def row(name, label, items):
        b = "".join(f'<button type="button" class="btn" data-k="{k}" aria-pressed="{"true" if not k else "false"}">{e(t)}</button>' for k, t in [("", "Any")] + items)
        return f'<div class="gm-row" role="group" aria-labelledby="gm-{name}" data-row="{name}"><p id="gm-{name}"><strong>{label}</strong></p><div class="gm-b">{b}</div></div>'
    return f'''<main id="main" class="v">
{top("For students", "Every guest\u2019s map", "No two are the same. Find one that starts where you are.")}
<section class="wide" aria-labelledby="all">
  <h2 id="all">{len(gs)} paths, from college to today</h2>
  <div id="gm-filters" hidden>{row("first", "Started in", FIELDS)}{row("ways", "Along the way", [(k, t) for k, t, _ in WAYS])}
  <p id="gm-said" role="status"></p></div>
  <ul class="gm" id="gm">{"".join(one(g) for g in gs)}</ul>
  <p class="v-note">We only sort a guest by college major when we could confirm it. Spark is an early interest, Fork is a choice, Turn is a new direction and Leap is a big step.</p>
  <p class="v-note" id="family-note"><span aria-hidden="true">* </span>Erin Holve and Christopher Longhurst are our aunt and uncle. Every other guest came through outreach.</p>
</section>
<!--yours-->
</div></main>'''
