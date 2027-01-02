import light_view
"""Build guest pages, Path Finders, series pages, All episodes and Guest Bookshelf into the site repo.

Usage: python3 -I build_site.py /path/to/repo
Then render the Path Finder PDFs with render_pdfs.js.
"""
import datetime, html, json, pathlib, re, sys, urllib.parse
import qrcode, qrcode.image.svg
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from search_text import SUFFIX
from site_data import SERIES, YEAR, NEXT, NEXT_YEAR, episodes, next_episodes, guests, next_guests, released_next_guests
from quarter_icons import icon as q_icon
import lesson_pages, paths, quote_times, site_data, search_text, teach_this, link_previews, start_here, clip_guide, transcripts, families, counselors, careers, topic_finder, lessons, career_quiz, majors, started
import explore, games, visitor_pages, guest_pick
from listening_notes import BEFORE
from press_quotes import QUOTES
from bookshelf import bookshelf_page, pub_link

OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
SITE = "https://pathsofcuriosity.com"
e = html.escape
# ?v= is a hash of each file's content, so any change makes browsers fetch the new file right away
# (and two updates on the same day never share a version)
import hashlib
def ver(rel):
    try: return hashlib.sha1((OUT / rel).read_bytes()).hexdigest()[:10]
    except FileNotFoundError: return "0"
LICENSE = "\u00a9 2026 Paths of Curiosity in an AI World \u00b7 Created by Acadia &amp; Alora Holve \u00b7 CC BY-NC-SA 4.0"
# On web pages js/site.js keeps the year current; printed cards keep the year they were made.
FOOT_LICENSE = LICENSE.replace("2026", "<span data-year>2026</span>", 1)
WC = "https://search.worldcat.org/search?q="

ICONS = {
    "spark": '<path d="M12 2.5l2.2 7.3 7.3 2.2-7.3 2.2L12 21.5l-2.2-7.3L2.5 12l7.3-2.2z"/>',
    "fork": '<path d="M12 22v-9M12 13L5 4M12 13l7-9M5 4v4M5 4h4M19 4v4M19 4h-4"/>',
    "detour": '<path d="M5 21V11a6 6 0 0 1 12 0v6M13 13.5l4 4 4-4"/>',
    "leap": '<path d="M4 20L20 4M9 4h11v11"/>',
    "today": '<path d="M12 22s7-6.6 7-12a7 7 0 0 0-14 0c0 5.4 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/>',
}
def icon(k):
    return f'<svg class="ic" width="22" height="22" viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{ICONS[k]}</svg>'

# Path Finder stop markers: cap = studied, briefcase = job, spark = a moment, flag = today
PF_ICONS = {
    "studied": '<path d="M2 9.5L12 5l10 4.5L12 14z"/><path d="M6.5 11.5v4.5c3 2.2 8 2.2 11 0v-4.5"/>',
    "job": '<rect x="3" y="7.5" width="18" height="12.5" rx="2"/><path d="M8.5 7.5V5.5a1.5 1.5 0 0 1 1.5-1.5h4a1.5 1.5 0 0 1 1.5 1.5v2"/>',
    "moment": ICONS["spark"],
    "today": '<path d="M5 21V4"/><path d="M5 4h11l-2.5 4L16 12H5"/>',
}
PF_KIND = {"studied": "Studied", "job": "Worked", "moment": "Moment", "today": "Today"}
def watch(g, quote, a=" \u00b7 ", b=""):
    """A link to the moment of the guest's video where they say this. These quotes are lightly edited, so the match is a close one."""
    if not transcripts.has(g): return ""  # a new guest gets these links once the transcript is up
    at = quote_times.link(g["slug"], quote, edited=True)
    return f'{a}<a href="{at[0]}">Watch this moment<span class="sr-only"> on YouTube, at</span> ({at[1]})</a>{b}' if at else ""

def hear_stop(g, headline):
    """On a map: a link to the moment the guest talks about this stop (MOMENTS in paths.py)"""
    words = paths.MOMENTS.get((g["slug"], headline))
    if not words: return ""
    url, at = quote_times.link(g["slug"], words)
    return f'<a class="pf-hear" href="{url}"><span aria-hidden="true">\u25b6</span> Hear this part<span class="sr-only"> ({e(headline)}) on YouTube, at</span> ({at})</a>'

# The small labels on a Path Finder, explained once above each map on the guest pages
PF_KEY = [("Spark", "is an early interest"), ("Fork", "is a choice between paths"), ("Turn", "is a new direction"), ("Leap", "is a big step")]
def pf_icon(k):
    return f'<svg class="ic" width="13" height="13" viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">{PF_ICONS[k]}</svg>'

def rich(s):
    """Escape text and turn **bold** into <strong> (bold highlights on Path Finder lines)."""
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", e(s))

def plain(s): return s.replace("**", "")

def qr_svg(url):
    s = qrcode.make(url, image_factory=qrcode.image.svg.SvgPathImage, box_size=10, border=2).to_string(encoding="unicode")
    return s[s.find("<svg"):]

# 2026 names carry no year (they are already printed and tracked); later years start with y2, y3...
def y(g): return "" if g["year"] == YEAR else f"y{g['year'] - 2025}"
def pf_stem(g): return f"{y(g)}q{g['q']}-{g['ep']:02d}-{g['slug']}"
# num() is the internal tracking name (keep it so Sheet history doesn't split); label() is what people read.
def num(g): return f"{y(g).upper()} Q{g['q']} #{g['ep']}".strip()
def label(g): return f"Year {g['year'] - 2025} \u00b7 Q{g['q']} \u00b7 Episode {g['ep']}"
def series_href(q, up=""): return f"{up}series/{YEAR}-q{q}.html"
def series_of(g): return SERIES[g["q"]] if g["year"] == YEAR else NEXT
def guest_series_href(g, up=""): return series_href(g["q"], up) if g["year"] == YEAR else next_href(up)
def guest_href(g, up=""): return f"{up}guests/{g['slug']}.html"
def link_for(item):
    return item.get("url") or WC + urllib.parse.quote_plus(item["q"])

# ---------- Path Finder card (4x6, front + back) ----------
CARD_CSS = r'''@page { size: 4in 6in; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body { background: #555; }
body { font-family: 'DM Sans', Arial, sans-serif; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.card { width: 4in; height: 6in; padding: 0.26in 0.28in 0.22in; position: relative; overflow: hidden; display: flex; flex-direction: column; margin: 16px auto; break-after: page; }
.color .card { background: #081e6a; color: #f2f5fc; }
.lowink .card { background: #fff; color: #000; }
.top { display: flex; justify-content: space-between; align-items: center; font-size: 12pt; font-weight: 700; }
.num { font-size: 9pt; font-weight: 400; }
.color .num { color: #c6cfe6; }
.color .brand span { color: #e8b84b; }
h1 { font-family: 'Playfair Display', Georgia, serif; font-weight: 900; font-size: 25pt; line-height: 1.05; margin-top: 0.12in; }
h1.long { font-size: 22pt; }
.role { font-size: 12pt; line-height: 1.25; margin-top: 3pt; }
.color .role { color: #c6cfe6; }
.jobs { margin-top: 0.1in; border-top: 0.75pt solid currentColor; border-bottom: 0.75pt solid currentColor; padding: 4pt 0 5pt; }
.color .jobs { border-color: rgba(232,240,250,.35); }
.jobs p { font-size: 12pt; line-height: 1.3; font-weight: 700; }
.jobs .ar { font-weight: 400; padding: 0 2pt; }
.color .jobs .ar { color: #e8b84b; }
.sub { font-size: 12pt; font-style: italic; margin-top: 0.08in; }
.color .sub { color: #e8b84b; }
.lbl { font-size: 9.5pt; font-weight: 700; letter-spacing: .09em; text-transform: uppercase; }
.color .lbl { color: #e8b84b; }
/* trail */
.trail { position: relative; list-style: none; margin-top: 0.08in; flex: 1; display: flex; flex-direction: column; justify-content: space-between; }
.trail svg.line { position: absolute; inset: 0; width: 100%; height: 100%; overflow: visible; pointer-events: none; }
.trail svg.line path { fill: none; stroke-width: 2.2; stroke-dasharray: 1 6; stroke-linecap: round; }
.color .trail svg.line path { stroke: #e8b84b; }
.lowink .trail svg.line path { stroke: #000; }
.stop { position: relative; display: grid; grid-template-columns: 15pt 1fr; column-gap: 9pt; align-items: start; }
.mk { width: 15pt; height: 15pt; border-radius: 50%; display: grid; place-items: center; border: 1.2pt solid currentColor; position: relative; z-index: 1; margin-top: 1pt; }
.color .mk { background: #081e6a; color: #e8b84b; border-color: #e8b84b; }
.lowink .mk { background: #fff; }
.mk .ic { width: 8.5pt; height: 8.5pt; }
.stop.dest .mk { margin-top: 6pt; }
.hl { display: flex; justify-content: space-between; align-items: baseline; gap: 6pt; }
.hl .lbl { flex: none; }
.vh { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); }
.stop h3 { font-size: 13pt; line-height: 1.15; font-weight: 700; }
.stop p { font-size: 12pt; line-height: 1.22; margin-top: 0; }
.color .stop p { color: #c6cfe6; }
.stop p strong { font-weight: 700; }
.color .stop p strong { color: #fff; }
.stop.dest .box { border: 1.5pt solid currentColor; border-radius: 7pt; padding: 5pt 8pt 6pt; margin-left: -4pt; }
.color .stop.dest .box { border-color: #e8b84b; background: rgba(232,184,75,.12); }
.lowink .stop.dest .box { border-width: 2pt; }
.stop.dest h3 { font-size: 14pt; margin-top: 1pt; }
.color .stop.dest .mk { background: #e8b84b; color: #081e6a; }
.lowink .stop.dest .mk { border-width: 2.5pt; }
.foot { font-size: 9pt; margin-top: 0.1in; padding-top: 5pt; border-top: 0.75pt solid currentColor; }
.color .foot { color: #c6cfe6; border-color: rgba(232,240,250,.35); }
/* back */
.quote { margin-top: 0.12in; position: relative; padding-left: 0; }

.color .quote .mark { color: #e8b84b; }
.quote blockquote { font-family: 'Playfair Display', Georgia, serif; font-size: 17pt; line-height: 1.22; font-weight: 700; margin-top: 4pt; }
.quote blockquote.m { font-size: 14.5pt; }
.quote blockquote.s { font-size: 12.5pt; line-height: 1.25; }
.idea { margin-top: 0.1in; }
.idea h3 { font-size: 13pt; font-weight: 700; margin-top: 2pt; }
.idea p { font-size: 12pt; line-height: 1.27; margin-top: 2pt; }
.color .idea p { color: #c6cfe6; }
.try { margin-top: 0.1in; border-radius: 8pt; padding: 8pt 10pt 9pt; }
.color .try { background: #e8b84b; color: #081e6a; }
.color .try .lbl { color: #081e6a; }
.lowink .try { border: 1.5pt solid #000; padding: 6pt 9pt 7pt; }
.try p { font-size: 13pt; line-height: 1.25; font-weight: 700; margin-top: 2pt; }
.listen { display: flex; gap: 10pt; align-items: center; margin-top: auto; padding-top: 0.06in; }
.qr { flex: none; width: 0.82in; height: 0.82in; background: #fff; padding: 2pt; border-radius: 4pt; }
.lowink .qr { border: 0.75pt solid #000; }
.qr svg { width: 100%; height: 100%; display: block; }
.listen p { font-size: 12pt; line-height: 1.25; }
.listen strong { display: block; }
.lic { font-size: 9pt; line-height: 1.3; margin-top: 0.08in; }
.color .lic { color: #c6cfe6; }
@media print { html, body { background: none; } .card { margin: 0; } }'''

