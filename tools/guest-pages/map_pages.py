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
<section class="wide tint" aria-labelledby="yours"><h2 id="yours">Now yours</h2>
  <p>You have stops already. <a href="my-map.html">Make your own map</a> and print it.</p></section>
</div></main>'''

# ---------- Students: make your own map ----------
LABELS = [("", "No label"), ("Spark", "Spark: an early interest"), ("Fork", "Fork: a choice"), ("Turn", "Turn: a new direction"), ("Leap", "Leap: a big step")]
STUCK = [("Spark", "What could you talk about for an hour?"), ("Fork", "When did you pick one thing over another?"), ("Turn", "What did you stop doing, and what did you do instead?"), ("Leap", "What did you try before you felt ready?")]
EX = [("Took apart my grandpa\u2019s radio", "Spark", "I wanted to know where the voices came from."), ("Joined stage crew", "Turn", "I signed up for acting and liked the lights more."), ("Took physics", "", "The unit on circuits went fast for me.")]
MAX = 6

def my_map_page():
    def stop(i):
        what, label, why = EX[i] if i < len(EX) else ("Something you did", "", "Why it mattered")
        opt = "".join(f'<option value="{v}">{e(t)}</option>' for v, t in LABELS)
        return f'''<fieldset class="mm-stop" data-i="{i}"{"" if i < 3 else " hidden"}><legend>Stop {i + 1}</legend>
        <div><label class="v-f" for="mm-w{i}">What happened?</label><input type="text" id="mm-w{i}" maxlength="48" autocomplete="off" placeholder="{e(what)}"/></div>
        <div><label class="v-f" for="mm-y{i}">Why does it matter to you?</label><input type="text" id="mm-y{i}" maxlength="90" autocomplete="off" placeholder="{e(why)}"/></div>
        <div><label class="v-f" for="mm-l{i}">Label</label><select id="mm-l{i}">{opt}</select></div></fieldset>'''
    shown = "".join(f'<li><strong>{e(a)}</strong>{f" <b>{b}</b>" if b else ""}<span>{e(c)}</span></li>' for a, b, c in EX)
    return f'''<main id="main" class="v mint">
{top("For students", "Make your own map", "You already have a path. Put a few stops on it, then print it.")}
<section class="wide" aria-labelledby="make">
  <h2 id="make">Your stops so far</h2>
  <p>Classes, jobs, clubs, helping at home and small moments all count. Nothing you type is sent, saved or counted, so print it before you close the page.</p>
  <div class="v-mail plain" id="mm">
    <form id="mm-form" hidden>
      <div><label class="v-f" for="mm-name">Your first name</label><input type="text" id="mm-name" maxlength="24" autocomplete="off" placeholder="Sam"/></div>
      {"".join(stop(i) for i in range(MAX))}
      <div class="mm-more"><button type="button" class="btn" id="mm-add">Add a stop</button><button type="button" class="btn" id="mm-less">Take one off</button></div>
      <div><label class="v-f" for="mm-next">What might you try next?</label><input type="text" id="mm-next" maxlength="70" autocomplete="off" placeholder="Ask to help wire the spring show"/></div>
    </form>
    <div>
      <div class="mm-card" id="mm-card" role="group" aria-label="Your map">
        <p class="mm-top">Path Finder</p><p class="mm-name" id="mm-who">Sam\u2019s map</p>
        <ol class="v-turns" id="mm-list">{shown}</ol>
        <p class="mm-next"><span>Next, maybe</span><strong id="mm-then">Ask to help wire the spring show</strong></p>
        <p class="mm-foot">pathsofcuriosity.com/my-map</p>
      </div>
      <div class="v-copy" id="mm-row" hidden><button type="button" class="btn ink" id="mm-print">Print my map</button><p id="mm-said" role="status"></p></div>
    </div>
  </div>
</section>
<section aria-labelledby="stuck"><h2 id="stuck">Stuck? Start here</h2>
  <ul class="v-list">{"".join(f"<li><strong>{a}:</strong> {e(b)}</li>" for a, b in STUCK)}</ul></section>
<section class="tint" aria-labelledby="look"><h2 id="look">See how theirs began</h2>
  <p>Our guests\u2019 maps include college radio, lab jobs that weren\u2019t fun and a school project left unfinished. <a href="guest-maps.html">Look at their maps</a>.</p>
  {said("shohini-ghose", "Your career is not going to be a one-track career. It\u2019s going to have lots of unexpected turns.", "[Dr. Shohini Ghose], quantum physicist")}
  <p class="v-print"><a href="teach/visitors/My_Map_low-ink.pdf" data-track="My Map|view">Print a blank map (PDF)</a></p></section>
</div></main>'''

def my_map_print():
    row = '<li><span class="ln full"></span><span class="ln full"></span><p class="tg">Spark &nbsp; Fork &nbsp; Turn &nbsp; Leap</p></li>'
    return f'''<style>.mp{{list-style:none;padding:0;margin-top:4pt}}.mp li{{position:relative;padding:0 0 7pt 30pt;margin:0}}.mp li::before{{content:"";position:absolute;left:3pt;top:8pt;width:13pt;height:13pt;border:1.5pt solid #000;border-radius:50%}}.mp li:not(:last-child)::after{{content:"";position:absolute;left:10pt;top:25pt;bottom:-6pt;border-left:2pt dotted #000}}.mp .ln{{display:block;height:23pt}}.tg{{font-size:11pt;margin-top:3pt}}</style>
<h1>My map</h1>
<p class="sub">Classes, jobs, clubs, helping at home and small moments all count.</p>
<p>Name: <span class="ln"></span></p>
<p style="margin-top:6pt">For each stop, write <strong>what happened</strong>, then <strong>why it matters to you</strong>. Circle a label if one fits.</p>
<ol class="mp">{row * 5}</ol>
<p><strong>Next, I might try:</strong></p><p><span class="ln full"></span></p>
<h2>Stuck? Start here</h2>
<ul>{"".join(f"<li><strong>{a}:</strong> {e(b)}</li>" for a, b in STUCK)}</ul>'''