CARD_JS = r'''<script>
// Draw a winding dotted trail through the stop markers (ends under the Today flag marker).
function trail(){document.querySelectorAll('.trail').forEach(function(t){
  var r=t.getBoundingClientRect(), mk=[].slice.call(t.querySelectorAll('.mk')).map(function(m){var b=m.getBoundingClientRect();return [b.left+b.width/2-r.left,b.top+b.height/2-r.top];});
  var d='M'+mk[0][0]+' '+mk[0][1];
  for(var i=1;i<mk.length;i++){var a=mk[i-1],b=mk[i],dy=b[1]-a[1],s=(i%2?-18:10);
    d+=' C'+(a[0]+s)+' '+(a[1]+dy*0.35)+' '+(b[0]+s)+' '+(b[1]-dy*0.35)+' '+b[0]+' '+b[1];}
  var svg=t.querySelector('svg.line'); svg.setAttribute('viewBox','0 0 '+r.width+' '+r.height); svg.querySelector('path').setAttribute('d',d);
});}
document.fonts.ready.then(trail); window.addEventListener('resize',trail);
</script>'''

def qr_blurb(g):
    """What the QR code leads to, matching what the guest page really has."""
    pron = {"he": "His", "she": "Her"}[g["he"]]
    bits = []
    if g["books_by"]: bits.append("books" if len(g["books_by"]) > 1 else "book")
    if any(m.get("kind", "").lower().startswith("podcast") for m in g["made_by"]): bits.append("podcast")
    if g["recommended"]: bits.append("picks")
    six = f"all six Q{g['q']} Path Finders" if g["year"] == YEAR else "more Path Finders"
    if not bits: return f"{six[0].upper()}{six[1:]} at pathsofcuriosity.com"
    lst = bits[0] if len(bits) == 1 else ", ".join(bits[:-1]) + " and " + bits[-1]
    return f"{pron} {lst}, plus {six}, at pathsofcuriosity.com"

def qsize(t):
    # Long quotes get a smaller (still 12pt or larger) size so the back fits
    return "" if len(t) <= 95 else "m" if len(t) <= 135 else "s"

def card_html(g, lowink):
    page = f"{SITE}/guests/{g['slug']}.html?src=pathfinder"
    s = series_of(g)
    pron = {"he": "His", "she": "Her"}[g["he"]]
    stops = ""
    for k, tag, h, line in g["path"]:
        dest = k == "today"
        tg = f'<span class="lbl">{e(tag)}</span>' if tag and not dest else ""
        inner = ('<span class="lbl">Today</span>' if dest else "") + f'<div class="hl"><h3><span class="vh">{PF_KIND[k]}: </span>{e(h)}</h3>{tg}</div>' + (f"<p>{rich(line)}</p>" if line else "")
        stops += f'<li class="stop{" dest" if dest else ""}"><span class="mk">{pf_icon(k)}</span><div{" class=box" if dest else ""}>{inner}</div></li>'
    lab = label(g)
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"/>
<title>Path Finder, {lab}: {e(g['name'])}{' (low-ink)' if lowink else ''}</title>
<link rel="canonical" href="{SITE}/{guest_href(g)}"/>
<link rel="stylesheet" href="../fonts/fonts.css"/>
<style>{CARD_CSS}</style></head>
<body class="{'lowink' if lowink else 'color'}">
<section class="card front" aria-label="Front">
  <div class="top"><span class="brand">Path <span>Finder</span></span><span class="num">{lab}</span></div>
  <h1{' class="long"' if len(g['name']) > 17 else ''}>{e(g['name'])}</h1>
  <p class="role">{e(g['role_short'])}</p>
  <p class="sub">From college to today</p>
  <ol class="trail" aria-label="Turning points in {pron.lower()} path"><svg class="line" width="100%" height="100%" aria-hidden="true"><path d=""/></svg>{stops}</ol>
  <div class="foot">{e(s['title'])} \u00b7 pathsofcuriosity.com</div>
</section>
<section class="card back" aria-label="Back">
  <div class="top"><span class="brand">Path <span>Finder</span></span><span class="num">{lab}</span></div>
  <div class="quote"><span class="lbl">{e(g['advice_label'])}</span><blockquote class="{qsize(g.get('advice_card') or g['advice'])}"><span class="mark">\u201c</span>{e(g.get('advice_card') or g['advice'])}<span class="mark">\u201d</span></blockquote></div>
  <div class="idea"><span class="lbl">Big idea</span><h3>{e(g['big_idea'][0])}</h3><p>{e(g['big_idea'][1])}</p></div>
  <div class="try"><span class="lbl">Try this</span><p>{e(g['try_this'])}</p></div>
  <div class="listen"><div class="qr" role="img" aria-label="QR code to {e(g['short'])}\u2019s guest page">{qr_svg(page)}</div>
    <p><strong>Hear the full episode</strong>{e(qr_blurb(g))}</p></div>
  <p class="lic">{LICENSE}</p>
</section>{CARD_JS}</body></html>'''

# ---------- shared page chrome ----------
LIGHT_HEAD = """<script>/* Dark view: read from the address, so nothing is saved */document.documentElement.setAttribute('data-js','');if(/[?&]view=dark(&|$)/.test(location.search))document.documentElement.removeAttribute('data-view')</script>\n"""
VIEW_BTN = '<button class="view-btn" type="button"><span class="to-light">Light view</span><span class="to-dark">Dark view</span></button>'

def fit_title(title, most=65):
    """Search results cut long titles, so a title that is too long drops the show's name."""
    for end in (" \u00b7 Paths of Curiosity in an AI World", SUFFIX):
        if len(title) > most and title.endswith(end):
            short = title[:-len(end)]
            return short + SUFFIX if len(short + SUFFIX) <= most else short
    return title

def head(title, desc, up, page, extra=""):
    title = fit_title(title)
    return f'''<!DOCTYPE html>
<html lang="en" data-view="light">
<head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1.0"/>
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}"/>
{extra}<link rel="icon" href="{up}favicon.png" type="image/png"/>
<link rel="apple-touch-icon" href="{up}apple-touch-icon.png"/>
{LIGHT_HEAD}<link rel="stylesheet" href="{up}fonts/fonts.css"/>
<link rel="stylesheet" href="{up}css/pages.css?v={ver("css/pages.css")}"/>
<style>/* Menu layout inline too, so it never depends on a cached stylesheet */
.nav-links{{display:flex;align-items:center;list-style:none;margin:0 0 0 auto;padding:0}}
@media (max-width:1180px){{.nav-links{{display:none}}.site-nav.menu-open .nav-links{{display:flex;flex-direction:column;align-items:flex-start}}}}</style>
{explore.css(up, ver)}</head>
<body data-page="{e(page)}">
<a class="skip-link" href="#main">Skip to main content</a>
'''

def header(up, current=None):
    # Same menu as the home page (Acadia, Dec 20): logo mark, same links, Contact button, phone menu
    # Short on purpose (Acadia, Dec 30): one link per kind of visitor. Everything else is in the footer
    items = [("Episodes", f"{up}episodes.html", "episodes"), ("Students", f"{up}start-here.html", "start"), ("Teachers", f"{up}teach-this.html", "teach"),
             ("Counselors", f"{up}counselors.html", "counselors"), ("Families", f"{up}families.html", "families"), ("About", f"{up}about.html", "about")]
    if current in ("series", "topics", "guest"):
        current = "episodes"
    links = "".join(f'<li><a href="{h}"{" aria-current=\"page\"" if k == current else ""}>{t}</a></li>' for t, h, k in items)
    first, rest = links.split("</li>", 1)
    links = f"{first}</li><li>{explore.menu(up)}</li>{rest}"
    return f'''<header class="site"><nav class="site-nav" aria-label="Main">
  <a href="{up}index.html" class="nav-logo"><span class="nav-logo-mark" aria-hidden="true">P\u2197C</span><span class="nav-title">Paths of <span>Curiosity</span></span></a>
  {VIEW_BTN}
  <a href="{up}topic-finder.html" class="nav-search" aria-label="Search"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true" focusable="false"><circle cx="10.5" cy="10.5" r="6.5"/><path d="m15.5 15.5 5 5"/></svg></a>
  <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="nav-links" aria-label="Open menu"><span></span><span></span><span></span></button>
  <ul class="nav-links" id="nav-links">{links}<li><a href="{up}index.html#contact" class="nav-cta">Contact</a></li></ul>
</nav></header>
'''

def footer(up):
    return f'''<footer class="site"><div class="footer-inner">
  <div class="footer-left">
    <p class="footer-title">Paths of <span>Curiosity</span> in an AI World</p>
    <p>{FOOT_LICENSE}</p>
    <p>Follow the show on <a href="https://www.instagram.com/pathsofcuriositypod/">Instagram</a> and <a href="https://www.tiktok.com/@pathsofcuriositypod">TikTok</a></p>
  </div>
  <div class="footer-links"><div><p class="foot-h">Listen</p><a href="{up}episodes.html">All episodes</a><a href="{up}index.html#about">2027 season</a><a href="{up}year-1.html">2026 season</a><a href="{up}topic-finder.html">Search</a><a href="{up}transcripts.html">Transcripts</a></div><div><p class="foot-h">Students</p><a href="{up}start-here.html">Start here</a><a href="{up}career-quiz.html">Career quiz</a><a href="{up}this-year.html">What to try this year</a><a href="{up}games.html">Games</a><a href="{up}careers.html">Career library</a><a href="{up}majors.html">100 college majors</a><a href="{up}other-ways.html">More ways in</a><a href="{up}paying.html">Paying for it</a><a href="{up}ai-words.html">AI words</a><a href="{up}bookshelf.html">Guest Bookshelf</a><a href="{up}families.html">Families</a></div><div><p class="foot-h">Educators</p><a href="{up}find.html">Find something to use</a><a href="{up}teach-this.html">Teach This</a><a href="{up}lessons.html">Lessons</a><a href="{up}index.html#resources">Resources</a><a href="{up}counselors.html">Counselors</a><a href="{up}feedback.html">Classroom feedback</a></div><div><p class="foot-h">About</p><a href="{up}about.html">About us</a><a href="{up}how-we-make-it.html">How we make it</a><a href="{up}be-a-guest.html">Be a guest</a><a href="{up}press.html">Press</a><a href="mailto:pathsofcuriosity@gmail.com">Email us</a><a href="{up}privacy.html">Privacy</a><a href="{up}accessibility.html">Accessibility</a></div></div>
</div></footer>
<script src="{up}js/site.js?v={ver("js/site.js")}"></script>
<script src="{up}js/pages.js?v={ver("js/pages.js")}"></script>
<script src="{up}js/light-view.js?v={ver("js/light-view.js")}"></script>
{explore.js(up, ver)}</body>
</html>
'''

PLATFORMS = [("Spotify", "spotify"), ("Apple Podcasts", "apple"), ("YouTube", "youtube")]

def soon_btn(name, ep, cls):
    # A platform without a link yet: says so in words and is not a link. Same on every page.
    rel = None if ep.get("expected") else ep.get("release")
    when = f"{datetime.date.fromisoformat(rel):%b} {int(rel[8:])}" if rel else "Coming soon"
    data = f' data-release="{rel}"' if rel else ""
    return f'<span class="{cls} soon"{data}><span>{name} \u00b7&nbsp;</span><span class="when">{when}</span></span>'

def soon_line(ep):
    # Nothing is out yet: one plain line, because gray pills look like buttons that don't work.
    # js/site.js changes the words to "Coming soon" if the day passes before the links are in.
    if ep.get("expected"): return ""  # the card already says "Expected March 2, 2027"
    rel = ep.get("release")
    if not rel: return '<p class="soon-line">Coming soon</p>'
    return f'<p class="soon-line soon" data-release="{rel}"><span class="when">On Spotify, Apple<span class="sr-only"> Podcasts</span> and YouTube</span></p>'

def listen_btns(ep, cls="btn", short=False):
    # short: "Apple" on the small cards, so all three buttons fit on one line
    if not ep["listen"]: return soon_line(ep)
    text = lambda n: n.replace(" Podcasts", '<span class="sr-only"> Podcasts</span>') if short else n
    return "".join(
        f'<a class="{cls}" href="{e(ep["listen"][n])}" data-ep="{e(ep["data_ep"])}" data-platform="{k}">{text(n)}</a>' if n in ep["listen"]
        else soon_btn(text(n), ep, cls) for n, k in PLATFORMS)

def home_btns(ep):
    # Same buttons in the home page's style
    if not ep["listen"]: return soon_line(ep)
    look = {"spotify": "\u266b Spotify", "apple": "\u266b Apple", "youtube": "\u25b6 YouTube"}
    return "".join(
        f'<a href="{e(ep["listen"][n])}" class="btn-listen btn-{k} ep-play-btn" data-ep="{e(ep["data_ep"])}" data-platform="{k}" target="_blank">{look[k]}</a>' if n in ep["listen"]
        else soon_btn(look[k].split(" ", 1)[1], ep, "btn-listen") for n, k in PLATFORMS)

def out_date(ep):
    d = datetime.date.fromisoformat(ep["release"])
    return f"{d:%B} {d.day}, {d.year}"

def strip_tags(s):
    import re
    return html.unescape(re.sub(r"<[^>]+>", "", s))

def role_of(ep):
    # ep-title may hold "(at recording)<span class=ep-now>Now ...</span>"
    t = ep["title"] or ""
    return strip_tags(t.split('<span class="ep-now">')[0]).replace(" (at recording)", "")

CLIPS = {(c["q"], c["ep"]): c for c in clip_guide.clips()}

def mins(ep):
    """ \u00b7 32 min, or nothing when the length isn't listed in teach_this.MINUTES yet."""
    m = teach_this.length(ep)
    return f" \u00b7&nbsp;{m}&nbsp;min" if m else ""

# Each guest's episode audio, saved from the podcast feed by fetch_audio.py
AUDIO = json.loads((pathlib.Path(__file__).resolve().parent / "audio.json").read_text(encoding="utf-8"))

def player(g):
    """Play button for the guest's page, or nothing until the episode is in the feed. js/player.js runs it."""
    a = AUDIO.get(g["slug"])
    if not a: return ""
    n = a["seconds"]; length = f"{n // 60}:{n % 60:02d}"
    speeds = "".join(f'<option value="{v}"{" selected" if v == "1" else ""}>{t}</option>' for v, t in (("0.75", "0.75\u00d7"), ("1", "Normal"), ("1.25", "1.25\u00d7"), ("1.5", "1.5\u00d7"), ("2", "2\u00d7")))
    return f'''<div class="player" role="group" aria-label="Episode player" data-count="{e(g["episode"]["data_ep"])}" data-title="{e(g["name"])}">
    <audio controls preload="none" src="{e(a["src"])}" aria-label="Interview with {e(g["name"])}"></audio>
    <div class="pl-ui" hidden>
      <div class="pl-top"><button class="pl-play" type="button"><svg class="i-play" width="18" height="20" viewBox="0 0 18 20" aria-hidden="true" focusable="false"><path d="M1 1.6v16.8L17 10z" fill="currentColor"/></svg><svg class="i-pause" width="18" height="20" viewBox="0 0 18 20" aria-hidden="true" focusable="false"><path d="M2 1h5v18H2zM11 1h5v18h-5z" fill="currentColor"/></svg><span class="pl-word">Play the episode</span></button>
        <span class="pl-time"><span class="pl-now">0:00</span> / <span class="pl-total">{length}</span></span></div>
      <div class="pl-more" hidden>
        <input class="pl-seek" type="range" min="0" max="{n}" step="5" value="0" aria-label="Place in the episode">
        <div class="pl-row"><button class="btn pl-back" type="button">Back 15<span class="sr-only"> seconds</span></button><button class="btn pl-ahead" type="button">Forward 30<span class="sr-only"> seconds</span></button><label>Speed <select class="pl-speed">{speeds}</select></label></div>
      </div>
      <p class="pl-status" role="status"></p>
    </div>
  </div>'''

# ---------- guest page ----------
def guest_page(g, all_guests):
    up = "../"
    ep = g["episode"]; s = series_of(g); q = g["q"]
    # Clips, listening notes and lessons are kept by Year 1 quarter and episode
    spot = (q, g["ep"]) if g["year"] == YEAR else None
    pron = {"he": ("he", "his"), "she": ("she", "her")}[g["he"]]
    hook = strip_tags(ep["focus"] or "")
    now = f'<p class="now"><strong>Now:</strong> {e(g["now"])}</p>' if g["now"] else ""
    fam = f'<p class="note" id="family-note"><span aria-hidden="true">* </span>{e(g["family"])}</p>' if g["family"] else ""
    # Guest photo (Acadia, Dec 20): only for guests who sent one; file is img/guests/<slug>.webp
    photo = (f'<img class="guest-photo" src="../img/guests/{g["slug"]}.webp" width="240" height="240" alt="Photo of {e(g["name"])}">'
             if (OUT / "img" / "guests" / f'{g["slug"]}.webp').exists() else "")
    # A guest who prefers no photo can show a book cover instead (never a photo of them)
    if not photo and g.get("cover"):
        cw, ch = g["cover"]["size"]
        photo = f'<img class="guest-photo guest-cover" src="../img/guests/{g["cover"]["file"]}" width="{cw}" height="{ch}" alt="{e(g["cover"]["alt"])}">'
    fn = '<a class="fn" href="#family-note" aria-label="Family member, see note below">*</a>' if g["family"] else ""
    transcript = f'<p class="t-link"><a href="{transcripts.href(g, up)}">Read the transcript</a></p>' if transcripts.has(g) else ""
    lesson = f'<p class="t-link"><a href="{up}{lessons.href(g["slug"])}">Teachers: get the free lesson</a></p>' if g["slug"] in lessons.LESSONS else ""
    # The short clip (with its own heads-up) and what to know before the full episode
    clip = CLIPS.get(spot); clip_line = ""
    if clip:
        # The clip's own heads-up shows only when the full-episode note doesn't already prepare the listener
        heads = (f' {e(clip["heads_up"])}' if clip["heads_up"].startswith("Good to know") else f' Heads-up: {e(clip["heads_up"][0].lower() + clip["heads_up"][1:])}') if clip["heads_up"] and spot not in BEFORE else ""
        end = "" if clip["title"][-1] in ".?!" else "."
        clip_line = f'''<p class="t-link clip-link"><a href="{e(clip_guide.video(ep, clip["start"]))}" data-track="Clip: {e(g["name"])}|youtube">Short on time? Play a {clip_guide.minutes(clip)}-minute clip<span class="sr-only"> on YouTube</span></a><span>{e(clip["title"])}{end} Stop at {clip_guide.clock(clip["stop"])}.{heads}</span></p>'''
    before = f'<p class="before"><strong>Before you listen:</strong> {e(BEFORE[spot])}</p>' if spot in BEFORE else ""
    out = [head(search_text.on_topic(g) + SUFFIX, guest_desc(g, ep),
                up, f"Guest {g['name']}", search_text.crumbs((s["title"], guest_series_href(g)), (g["name"], guest_href(g)))).replace("</head>", f'<link rel="stylesheet" href="{up}css/careers.css?v={ver("css/careers.css")}"/>\n<link rel="stylesheet" href="{up}css/player.css?v={ver("css/player.css")}"/>\n</head>', 1), header(up, "guest")]
    out.append(f'''<main id="main">
<div class="hero{' has-photo' if photo else ''}"><div class="wrap">{photo}<div class="hero-text">
  <p class="eyebrow"><a href="{guest_series_href(g, up)}" style="color:inherit">Q{q} {g['year']} \u00b7 {e(s['title'])}</a> \u00b7 Episode {g['ep']}{mins(ep)}</p>
  <h1>{e(g['name'])}{fn} <span class="creds">{e(g['creds'])}</span></h1>
  <p class="role">{e(role_of(ep))}{"<small>Role when we recorded</small>" if g["now"] else ""}</p>
  {now}
  <p class="lede" style="margin-top:18px">{e(hook)}</p>
  {fam}
  {before}
  {player(g)}
  <div class="btns" role="group" aria-label="Listen to the episode">{listen_btns(ep)}</div>
  {clip_line}
  {transcript}
  {lesson}
</div></div></div>''')
    if g.get("key_quote"):
        out.append(f'''<section class="band alt" aria-label="Key quote"><div class="wrap">
  <blockquote><p>\u201c{e(g['key_quote'])}\u201d</p></blockquote><p>{e(g['short'])}{watch(g, g['key_quote'])}</p>
</div></section>''')
    if g["has_pf"]:
        li = ""
        for k, tag, h, line in paths.web(g["slug"]):
            dest = k == "today"
            tg = f'<span class="pf-lbl">{e(tag)}</span>' if tag and not dest else ""
            body = ('<span class="pf-lbl">Today</span>' if dest else "") + f'<div class="pf-hl"><h3><span class="vh">{PF_KIND[k]}: </span>{e(h)}</h3>{tg}</div>' + (f"<p>{rich(line)}</p>" if line else "") + hear_stop(g, h)
            li += f'<li class="pf-stop{" dest" if dest else ""}"><span class="pf-mk">{pf_icon(k)}</span><div class="pf-box">{body}</div></li>'
        used = [t for _, t, _, _ in g["path"][:-1]]
        key = ", ".join(f"<b>{t}</b> {m}" for t, m in PF_KEY if t in used)
        key = f'<p class="pf-key">{key}.</p>' if key else ""
        base = f"../path-finder/{pf_stem(g)}"
        out.append(f'''<section aria-labelledby="pf"><div class="wrap">
  <h2 id="pf">Path Finder <span class="tag">{label(g)}</span></h2>
  <p class="pf-sub">From college to today: a few turning points along the way. <a href="../guest-maps.html">See every guest\u2019s map</a></p>{key}
  <div class="pf-grid">
    <ol class="pf-trail" aria-label="Turning points in {pron[1]} path"><svg class="pf-line" width="100%" height="100%" aria-hidden="true" focusable="false"><path d=""/></svg>{li}</ol>
    <div class="pf-side">
      <div class="pf-quote"><span class="pf-lbl">{e(g['advice_label'])}</span><blockquote><p><span class="q">\u201c</span>{e(g['advice'])}<span class="q">\u201d</span></p></blockquote>{watch(g, g['advice'], "<p>", "</p>")}</div>
      <div class="pf-idea"><span class="pf-lbl">Big idea</span><h3>{e(g['big_idea'][0])}</h3><p>{e(g['big_idea'][1])}</p></div>
      <div class="pf-try"><span class="pf-lbl">Try this</span><p>{e(g['try_this'])}</p></div>
    </div>
  </div>
  <div class="dl"><a class="btn gold" href="{base}.pdf" data-track="Path Finder {num(g)}|download-color">Print the card (4\u00d76, two-sided)</a> <a class="lowink-link" href="{base}_low-ink.pdf" data-track="Path Finder {num(g)}|download-lowink">Low-ink version</a></div>
  <p class="fine">Quotes are lightly edited for length and clarity.</p>
</div></section>''')
    about = [g["about"]] if g.get("about") else g["bio"]
    if about:
        site = f'<p class="site-link"><a href="{e(g["site"][0])}">{e(g["site"][1])}</a></p>' if g.get("site") else ""
        out.append(f'''<section aria-labelledby="about"><div class="wrap">
  <h2 id="about">About {e(g['short'])}</h2>{''.join(f'<p>{e(p)}</p>' for p in about)}{site}
</div></section>''')
    made = g["books_by"] + g["made_by"]
    if made:
        kinds = (("Books" if len(g["books_by"]) > 1 or g["made_by"] else "Book") if g["books_by"] else "") + (" and podcasts" if g["books_by"] and g["made_by"] else ("Podcasts" if g["made_by"] else ""))
        items = "".join(f'''<li class="card"><p class="num">{e(b.get('kind', 'Book'))}</p><h3>{e(b['title'])}</h3><p class="meta">{e(b['meta'])}</p>{f"<p>{e(b['about'])}</p>" if b.get('about') else ''}<a class="more" href="{e(link_for(b))}">{'Find it at a library' if 'q' in b else 'Listen'}</a>{pub_link(b)}</li>''' for b in made)
        out.append(f'''<section aria-labelledby="by"><div class="wrap">
  <h2 id="by">{kinds} by {e(g['name'])}</h2>
  <ul class="grid">{items}</ul>
</div></section>''')
    if g["recommended"] or g["recommended_note"]:
        items = "".join(f'''<li><a href="{e(link_for(r))}">{e(r['title'])}</a> <span class="kind">{e(r['kind'])}</span> {e(r['meta'])}{' (find it at a library)' if 'q' in r else ''}</li>''' for r in g["recommended"])
        out.append(f'''<section aria-labelledby="rec"><div class="wrap">
  <h2 id="rec">Recommended by {e(g['name'])}</h2>
  {f"<p>{e(g['recommended_note'])}</p>" if g['recommended_note'] else ''}
  {f'<ul class="recs">{items}</ul>' if items else ''}
</div></section>''')
    res = (f'<li><a class="btn" href="../{series_href(q)}#res">Q{q} free classroom resources</a></li>' if g["year"] == YEAR
           else f'<li><a class="btn" href="{guest_series_href(g, up)}">{e(s["title"])}: the series</a></li><li><a class="btn" href="../year-1.html">Year 1 guests</a></li>')
    others = [o for o in all_guests if (o["year"], o["q"]) == (g["year"], q) and o["slug"] != g["slug"]]
    oth = "".join(f'<li><a class="btn" href="{o["slug"]}.html">{e(o["name"])}</a></li>' for o in others)
    more = f'''  <h3 style="margin-top:28px">More guests from <a href="{guest_series_href(g, up)}">Q{q}: {e(s['title'])}</a></h3>
  <ul class="btns" style="list-style:none">{oth}</ul>
''' if oth else ""
    out.append(careers.guest_section(g))
    out.append(f'''<section aria-labelledby="more"><div class="wrap">
  <h2 id="more">Keep exploring</h2>
  <ul class="btns" style="list-style:none">{res}<li><a class="btn gold" href="../bookshelf.html">Guest Bookshelf</a></li></ul>
{more}</div></section>
</main>''')
    out.append(footer(up).replace("</body>", f'<script src="{up}js/player.js?v={ver("js/player.js")}"></script>\n</body>', 1))
    return "".join(out)

# ---------- episode card (series + all episodes) ----------
def ep_card(ep, g, up, show_series=False):
    title = strip_tags(ep["guest"]); role = role_of(ep)
    now = ""
    if g and g["now"]: now = f'<p class="meta"><strong style="color:var(--gold)">Now:</strong> {e(g["now"])}</p>'
    name = f'<a href="{guest_href(g, up)}">{e(title)}</a>' if g else e(title)
    if g and g["family"]:
        note = "#family-note" if not show_series else f"{series_href(g['q'], up)}#family-note"
        name += f'<a class="fn" href="{note}" aria-label="Family member, see note">*</a>'

    label = f"Q{ep['q']} \u00b7 Episode {ep['ep']}" if show_series else f"Episode {ep['ep']}"
    if ep.get("expected") and not ep.get("release"): label = f"Q{ep['q']} \u00b7 Date coming soon" if show_series else "Date coming soon"
    elif ep.get("release") and not ep["listen"]:
        # A date that could still move goes without the episode number, which could move with it
        if ep.get("expected"): label = f"Q{ep['q']} \u00b7 Expected {out_date(ep)}" if show_series else f"Expected {out_date(ep)}"
        else: label += f" \u00b7 Out {out_date(ep)}"
    more = f'<a class="more" href="{guest_href(g, up)}">Guest page{" and Path Finder" if g["has_pf"] else ""}</a>' if g else ""
    for r in transcripts.recaps([ep], SERIES) if not g and ep.get("key") is None else []:
        more = f'<a class="more" href="{transcripts.href(r, up)}">Read the transcript<span class="sr-only"> of the {e(SERIES[r["q"]]["title"])} recap</span></a>'
    btns = listen_btns(ep, short=True)
    return f'''<li class="card" data-q="{ep.get('key') or 'q' + str(ep['q'])}"><p class="num">{label}{mins(ep)}</p><h3>{name}</h3><p class="meta">{e(role)}{" (at recording)" if g and g["now"] else ""}</p>{now}<p>{e(strip_tags(ep['focus'] or ''))}</p>{more}{f'<div class="btns">{btns}</div>' if btns else ''}</li>'''

def open_card(when):
    return f'''<li class="card open"><p class="num">Expected {e(when)}</p><h3>Coming soon</h3><p>We\u2019ll share this guest\u2019s name soon.</p></li>'''

def recap_card():
    return f'''<li class="card open"><p class="num">End of the series</p><h3>{e(NEXT["title"])} Recap</h3><p>{e(NEXT["recap"])}</p></li>'''

def series_page(q, eps, gs):
    up = "../"; s = SERIES[q]
    by = {(g["q"], g["ep"]): g for g in gs}
    cards = "".join(ep_card(ep, by.get((q, ep["ep"])), up) for ep in eps if ep["q"] == q)
    qnav = "".join(f'<a class="btn" href="{YEAR}-q{n}.html"{" aria-current=\"page\"" if n == q else ""}>Q{n} \u00b7 {e(SERIES[n]["short"])}</a>' for n in SERIES)
    qnav += f'<a class="btn" href="{NEXT_YEAR}-q{NEXT["q"]}.html">{NEXT_YEAR} \u00b7 {e(NEXT["title"])}</a>'
    res = "".join(f'<li><a class="btn" href="../{h}" data-track="{e(n)}|view">{e(t)}</a></li>' for t, h, n in s["res"])
    res += f'<li><a class="btn" href="../teach-this.html#q{q}">Lessons, activity kit, slides and clips</a></li>'
    pf = [g for g in gs if g["q"] == q and g["has_pf"]]
    pfl = "".join(f'<li><a class="btn" href="../path-finder/{pf_stem(g)}.pdf" data-track="Path Finder {num(g)}|download-color">Episode {g['ep']}: {e(g["name"])}</a></li>' for g in pf)
    pf_block = (f'''<h3 style="margin-top:28px">Path Finders: collect all six</h3><p>Printable 4 \u00d7 6 cards that trace each guest\u2019s path from college to today.</p><ul class="btns" style="list-style:none">{pfl}</ul><p style="margin-top:12px">Printing for a class? <a href="../teach/Path_Finders_Q{q}_class_set.pdf" data-track="Path Finders Q{q} class set|view">Get all six in one low-ink PDF</a>.</p>'''
                if pf else '')
    fam = f'<p class="note" id="family-note"><span aria-hidden="true">* </span>{e(s["family"])}</p>' if s.get("family") else ""
    return "".join([head(f"{search_text.SERIES_TOPIC[q]}: {s['title']}, Q{q} {YEAR}{SUFFIX}", f"{s['desc']} A free podcast series for students, with classroom resources.", up, f"Series Q{q}",
                         search_text.crumbs((f"Year 1: {YEAR}", "year-1.html"), (s["title"], series_href(q)))),
        header(up, "series"),
        f'''<main id="main">
<div class="hero"><div class="wrap">
  <div class="q-tile" aria-hidden="true">{q_icon(q, 30)}</div>
  <p class="eyebrow"><a href="../year-1.html" style="color:inherit">Year 1</a> \u00b7 Q{q} {YEAR}</p>
  <h1>{e(s['title'])}</h1>
  <p class="lede">{e(s['sub'])}. {e(s['desc'])}</p>
  {fam}
  <nav class="qnav" aria-label="Series">{qnav}<a class="btn" href="../episodes.html">All episodes</a></nav>
</div></div>
<section aria-labelledby="eps"><div class="wrap">
  <h2 id="eps">Episodes</h2>
  <ul class="grid eps">{cards}</ul>
</div></section>
<section class="band alt" aria-labelledby="res"><div class="wrap">
  <h2 id="res">Free resources for Q{q}</h2>
  <ul class="btns" style="list-style:none">{res}</ul>
  {pf_block}
</div></section>
</main>''', footer(up)])

def episodes_page(eps, gs, nxt, ngs):
    up = ""
    nby = {(g["q"], g["ep"]): g for g in ngs}
    by = {(g["q"], g["ep"]): g for g in gs}
    blocks = ""
    for q, s in SERIES.items():
        cards = "".join(ep_card(ep, by.get((q, ep["ep"])), up, True) for ep in eps if ep["q"] == q)
        n = cards.count('<li class="card"')
        blocks += f'''<div class="series-block" data-q="q{q}" data-fold="{n} episodes"><h3 class="with-icon"><span class="q-tile sm" aria-hidden="true">{q_icon(q, 22)}</span><a href="{series_href(q)}">Q{q} \u00b7 {e(s['title'])}</a></h3><p class="meta" style="color:var(--gray)">{e(s['sub'])}</p><ul class="grid eps">{cards}</ul></div>'''
    filt = '<button class="btn" type="button" data-filter="all" aria-pressed="true">All topics</button>' + "".join(
        f'<button class="btn" type="button" data-filter="q{q}" aria-pressed="false">{e(s["title"])}</button>' for q, s in SERIES.items())
    filt += f'<button class="btn" type="button" data-filter="{NEXT["key"]}" aria-pressed="false">{e(NEXT["title"])}</button>'
    n = len(eps) + len(nxt)
    y2 = "".join(ep_card(ep, nby.get((ep["q"], ep["ep"])), up, True) for ep in nxt)
    return "".join([head(f"Career podcast for high school students: all episodes{SUFFIX}", "Experts in health, law, economics and science tell students how AI is changing their jobs, and how they got there. Every episode, with topic filters.", up, "All episodes"),
        header(up, "episodes"),
        f'''<main id="main">
<div class="hero"><div class="wrap">
  <h1>All episodes</h1>
  <p class="lede">Our career podcast for students. Listen in any order. Prefer to read? Open the <a href="transcripts.html" style="color:inherit">transcripts</a>, or search them with the <a href="topic-finder.html" style="color:inherit">topic finder</a>.</p>
  <div class="filters" role="group" aria-label="Filter by topic">{filt}</div>
  <p id="filter-status" class="meta" role="status" data-noun="episodes" style="margin-top:10px">Showing {n} episodes.</p>
</div></div>
<section aria-labelledby="y2"><div class="wrap">
  <h2 id="y2">Year 2 \u00b7 {NEXT_YEAR} season</h2>
  <p>New episodes come out on the first and third Tuesday of each month.</p>
  <div class="series-block" data-q="{NEXT['key']}" data-fold="{y2.count('<li class="card"')} episodes"><h3 class="with-icon"><span class="q-tile sm" aria-hidden="true">{q_icon(NEXT['icon'], 22)}</span><a href="{next_href()}">Q{NEXT['q']} \u00b7 {e(NEXT['title'])}</a></h3><ul class="grid eps">{y2}</ul></div>
</div></section>
<section aria-labelledby="y1"><div class="wrap">
  <h2 id="y1"><a href="year-1.html" style="color:inherit">Year 1 \u00b7 {YEAR} season</a></h2>
  {blocks}
</div></section>
</main>''', footer(up)])

# ---------- topic pages: one per topic, gathering that topic's series from every year ----------
def topic_href(q, up=""): return f"{up}topics/{SERIES[q]['topic']}.html"

def topic_page(q, eps, gs):
    # Year 1 has one series per topic. When later years add series on the same topic,
    # list them here newest first; each gets its own section below.
    up = "../"; s = SERIES[q]
    by = {(g["q"], g["ep"]): g for g in gs}
    runs = [(YEAR, q)]
    sections = ""
    for yr, qq in sorted(runs, reverse=True):
        ss = SERIES[qq]
        cards = "".join(ep_card(ep, by.get((qq, ep["ep"])), up) for ep in eps if ep["q"] == qq)
        res = "".join(f'<li><a class="btn" href="../{h}" data-track="{e(n)}|view">{e(t)}</a></li>' for t, h, n in ss["res"])
        res += f'<li><a class="btn" href="../teach-this.html#q{qq}">Lessons, activity kit, slides and clips</a></li>'
        sections += f'''<section aria-labelledby="run-{yr}-q{qq}"><div class="wrap">
  <p class="eyebrow">{yr} \u00b7 Q{qq}</p>
  <h2 id="run-{yr}-q{qq}">{e(ss['sub'])}</h2>
  <p>{e(ss['desc'])} <a href="../{series_href(qq)}">Series page with Path Finders</a></p>
  <ul class="grid eps">{cards}</ul>
  <h3 style="margin-top:28px">Free resources</h3>
  <ul class="btns" style="list-style:none">{res}</ul>
</div></section>'''
    fam = f'<p class="note" id="family-note"><span aria-hidden="true">* </span>{e(s["family"])}</p>' if s.get("family") else ""
    tnav = "".join(f'<a class="btn" href="{SERIES[n]["topic"]}.html"{" aria-current=\"page\"" if n == q else ""}>{e(SERIES[n]["short"])}</a>' for n in SERIES)
    return "".join([head(f"{search_text.TOPIC_TITLE[q]}: {s['title']}{SUFFIX}", f"Podcast interviews, lessons and a career map for students. {s['areas']}: every series we make on this topic.", up, f"Topic {s['short']}"),
        header(up, "topics"),
        f'''<main id="main">
<div class="hero"><div class="wrap">
  <div class="q-tile" aria-hidden="true">{q_icon(q, 30)}</div>
  <p class="eyebrow">Topic \u00b7 every year</p>
  <h1>{e(s['title'])}</h1>
  <p class="lede">{e(s['areas'])}. Every series we make on this topic, newest first.</p>
  {fam}
  <nav class="qnav" aria-label="Topics">{tnav}<a class="btn" href="../episodes.html">All episodes</a></nav>
</div></div>
{sections}
</main>''', footer(up)])

# ---------- Year 2: the season on top of the home page ----------
def next_href(up=""): return f"{up}series/{NEXT_YEAR}-q{NEXT['q']}.html"

def next_series_page(nxt, ngs):
    up = "../"
    nby = {(g["q"], g["ep"]): g for g in ngs}
    # The whole lineup: guests in the order of site_data.py, a card for each open spot, then the recap.
    opens = "".join(open_card(w) for w in NEXT["open"])
    cards = ""
    for ep in nxt:
        # Open spots go before the first episode dated "open_before" or later
        if opens and ep.get("release", "") >= NEXT["open_before"]: cards += opens; opens = ""
        cards += ep_card(ep, nby.get((ep["q"], ep["ep"])), up)
    cards += opens + (recap_card() if NEXT["recap"] else "")
    return "".join([head(f"{NEXT['title']} \u00b7 Paths of Curiosity in an AI World", f"{NEXT['title']}, Q{NEXT['q']} {NEXT_YEAR} of Paths of Curiosity in an AI World. Starts {NEXT['starts']}.", up, f"Series {NEXT_YEAR} Q{NEXT['q']}"),
        header(up, "series"), f'''<main id="main">
<div class="hero"><div class="wrap">
  <div class="q-tile" aria-hidden="true">{q_icon(NEXT['icon'], 30)}</div>
  <p class="eyebrow">Year 2 \u00b7 Q{NEXT['q']} {NEXT_YEAR}</p>
  <h1>{e(NEXT['title'])}</h1>
  <p class="lede">{e(NEXT['desc'])}</p>
  <p style="margin-top:12px">Starts {NEXT['starts']}. New episodes come out on the first and third Tuesday of each month.</p>
  <nav class="qnav" aria-label="Series"><a class="btn" href="../year-1.html">Year 1 \u00b7 {YEAR}</a><a class="btn" href="../episodes.html">All episodes</a></nav>
</div></div>
<section aria-labelledby="eps"><div class="wrap">
  <h2 id="eps">Episodes</h2>
  <p>Expected dates may change.</p>
  <ul class="grid eps">{cards}</ul>
</div></section>
</main>''', footer(up)])

# ---------- Year 1 page: the whole 2026 season ----------
def guest_items(gs, q):
    return "".join(
        f'<li><a href="{guest_href(g)}">{e(g["name"])}</a>'
        + ('<a class="fn" href="#family-note" aria-label="Family member, see note">*</a>' if g["family"] else "")
        + f'<span>{e(g["role_short"])}</span></li>'
        for g in sorted((g for g in gs if g["q"] == q), key=lambda g: g["ep"]))

def year1_page(gs):
    cards = "".join(f'''<li class="card"><div class="q-tile" aria-hidden="true">{q_icon(q, 30)}</div><p class="num">Q{q}</p><h3><a href="{series_href(q)}">{e(s['title'])}</a></h3><p class="meta">{e(s['sub'])}</p><p>{e(s['desc'])}</p></li>''' for q, s in SERIES.items())
    cols = "".join(f'<li class="card"><h3 class="with-icon"><span class="q-tile sm" aria-hidden="true">{q_icon(q, 22)}</span>Q{q} \u00b7 {e(s["short"])}</h3><ul class="guest-list">{guest_items(gs, q)}</ul></li>' for q, s in SERIES.items())
    topics = "".join(f'<li><a class="btn" href="{topic_href(q)}">{e(s["title"])}</a></li>' for q, s in SERIES.items())
    return "".join([head(f"Year 1: the {YEAR} season \u00b7 Paths of Curiosity in an AI World", f"The {YEAR} season of Paths of Curiosity in an AI World: four series and {len(gs)} guests on how AI is changing their careers.", "", "Year 1"),
        header("", "series"), f'''<main id="main">
<div class="hero"><div class="wrap">
  <p class="eyebrow">Year 1 \u00b7 {YEAR}</p>
  <h1>The {YEAR} season</h1>
  <p class="lede">Four series and {len(gs)} guests, from hospitals and courtrooms to particle colliders, on how AI is changing the work they do.</p>
  <nav class="qnav" aria-label="On this page and nearby"><a class="btn" href="#guests">Meet the guests</a><a class="btn" href="episodes.html">All episodes</a><a class="btn" href="index.html#resources">Free resources</a></nav>
</div></div>
<section aria-labelledby="series"><div class="wrap">
  <h2 id="series">The four series</h2>
  <ul class="grid four">{cards}</ul>
</div></section>
<section class="band alt" aria-labelledby="guests"><div class="wrap">
  <h2 id="guests">Meet the guests</h2>
  <p>Open a guest\u2019s page for the path they took, their advice and their book picks.</p>
  <ul class="grid four">{cols}</ul>
  <p class="note" id="family-note"><span aria-hidden="true">* </span>{e(SERIES[1]["family"])}</p>
</div></section>
</main>''', footer("")])

# ---------- About us and Classroom feedback (text lives in about_body.html and feedback_form.html) ----------
HERE = pathlib.Path(__file__).resolve().parent

def about_page():
    return "".join([head("About us \u00b7 Paths of Curiosity in an AI World", "Meet Acadia and Alora Holve, the sisters behind Paths of Curiosity in an AI World, and read why they made it and how they choose guests.", "", "About us"),
        header("", "about"), f'''<main id="main">
<div class="hero"><div class="wrap">
  <p class="eyebrow">The hosts</p>
  <h1>Created by two sisters</h1>
  <p class="lede">We wanted to understand what the future of work looks like before we got there. We\u2019re students, figuring this out alongside you.</p>
</div></div>
<section aria-label="About the hosts and the show"><div class="wrap">
{(HERE / "about_body.html").read_text(encoding="utf-8")}
  <ul class="btns" style="list-style:none"><li><a class="btn gold" href="index.html#contact">Contact us</a></li><li><a class="btn" href="how-we-make-it.html">How we make it</a></li><li><a class="btn" href="be-a-guest.html">Be a guest</a></li><li><a class="btn" href="press.html">Press</a></li></ul>
</div></section>
</main>''', footer("")])

# ---------- Press, Privacy and Accessibility (text lives in press_body.html etc.; first lines hold title, desc, lede) ----------
DOC_PAGES = {"press": "For reporters", "privacy": "Your privacy", "accessibility": "For everyone",
             "be-a-guest": "For guests", "how-we-make-it": "Behind the show"}

def doc_page(name):
    src = (HERE / f"{name}_body.html").read_text(encoding="utf-8")
    meta = dict(re.findall(r"<!-- (title|desc|lede): (.*?) -->\n", src))
    body = re.sub(r"^(<!-- (?:title|desc|lede): .*? -->\n)+", "", src)
    body = body.replace("  <!-- quotes -->\n", "".join(f'  <blockquote class="quote"><p>\u201c{e(q)}\u201d</p><footer>{e(who)}</footer></blockquote>\n' for q, who in QUOTES))
    h1 = meta["title"].split(" \u00b7 ")[0]
    return "".join([head(meta["title"], meta["desc"], "", h1), header("", name), f'''<main id="main">
<div class="hero"><div class="wrap">
  <p class="eyebrow">{DOC_PAGES[name]}</p>
  <h1>{h1}</h1>
  <p class="lede">{meta["lede"]}</p>
</div></div>
<section aria-label="{h1}"><div class="wrap doc">
{body.strip()}
</div></section>
</main>''', footer("")])

def new_guests():
    """2027 guests who have a page (site_data.next_guests, once the first one is added)."""
    return getattr(site_data, "next_guests", list)()

def turn(gs):
    """Everyone who takes a turn in the "try this guest" spots: Year 1, and each 2027 guest once their episode has links."""
    return gs + [g for g in new_guests() if g["episode"]["listen"]]

def pick_line(gs):
    return guest_pick.line(turn(gs), lambda g: teach_this.length(g["episode"]), guest_href)

def start_page(gs):
    return "".join([head(f"Career exploration for high school students: start here{SUFFIX}", "Four steps for students: take a career quiz, hear from someone who does the job, see how they got there, and check the facts on a career.", "", "Start here"),
        header("", "start"), start_here.body(SERIES, q_icon, pick_line(gs)), footer("")])

def teach_page(gs):
    return "".join([head(f"Career exploration lessons and activities for high school{SUFFIX}", "Free lesson plans, career activities, slides and handouts on AI and real jobs, sorted by school subject and by how much time you have.", "", "Teach This page"),
        header("", "teach"), teach_this.body(SERIES, gs, q_icon, guest_href, turn(gs)), footer("")])

def career_page(title, desc, up, page, body, extra="", game=False):
    # Same page frame as the rest of the site, plus the library's own stylesheet and script
    top = head(title, desc, up, page, extra).replace("</head>", f'<link rel="stylesheet" href="{up}css/careers.css?v={ver("css/careers.css")}"/>\n</head>', 1)
    end = footer(up).replace("</body>", f'<script src="{up}js/careers.js?v={ver("js/careers.js")}"></script>\n</body>', 1)
    if game:
        top = top.replace("</head>", f'<link rel="stylesheet" href="{up}css/job-games.css?v={ver("css/job-games.css")}"/>\n</head>', 1)
        end = end.replace("</body>", f'<script src="{up}js/job-games.js?v={ver("js/job-games.js")}"></script>\n</body>', 1)
    return "".join([top, header(up, "start"), body, end])

def career_pages(gs):
    by = {g["slug"]: g for g in gs}
    out = {"careers.html": career_page(f"Careers and AI: {len(careers.CAREERS)} jobs, what they pay and what\u2019s changing{SUFFIX}", f"{len(careers.CAREERS)} jobs our guests have done or talked about: what the work is like, what it pays, the ways in and what AI is changing.",
                                       "", "Career library", careers.library_body(by))}
    for old in careers.LEFT_OUT:
        out[f"careers/{old}.html"] = f'<!DOCTYPE html>\n<html lang="en"><head><meta charset="UTF-8"/><title>Career library</title><meta name="robots" content="noindex"/>\n<link rel="canonical" href="{SITE}/careers.html"/>\n<meta http-equiv="refresh" content="0; url=../careers.html"/></head>\n<body><p>This page has moved. <a href="../careers.html">Open the career library</a>.</p></body></html>\n'
    for c in careers.CAREERS:
        out[careers.href(c)] = career_page(f"{c['name']} career: pay, schooling and how AI is changing it{SUFFIX}", f"{c['what']} What AI is changing, the pay and the ways in.",
                                           "../", f"Career {c['name']}", careers.career_body(c, by, qr_svg(f"{SITE}/{careers.href(c)}?src=qr")),
                                           search_text.crumbs(("Career library", "careers.html"), (c["name"], careers.href(c))), game=True)
    return out

def games_page(gs):
    top, end = head(f"Career games for teens: try {len(careers.CAREERS)} jobs{SUFFIX}", "Free one-minute games for students: spot the phishing email, light the LED, judge a case or plan a hospital shift. No sign-up, nothing saved.", "", "Games"), footer("")
    for c in ("job-games", "games"): top = top.replace("</head>", f'<link rel="stylesheet" href="css/{c}.css?v={ver(f"css/{c}.css")}"/>\n</head>', 1)
    return "".join([top, header("", "start"), games.body(gs), end.replace("</body>", f'<script src="js/job-games.js?v={ver("js/job-games.js")}"></script>\n<script src="js/games.js?v={ver("js/games.js")}"></script>\n</body>', 1)])

def visitor_page(rel):
    v = visitor_pages.PAGES[rel]
    top = head(v["title"], v["desc"], "", v["name"]).replace("</head>", "".join(f'<link rel="stylesheet" href="css/{c}.css?v={ver(f"css/{c}.css")}"/>\n' for c in (*v.get("css", ()), "visitors")) + "</head>", 1)
    end = footer("").replace("</body>", "".join(f'<script src="js/{j}.js?v={ver(f"js/{j}.js")}"></script>\n' for j in v["js"]) + "</body>", 1)
    return "".join([top, header("", v["nav"]), v["body"](), end])

def quiz_page(gs):
    top = head(f"Free career quiz for high school students{SUFFIX}", "Not sure what career is right for you? Answer seven questions. Get a podcast episode to start with, two more guests to hear and five jobs to look up.", "", "Career quiz")
    return "".join([top.replace("</head>", f'<link rel="stylesheet" href="css/career-quiz.css?v={ver("css/career-quiz.css")}"/>\n</head>', 1), header("", "start"), career_quiz.body(SERIES, gs, qr_svg(f"{SITE}/career-quiz.html?src=qr")),
        footer("").replace("</body>", f'<script src="js/career-quiz.js?v={ver("js/career-quiz.js")}"></script>\n</body>', 1)])

def major_pages():
    def page(title, desc, up, name, body, crumb="", js=("majors",)):
        css = "".join(f'<link rel="stylesheet" href="{up}css/{c}.css?v={ver(f"css/{c}.css")}"/>\n' for c in ("majors",))
        return "".join([head(title, desc, up, name, crumb).replace("</head>", css + "</head>", 1), header(up, "start"), body,
                        footer(up).replace("</body>", "".join(f'<script src="{up}js/{j}.js?v={ver(f"js/{j}.js")}"></script>\n' for j in js) + "</body>", 1)])
    crumb = lambda n, h: search_text.crumbs(("100 college majors", "majors.html"), (n, h))
    out = {"majors.html": page(f"How AI is changing 100 college majors{SUFFIX}", "A free guide for students who haven\u2019t chosen a major. Guess who does each job, play a quick game, see what it pays and find one free thing to try.", "", "Majors guide", majors.hub_body(), js=("majors", "majors-tools")),
           majors.COMPARE: page(f"Compare two college majors side by side{SUFFIX}", "Put two of 100 college majors side by side: what you study, what AI is doing, the jobs, the pay and one free thing to try.", "../", "Compare two majors", majors.compare_body(), crumb("Compare two majors", majors.COMPARE), js=("majors-tools",)),
           majors.CHALLENGE: page(f"The three-major challenge{SUFFIX}", "Pick one college major you like, one you\u2019re curious about and one you\u2019ve never heard of. Then print a card to show your counselor.", "../", "Three-major challenge", majors.challenge_body(), crumb("Three-major challenge", majors.CHALLENGE), js=("majors-tools",)),
           majors.COUNSELORS: page(f"AI and college majors: one page for counselors{SUFFIX}", "For school counselors: a 15-minute conversation about AI and choosing a major, and what to watch for.", "../", "Majors guide for counselors", majors.counselors_body(), crumb("For counselors", majors.COUNSELORS)),
           majors.METHOD: page(f"How we made the guide to 100 majors{SUFFIX}", "Where the facts in our guide to AI and college majors come from, and what to be careful about.", "../", "Majors guide method", majors.method_body(), crumb("How we made this guide", majors.METHOD))}
    started.check([g["slug"] for g in gs] if isinstance(gs, list) else list(gs), {c["slug"] for c in careers.CAREERS}, {t["g"] for t in majors.tiles()}, {p["id"] for p in majors.plan_list()})
    for p in majors.plan_list():
        out[majors.plan_href(p)] = page(f"{p['seo']}{SUFFIX}", f"{p['a']} {p['b']}", "../", f"Plan {p['name']}", majors.plan_body(p), crumb(p["name"], majors.plan_href(p)))
    for m in majors.all_majors():
        out[majors.href(m)] = page(f"{m['name']} major: AI, careers and pay{SUFFIX}", f"{majors.plain_text(m['take'])} A guessing game, what the jobs pay and one free thing to try.", "../", f"Major {m['name']}",
                                   majors.major_body(m), crumb(m["name"], majors.href(m)))
    return out

def guest_desc(g, ep):
    n = teach_this.length(ep)
    parts = ["the guest\u2019s career path"] + (["the transcript"] if transcripts.has(g) else []) + (["a free lesson"] if g["slug"] in lessons.LESSONS else [])
    listed = parts[0] if len(parts) == 1 else ", ".join(parts[:-1]) + " and " + parts[-1]
    return f"{search_text.on_topic(g)}: {'an' if n in (8, 11, 18) else 'a'} {f'{n}-minute ' if n else ''}podcast interview for students, with {listed}."

def plain(text):
    """A page without its ?v= numbers, so a new stylesheet alone doesn\u2019t count as a change"""
    return re.sub(r"\?v=[0-9a-f]{10}", "", text)

def update_sitemap(pages, before):
    # List every page in sitemap.xml. A page's date moves only when this build changed the page.
    p = OUT / "sitemap.xml"; s = p.read_text(encoding="utf-8"); today = datetime.date.today()
    for rel in pages:
        loc = f"<loc>{SITE}/" + ("" if rel == "index.html" else urllib.parse.quote(rel)) + "</loc>"
        if loc not in s:
            s = s.replace("</urlset>", f"  <url>{loc}<lastmod>{today}</lastmod></url>\n</urlset>")
        elif plain((OUT / rel).read_text(encoding="utf-8")) != before.get(rel):
            s = re.sub(re.escape(loc) + r"<lastmod>[^<]*</lastmod>", f"{loc}<lastmod>{today}</lastmod>", s)
    p.write_text(s, encoding="utf-8")

def families_page(gs):
    return "".join([head(f"Talking with your teen about AI and careers{SUFFIX}", "For parents and families: a first episode to try, three questions to ask, and what to know about cost, ads, privacy and heavier topics.", "", "Families page"),
        header("", "families"), families.body(SERIES, gs, guest_href, guest_pick.by_interest(SERIES, turn(gs), lambda g: teach_this.length(g["episode"]), guest_href, series_href, lambda g: g.get("year", YEAR) == YEAR and (g["q"], g["ep"]) in BEFORE)), footer("")])

def counselors_page(eps, gs):
    return "".join([head(f"Career counseling activities for high school students{SUFFIX}", "Free for school counselors: a 15-minute one-on-one, a 25-minute group lesson, a career day kit, the ASCA standards they support and a note for families.", "", "Counselors page"),
        header("", "counselors"), counselors.body(SERIES, turn(gs), guest_href), footer("")])

def clip_page(eps, gs):
    return "".join([head(f"Short podcast clips for class, with discussion questions{SUFFIX}", "Short parts of our interviews to play in class, each with a start time and one question to ask.", "", "Clip guide"),
        header("", "teach"), clip_guide.body(SERIES, eps, gs, q_icon, guest_href), footer("")])

def lessons_page(gs):
    return "".join([head(f"AI lesson plans for high school: {len(lessons.LESSONS)} free career lessons{SUFFIX}", f"{len(lessons.LESSONS)} free lesson plans on AI and careers, 45 or 50 minutes each: a teacher pack, a student worksheet and printed clips, in PDF and Word.", "", "Lessons"),
        header("", "teach"), lessons.body(SERIES, gs, q_icon, guest_href), footer("")])

def lesson_page(g, gs):
    L = lessons.LESSONS[g["slug"]]; rel = lessons.href(g["slug"])
    return "".join([head(lesson_pages.title(L), lesson_pages.desc(L), "../", f"Lesson {g['name']}", search_text.crumbs(("Lessons", "lessons.html"), (lessons.text(L["title"]), rel))),
        header("../", "teach"), lesson_pages.body(g, gs, SERIES, guest_href), footer("../")])

def transcript_page(g):
    up = "../"
    return "".join([head(f"Transcript: {g['name'] if g.get('recap') else search_text.on_topic(g)}{SUFFIX}",
                         f"Read the full {'recap of ' + SERIES[g['q']]['title'] if g.get('recap') else 'interview with ' + search_text.on_topic(g)}, from the student podcast Paths of Curiosity in an AI World.", up, f"Transcript {g['name']}",
                         search_text.crumbs(("Transcripts", "transcripts.html"), (g["name"], transcripts.href(g)))),
        header(up, "episodes"), transcripts.page_body(g, SERIES, listen_btns(g["episode"])), footer(up)])

def transcripts_page(gs, eps):
    return "".join([head(f"Interview transcripts on AI and careers{SUFFIX}", "Full transcripts of the Year 1 interviews and recaps from Paths of Curiosity in an AI World.", "", "Transcripts"),
        header("", "episodes"), transcripts.list_body(gs + transcripts.recaps(eps, SERIES), SERIES, q_icon), footer("")])

def topic_finder_page(questions):
    return "".join([head(f"Questions about AI, answered by experts{SUFFIX}", "Search a question about AI, like \u201cCan AI be fair?\u201d, and read what each of our guests said about it, linked to the transcripts.", "", "Topic finder"),
        header("", "episodes"), topic_finder.body(questions, ver), footer("")])

def question_page(q, questions, gs):
    up = "../"
    return "".join([head(f"{q['question']}{SUFFIX}", f"{q['question']} Read what {len(q['quotes'])} guests on Paths of Curiosity in an AI World said, in their own words.", up, f"Question {q['slug']}",
                         search_text.crumbs(("Topic finder", "topic-finder.html"), (q["question"], topic_finder.href(q)))),
        header(up, "episodes"), topic_finder.question_body(q, questions, gs), footer(up)])

def feedback_page():
    return "".join([head("Classroom feedback \u00b7 Paths of Curiosity in an AI World", "Used Paths of Curiosity with students? Tell Acadia and Alora how it went.", "", "Classroom feedback"),
        header("", "feedback"), f'''<main id="main">
<div class="hero"><div class="wrap">
  <p class="eyebrow">For educators</p>
  <h1>Used it with students?</h1>
  <p class="lede">Tell us how it went, so we know what to make next. Please leave out students\u2019 names.</p>
</div></div>
<section aria-label="Feedback form"><div class="wrap"><div class="feedback">
{(HERE / "feedback_form.html").read_text(encoding="utf-8")}</div></div></section>
</main>''', footer("")])

# ---------- home page: 2027 season and Year 1 blocks (between markers in index.html) ----------
def home_card(ep, g, cls, label):
    name = e(strip_tags(ep["guest"]))
    if g: name = f'<a href="{guest_href(g)}" class="ep-guest-name">{name}</a>'
    return f'''<div class="episode-card {cls}">
        <div class="ep-number">{label}</div>
        <h3 class="ep-guest">{name}</h3>
        <div class="ep-title">{e(role_of(ep))}</div>
        <div class="ep-focus">{e(strip_tags(ep["focus"]))}</div>
        <div class="ep-listen">{home_btns(ep)}</div>
      </div>'''

def home_season_block(eps, gs, nxt, ngs):
    by = {(g["q"], g["ep"]): g for g in gs}
    # Featured 2027 episode: the newest one out, or the first one before the season starts
    feat = ([x for x in nxt if x["listen"]] or nxt[:1])[-1]
    when = f' \u00b7 {out_date(feat)}' if feat.get("release") else ""
    feat_guest = {(g["q"], g["ep"]): g for g in ngs}.get((feat["q"], feat["ep"]))
    last = [x for x in eps if x["listen"]][-1]
    tag = "Latest from Year 1" if any(x["listen"] for x in nxt) else "Newest episode"
    first, rest = NEXT["title"].split(" ", 1)
    cards = "".join(f'''
      <a class="series-card" href="{series_href(q)}">
        <span class="series-q"><span class="series-icon" aria-hidden="true">{q_icon(q, 20)}</span>Q{q} \u00b7 {YEAR}</span>
        <span class="series-title">{e(s["title"])}</span>
        <span class="series-sub">{e(s["sub"])}</span>
      </a>''' for q, s in SERIES.items())
    return f'''<section id="about">
  <div class="section-inner season-grid">
    <div>
      <div class="section-label">Year 2 \u00b7 {NEXT_YEAR} season</div>
      <h2>{e(first)} <em>{e(rest)}</em></h2>
      <div class="section-divider"></div>
      <p class="section-desc">Six people in one field tell us what their jobs are like and how AI is changing them. New episodes come out on the first and third Tuesday of each month.</p>
      <div class="roadmap-subscribe-row">
        <a href="https://open.spotify.com/show/58n7fUm5FexHf7BQMmlQ4A" class="btn-listen btn-spotify" target="_blank" onclick="trackEvent('Main Series','follow-spotify')">\u266b Follow on Spotify</a>
        <a href="https://podcasts.apple.com/us/podcast/paths-of-curiosity-in-an-ai-world/id1867335577" class="btn-listen btn-apple" target="_blank" onclick="trackEvent('Main Series','subscribe-apple')">\u266b Follow on Apple</a>
        <a href="https://www.youtube.com/@PathsofCuriosity" class="btn-listen btn-youtube" target="_blank" onclick="trackEvent('Main Series','watch-youtube')">\u25b6 Subscribe on YouTube</a>
      </div>
    </div>
    {home_card(feat, feat_guest, "season-card", f"Episode {feat['ep']:02d}{when}")}
  </div>
</section>

<section id="episodes">
  <div class="section-inner">
    <div class="section-label" style="color:var(--cobalt);">Listen now</div>
    <h2>Year 1: the <em>{YEAR} season</em></h2>
    <p class="explore-desc">Four series and {len(gs)} guests. Not sure where to start? {pick_line(gs)}</p>
    <div class="series-grid">{cards}
    </div>
    {home_card(last, by.get((last["q"], last["ep"])), "latest", f"{tag} \u00b7 Q{last['q']} {YEAR}")}
    <div class="explore-links">
      <a href="year-1.html#guests" class="explore-btn solid">Meet the {len(gs)} guests</a>
      <a href="episodes.html" class="explore-btn">All episodes</a>
    </div>
  </div>
</section>'''

def update_home(eps, gs, nxt, ngs):
    import re
    p = OUT / "index.html"; s = p.read_text(encoding="utf-8")
    new, n = re.subn(r"(<!-- home-season:start[^>]*-->\n).*?(<!-- home-season:end -->)", lambda m: m[1] + home_season_block(eps, gs, nxt, ngs) + "\n" + m[2], s, flags=re.S)
    new = re.sub(r"<title>.*?</title>\n(<script type=\"application/ld\+json\">.*?</script>\n)?", lambda m: f"<title>{e(search_text.HOME_TITLE)}</title>\n{search_text.site_name()}", new, count=1, flags=re.S)
    if n != 1: sys.exit("index.html: home-season markers not found, home page not updated")
    p.write_text(new, encoding="utf-8")

if __name__ == "__main__":
    eps = episodes(); gs = guests(); nxt = next_episodes(); ngs = next_guests()
    live = gs + released_next_guests()  # everyone whose episode is out: career library, career quiz and search
    if "--clip-guide-print" in sys.argv:  # used by tools/teach/render_clip_guide.js
        print(clip_guide.print_html(SERIES, eps, gs, qr_svg, LICENSE)); sys.exit()
    explore.sync(OUT, ver)
    import map_jobs; map_jobs.sync(OUT)
    light_view.run(OUT)  # the light view's colors, at the end of each style sheet
    listed = list(link_previews.cards())
    before = {rel: plain((OUT / rel).read_text(encoding="utf-8")) for rel in listed if (OUT / rel).exists()}
    for d in ("guests", "path-finder", "series", "topics", "transcripts", "careers", "questions", "majors"): (OUT / d).mkdir(exist_ok=True)
    for g in gs + ngs:
        (OUT / "guests" / f"{g['slug']}.html").write_text(guest_page(g, gs + ngs), encoding="utf-8")
        if transcripts.has(g):
            (OUT / transcripts.href(g)).write_text(transcript_page(g), encoding="utf-8")
        if g["has_pf"]:
            (OUT / "path-finder" / f"{pf_stem(g)}.html").write_text(card_html(g, False), encoding="utf-8")
            (OUT / "path-finder" / f"{pf_stem(g)}_low-ink.html").write_text(card_html(g, True), encoding="utf-8")
    recaps = transcripts.recaps(eps, SERIES)
    for r in recaps:
        (OUT / transcripts.href(r)).write_text(transcript_page(r), encoding="utf-8")
    for q in SERIES:
        (OUT / "series" / f"{YEAR}-q{q}.html").write_text(series_page(q, eps, gs), encoding="utf-8")
        (OUT / "topics" / f"{SERIES[q]['topic']}.html").write_text(topic_page(q, eps, gs), encoding="utf-8")
    (OUT / "episodes.html").write_text(episodes_page(eps, gs, nxt, ngs), encoding="utf-8")
    (OUT / "bookshelf.html").write_text(bookshelf_page(gs, turn(gs), SERIES, head, header, footer, guest_href, link_for, q_icon, ver), encoding="utf-8")
    (OUT / next_href()).write_text(next_series_page(nxt, ngs), encoding="utf-8")
    (OUT / "year-1.html").write_text(year1_page(gs), encoding="utf-8")
    (OUT / "about.html").write_text(about_page(), encoding="utf-8")
    (OUT / "teach-this.html").write_text(teach_page(gs), encoding="utf-8")
    (OUT / "families.html").write_text(families_page(gs), encoding="utf-8")
    (OUT / "counselors.html").write_text(counselors_page(eps, gs), encoding="utf-8")
    (OUT / "clip-guide.html").write_text(clip_page(eps, gs), encoding="utf-8")
    (OUT / "lessons.html").write_text(lessons_page(gs), encoding="utf-8")
    (OUT / "lessons").mkdir(exist_ok=True)
    for g in gs:
        if g["slug"] in lessons.LESSONS: (OUT / lessons.href(g["slug"])).write_text(lesson_page(g, gs), encoding="utf-8")
    (OUT / "transcripts.html").write_text(transcripts_page(gs, eps), encoding="utf-8")
    questions = topic_finder.load(gs)
    (OUT / topic_finder.INDEX).write_text(topic_finder.index(live, questions), encoding="utf-8")
    (OUT / "topic-finder.html").write_text(topic_finder_page(questions), encoding="utf-8")
    for q in questions:
        (OUT / topic_finder.href(q)).write_text(question_page(q, questions, gs), encoding="utf-8")
    (OUT / "start-here.html").write_text(start_page(gs), encoding="utf-8")
    (OUT / "feedback.html").write_text(feedback_page(), encoding="utf-8")
    for name in DOC_PAGES:
        (OUT / f"{name}.html").write_text(doc_page(name), encoding="utf-8")
    pages = {**career_pages(live), **major_pages()}
    for rel, page in pages.items():
        (OUT / rel).write_text(page, encoding="utf-8")
    (OUT / majors.WORDS).write_text(majors.words_json(), encoding="utf-8")
    (OUT / majors.PLANS_JSON).write_text(majors.plans_json(), encoding="utf-8")
    (OUT / "career-quiz.html").write_text(quiz_page(live), encoding="utf-8")
    for rel in visitor_pages.PAGES: (OUT / rel).write_text(visitor_page(rel), encoding="utf-8")
    (OUT / "games.html").write_text(games_page(gs), encoding="utf-8")
    update_home(eps, gs, nxt, ngs)
    link_previews.add_tags(OUT, ver)
    update_sitemap(listed, before)
    print(len(gs + ngs), "guests,", sum(g["has_pf"] for g in gs + ngs), "Path Finders")
    jobs = guest_pick.todo(new_guests(), nxt)
    if jobs: print("\nTO DO, so new guests get their turn (how: guest_pick.py):\n" + "\n".join("  - " + j for j in jobs))
