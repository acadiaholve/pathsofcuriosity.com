"""Build guest pages, Path Finders, series pages, All episodes and Guest Bookshelf into the site repo.

Usage: python3 -I build_site.py /path/to/repo
Then render the Path Finder PDFs with render_pdfs.js.
"""
import html, pathlib, sys, urllib.parse
import qrcode, qrcode.image.svg
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from site_data import SERIES, YEAR, CURRENT_Q, episodes, guests
from quarter_icons import icon as q_icon

OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
SITE = "https://pathsofcuriosity.com"
e = html.escape
# Bump when css/pages.css or js/pages.js change, so browsers fetch the new files right away
ASSET_V = "20261220b"
LICENSE = "\u00a9 2026 Paths of Curiosity in an AI World \u00b7 Created by Acadia &amp; Alora Holve \u00b7 CC BY-NC-SA 4.0"
WC = "https://search.worldcat.org/search?q="

ICONS = {
    "spark": '<path d="M12 2.5l2.2 7.3 7.3 2.2-7.3 2.2L12 21.5l-2.2-7.3L2.5 12l7.3-2.2z"/>',
    "fork": '<path d="M12 22v-9M12 13L5 4M12 13l7-9M5 4v4M5 4h4M19 4v4M19 4h-4"/>',
    "detour": '<path d="M5 21V11a6 6 0 0 1 12 0v6M13 13.5l4 4 4-4"/>',
    "leap": '<path d="M4 20L20 4M9 4h11v11"/>',
    "today": '<path d="M12 22s7-6.6 7-12a7 7 0 0 0-14 0c0 5.4 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/>',
}
def icon(k):
    return f'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{ICONS[k]}</svg>'

def qr_svg(url):
    s = qrcode.make(url, image_factory=qrcode.image.svg.SvgPathImage, box_size=10, border=2).to_string(encoding="unicode")
    return s[s.find("<svg"):]

def pf_stem(g): return f"q{g['q']}-{g['ep']:02d}-{g['slug']}"
def num(g): return f"Q{g['q']} #{g['ep']}"
def series_href(q, up=""): return f"{up}series/{YEAR}-q{q}.html"
def guest_href(g, up=""): return f"{up}guests/{g['slug']}.html"
def link_for(item):
    return item.get("url") or WC + urllib.parse.quote_plus(item["q"])

# ---------- Path Finder card (4x6, front + back) ----------
CARD_CSS = '''@page { size: 4in 6in; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body { background: #555; }
body { font-family: 'DM Sans', Arial, sans-serif; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.card { width: 4in; height: 6in; padding: 0.28in 0.3in 0.24in; position: relative; overflow: hidden; display: flex; flex-direction: column; margin: 16px auto; break-after: page; }
.color .card { background: #081e6a; color: #e8f0fa; }
.lowink .card { background: #fff; color: #000; }
.top { display: flex; justify-content: space-between; align-items: center; font-size: 12pt; font-weight: 700; }
.num { border: 1.5pt solid currentColor; border-radius: 999px; padding: 1pt 8pt; font-size: 12pt; }
.color .num, .color .brand span { color: #e8b84b; }
h1 { font-family: 'Playfair Display', Georgia, serif; font-weight: 900; font-size: 25pt; line-height: 1.05; margin-top: 0.16in; }
h1.long { font-size: 22pt; }
.role { font-size: 12pt; line-height: 1.25; margin-top: 4pt; }
.color .role { color: #c6cfe6; }
ol { list-style: none; margin-top: 0.14in; flex: 1; display: flex; flex-direction: column; gap: 11pt; }
li { display: flex; gap: 9pt; align-items: flex-start; position: relative; }
li:not(:last-child)::after { content: ""; position: absolute; left: 12.75pt; top: 27pt; bottom: -11pt; border-left: 1.5pt dashed currentColor; opacity: .6; }
.color li::after { border-color: #e8b84b; opacity: 1; }
.node { flex: none; width: 27pt; height: 27pt; border-radius: 50%; border: 1.5pt solid currentColor; display: grid; place-items: center; }
.color .node { background: #081e6a; border-color: #e8b84b; color: #e8b84b; }
.lowink .node { background: #fff; }
.ic { width: 16pt; height: 16pt; }
li b { font-size: 12pt; display: block; line-height: 1.2; }
.color li b { color: #e8b84b; }
li p { font-size: 12pt; line-height: 1.28; }
.foot { font-size: 9pt; margin-top: 0.12in; padding-top: 5pt; border-top: 0.75pt solid currentColor; }
.color .foot { color: #c6cfe6; border-color: rgba(232,240,250,.35); }
h2 { font-size: 12pt; font-weight: 700; margin-top: 0.12in; }
.color h2 { color: #e8b84b; }
blockquote { font-family: 'Playfair Display', Georgia, serif; font-size: 13pt; line-height: 1.3; margin-top: 4pt; }
.back p { font-size: 12pt; line-height: 1.28; margin-top: 3pt; }
.listen { display: flex; gap: 10pt; align-items: center; margin-top: auto; padding-top: 0.12in; }
.qr { flex: none; width: 0.95in; height: 0.95in; background: #fff; padding: 2pt; border-radius: 4pt; }
.lowink .qr { border: 0.75pt solid #000; }
.qr svg { width: 100%; height: 100%; display: block; }
.listen p { font-size: 12pt; line-height: 1.25; margin: 0; }
.listen strong { display: block; }
.back .lic { font-size: 9pt; line-height: 1.3; margin-top: 0.1in; }
.color .back .lic { color: #c6cfe6; }
@media print { html, body { background: none; } .card { margin: 0; } }'''

def card_html(g, lowink):
    page = f"{SITE}/guests/{g['slug']}.html?src=pathfinder"
    stops = "".join(f'<li><span class="node">{icon(k)}</span><div><b>{e(l)}</b><p>{e(c)}</p></div></li>' for l, k, c, _ in g["stops"])
    s = SERIES[g["q"]]
    pron = {"he": "His", "she": "Her"}[g["he"]]
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"/>
<title>Path Finder {num(g)}: {e(g['name'])}{' (low-ink)' if lowink else ''}</title>
<link rel="stylesheet" href="../fonts/fonts.css"/>
<style>{CARD_CSS}</style></head>
<body class="{'lowink' if lowink else 'color'}">
<section class="card front" aria-label="Front">
  <div class="top"><span class="brand">Path <span>Finder</span></span><span class="num">{num(g)}</span></div>
  <h1{' class="long"' if len(g['name']) > 17 else ''}>{e(g['name'])}</h1>
  <p class="role">{e(g['role_short'])}</p>
  <ol>{stops}</ol>
  <div class="foot">Q{g['q']} {YEAR} \u00b7 {e(s['title'])}</div>
</section>
<section class="card back" aria-label="Back">
  <div class="top"><span class="brand">Path <span>Finder</span></span><span class="num">{num(g)}</span></div>
  <h2>{e(g['advice_label'])}</h2>
  <blockquote>\u201c{e(g.get('advice_card') or g['advice'])}\u201d</blockquote>
  <h2>Big idea: {e(g['big_idea'][0])}</h2>
  <p>{e(g['big_idea'][1])}</p>
  <h2>Try this</h2>
  <p>{e(g['try_this'])}</p>
  <div class="listen"><div class="qr" role="img" aria-label="QR code to {e(g['short'])}\u2019s guest page">{qr_svg(page)}</div>
    <p><strong>Hear the full episode</strong>{pron} books, picks and all six Q{g['q']} Path Finders at pathsofcuriosity.com</p></div>
  <p class="lic">{LICENSE}</p>
</section>
</body></html>'''

# ---------- shared page chrome ----------
def head(title, desc, up, page):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1.0"/>
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}"/>
<link rel="icon" href="{up}favicon.png" type="image/png"/>
<link rel="apple-touch-icon" href="{up}apple-touch-icon.png"/>
<link rel="stylesheet" href="{up}fonts/fonts.css"/>
<link rel="stylesheet" href="{up}css/pages.css?v={ASSET_V}"/>
<style>/* Menu layout inline too, so it never depends on a cached stylesheet */
.nav-links{{display:flex;align-items:center;list-style:none;margin:0;padding:0}}
@media (max-width:900px){{.nav-links{{display:none}}.site-nav.menu-open .nav-links{{display:flex;flex-direction:column;align-items:flex-start}}}}</style>
</head>
<body data-page="{e(page)}">
<a class="skip-link" href="#main">Skip to main content</a>
'''

def header(up, current=None):
    # Same menu as the home page (Acadia, Dec 20): logo mark, same links, Contact button, phone menu
    items = [("Roadmap", f"{up}index.html#about", "roadmap"), ("Episodes", f"{up}episodes.html", "episodes"),
             ("Resources", f"{up}index.html#resources", "res"), ("Bookshelf", f"{up}bookshelf.html", "bookshelf"),
             ("Teach This", f"{up}index.html#educators", "teach"), ("About Us", f"{up}index.html#about-us", "about"),
             ("Press", f"{up}press.html", "press")]
    if current in ("series", "topics", "guest"):
        current = "episodes"
    links = "".join(f'<li><a href="{h}"{" aria-current=\"page\"" if k == current else ""}>{t}</a></li>' for t, h, k in items)
    return f'''<header class="site"><nav class="site-nav" aria-label="Main">
  <a href="{up}index.html" class="nav-logo"><span class="nav-logo-mark" aria-hidden="true">P\u2197C</span><span class="nav-title">Paths of <span>Curiosity</span></span></a>
  <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="nav-links" aria-label="Open menu"><span></span><span></span><span></span></button>
  <ul class="nav-links" id="nav-links">{links}<li><a href="{up}index.html#contact" class="nav-cta">Contact</a></li></ul>
</nav></header>
'''

def footer(up):
    return f'''<footer class="site"><div class="footer-inner">
  <div class="footer-left">
    <p class="footer-title">Paths of <span>Curiosity</span> in an AI World</p>
    <p>{LICENSE}</p>
  </div>
  <div class="footer-links"><a href="{up}index.html#about">Roadmap</a><a href="{up}episodes.html">All episodes</a><a href="{up}bookshelf.html">Guest Bookshelf</a><a href="{up}index.html#resources">Resources</a><a href="{up}index.html#educators">Teach This</a><a href="{up}press.html">Press</a><a href="mailto:pathsofcuriosity@gmail.com">Email us</a><a href="{up}privacy.html">Privacy</a><a href="{up}accessibility.html">Accessibility</a></div>
</div></footer>
<script src="{up}js/pages.js?v={ASSET_V}"></script>
</body>
</html>
'''

def listen_btns(ep, cls="btn"):
    if not ep["listen"]:
        return f'<span class="{cls} soon">Coming soon</span>'
    return "".join(f'<a class="{cls}" href="{e(u)}" data-ep="{e(ep["data_ep"])}" data-platform="{ {"Spotify": "spotify", "Apple Podcasts": "apple", "YouTube": "youtube"}[k] }">{k}</a>' for k, u in ep["listen"].items())

def strip_tags(s):
    import re
    return html.unescape(re.sub(r"<[^>]+>", "", s))

def role_of(ep):
    # ep-title may hold "(at recording)<span class=ep-now>Now ...</span>"
    t = ep["title"] or ""
    return strip_tags(t.split('<span class="ep-now">')[0]).replace(" (at recording)", "")

# ---------- guest page ----------
def guest_page(g, all_guests):
    up = "../"
    ep = g["episode"]; s = SERIES[g["q"]]; q = g["q"]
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
    out = [head(f"{g['name']} \u00b7 Paths of Curiosity in an AI World",
                f"{g['name']} on Paths of Curiosity in an AI World: career path, episode links, books by {g['short']} and {pron[1]} picks for students.",
                up, f"Guest {g['name']}"), header(up, "guest")]
    out.append(f'''<main id="main">
<div class="hero{' has-photo' if photo else ''}"><div class="wrap">{photo}<div class="hero-text">
  <p class="eyebrow"><a href="../{series_href(q)}" style="color:inherit">Q{q} {YEAR} \u00b7 {e(s['title'])}</a> \u00b7 Episode {g['ep']}</p>
  <h1>{e(g['name'])}{fn} <span class="creds">{e(g['creds'])}</span></h1>
  <p class="role">{e(role_of(ep))}<small>Role when we recorded</small></p>
  {now}
  <p class="lede" style="margin-top:18px">{e(hook)}</p>
  {fam}
  <div class="btns" aria-label="Listen to the episode">{listen_btns(ep)}</div>
</div></div></div>''')
    if g.get("key_quote"):
        out.append(f'''<section class="band alt" aria-label="Key quote"><div class="wrap">
  <blockquote><p>\u201c{e(g['key_quote'])}\u201d</p></blockquote><p>{e(g['short'])}</p>
</div></section>''')
    if g["has_pf"]:
        stops = "".join(f'<li><span class="node">{icon(k)}</span><div><h3>{e(l)}</h3><p>{e(w or c)}</p></div></li>' for l, k, c, w in g["stops"])
        base = f"../path-finder/{pf_stem(g)}"
        out.append(f'''<section aria-labelledby="pf"><div class="wrap">
  <h2 id="pf">Path Finder <span class="tag">{num(g)}</span></h2>
  <p>How {e(g['short'])} got from first spark to today, in four stops.</p>
  <ol class="path">{stops}</ol>
  <div class="trio">
    <div><h3>{e(g['advice_label'])}</h3><p>\u201c{e(g['advice'])}\u201d</p></div>
    <div><h3>Big idea: {e(g['big_idea'][0])}</h3><p>{e(g['big_idea'][1])}</p></div>
    <div><h3>Try this</h3><p>{e(g['try_this'])}</p></div>
  </div>
  <div class="dl">
    <a class="btn gold" href="{base}.pdf" data-track="Path Finder {num(g)}|download-color">Print Path Finder (color PDF)</a>
    <a class="btn" href="{base}_low-ink.pdf" data-track="Path Finder {num(g)}|download-lowink">Printer-friendly low-ink PDF</a>
    <p>4 \u00d7 6 inches, front and back. Print double-sided and flip on the long edge. Collect all six from Q{q}. Free to share for teaching (CC BY-NC-SA 4.0).</p>
  </div>
</div></section>''')
    if g["bio"]:
        out.append(f'''<section aria-labelledby="about"><div class="wrap">
  <h2 id="about">About {e(g['short'])}</h2>{''.join(f'<p>{e(p)}</p>' for p in g['bio'])}
</div></section>''')
    made = g["books_by"] + g["made_by"]
    if made:
        kinds = ("Books" if g["books_by"] else "") + (" and podcasts" if g["books_by"] and g["made_by"] else ("Podcasts" if g["made_by"] else ""))
        items = "".join(f'''<li class="card"><p class="num">{e(b.get('kind', 'Book'))}</p><h3>{e(b['title'])}</h3><p class="meta">{e(b['meta'])}</p>{f"<p>{e(b['about'])}</p>" if b.get('about') else ''}<a class="more" href="{e(link_for(b))}">{'Find it at a library' if 'q' in b else 'Listen'}</a></li>''' for b in made)
        out.append(f'''<section aria-labelledby="by"><div class="wrap">
  <h2 id="by">{kinds} by {e(g['name'])}</h2>
  <p>Want more of {e(g['short'])}\u2019s thinking? Start here. Most public libraries can get books for free, even ones they don\u2019t have on the shelf.</p>
  <ul class="grid">{items}</ul>
</div></section>''')
    if g["recommended"] or g["recommended_note"]:
        items = "".join(f'''<li class="card"><p class="num">{e(r['kind'])}</p><h3>{e(r['title'])}</h3><p class="meta">{e(r['meta'])}</p><a class="more" href="{e(link_for(r))}">{'Find it at a library' if 'q' in r else 'Open'}</a></li>''' for r in g["recommended"])
        out.append(f'''<section aria-labelledby="rec"><div class="wrap">
  <h2 id="rec">Recommended by {e(g['name'])}</h2>
  {f"<p>{e(g['recommended_note'])}</p>" if g['recommended_note'] else ''}
  {f'<ul class="grid">{items}</ul>' if items else ''}
</div></section>''')
    res = "".join(f'<li><a class="btn" href="../{h}" data-track="{e(n)}|view">Q{q} {e(t)}</a></li>' for t, h, n in s["res"])
    others = [o for o in all_guests if o["q"] == q and o["slug"] != g["slug"]]
    oth = "".join(f'<li><a class="btn" href="{o["slug"]}.html">{e(o["name"])}</a></li>' for o in others)
    out.append(f'''<section aria-labelledby="more"><div class="wrap">
  <h2 id="more">Keep exploring</h2>
  <ul class="btns" style="list-style:none">{res}<li><a class="btn gold" href="../bookshelf.html">Guest Bookshelf</a></li></ul>
  <h3 style="margin-top:28px">More guests from <a href="../{series_href(q)}">Q{q}: {e(s['title'])}</a></h3>
  <ul class="btns" style="list-style:none">{oth}</ul>
</div></section>
</main>''')
    out.append(footer(up))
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
    more = f'<a class="more" href="{guest_href(g, up)}">Guest page{" and Path Finder" if g["has_pf"] else ""}</a>' if g else ""
    tag = f'<span class="tag">{e(strip_tags(ep["tag"]))}</span>' if ep["tag"] else ""
    return f'''<li class="card" data-q="q{ep['q']}"><p class="num">{label}</p><h3>{name}</h3><p class="meta">{e(role)}{" (at recording)" if g and g["now"] else ""}</p>{now}{tag}<p>{e(strip_tags(ep['focus'] or ''))}</p>{more}<div class="btns">{listen_btns(ep)}</div></li>'''

def series_page(q, eps, gs):
    up = "../"; s = SERIES[q]
    by = {(g["q"], g["ep"]): g for g in gs}
    cards = "".join(ep_card(ep, by.get((q, ep["ep"])), up) for ep in eps if ep["q"] == q)
    qnav = "".join(f'<a class="btn" href="{YEAR}-q{n}.html"{" aria-current=\"page\"" if n == q else ""}>Q{n} \u00b7 {e(SERIES[n]["short"])}</a>' for n in SERIES)
    res = "".join(f'<li><a class="btn" href="../{h}" data-track="{e(n)}|view">{e(t)}</a></li>' for t, h, n in s["res"])
    pf = [g for g in gs if g["q"] == q and g["has_pf"]]
    pfl = "".join(f'<li><a class="btn" href="../path-finder/{pf_stem(g)}.pdf" data-track="Path Finder {num(g)}|download-color">{num(g)} {e(g["name"])}</a></li>' for g in pf)
    pfl_low = "".join(f'<a href="../path-finder/{pf_stem(g)}_low-ink.pdf" data-track="Path Finder {num(g)}|download-lowink">{num(g)}</a>{" \u00b7 " if i < len(pf) - 1 else ""}' for i, g in enumerate(pf))
    pf_block = (f'''<h3 style="margin-top:28px">Path Finders: collect all six</h3><p>Printable 4 \u00d7 6 cards that trace each guest\u2019s career path.</p><ul class="btns" style="list-style:none">{pfl}</ul><p style="margin-top:12px">Printer-friendly low-ink versions: {pfl_low}</p>'''
                if pf else '')
    fam = f'<p class="note" id="family-note"><span aria-hidden="true">* </span>{e(s["family"])}</p>' if s.get("family") else ""
    return "".join([head(f"Q{q} {YEAR}: {s['title']} \u00b7 Paths of Curiosity in an AI World", f"Q{q} {YEAR} of Paths of Curiosity in an AI World: {s['desc']}", up, f"Series Q{q}"),
        header(up, "series"),
        f'''<main id="main">
<div class="hero"><div class="wrap">
  <div class="q-tile" aria-hidden="true">{q_icon(q, 30)}</div>
  <p class="eyebrow">Year 1 \u00b7 Q{q} {YEAR} \u00b7 {e(s['status'])}</p>
  <h1>{e(s['title'])}</h1>
  <p class="lede">{e(s['sub'])}. {e(s['desc'])}</p>
  {fam}
  <nav class="qnav" aria-label="Series">{qnav}<a class="btn" href="../episodes.html">All episodes</a></nav>
</div></div>
<section aria-labelledby="eps"><div class="wrap">
  <h2 id="eps">Episodes</h2>
  <ul class="grid">{cards}</ul>
</div></section>
<section class="band alt" aria-labelledby="res"><div class="wrap">
  <h2 id="res">Free resources for Q{q}</h2>
  <p>Print them or use them on screen.</p>
  <ul class="btns" style="list-style:none">{res}</ul>
  {pf_block}
</div></section>
</main>''', footer(up)])

def episodes_page(eps, gs):
    up = ""
    by = {(g["q"], g["ep"]): g for g in gs}
    blocks = ""
    for q, s in SERIES.items():
        cards = "".join(ep_card(ep, by.get((q, ep["ep"])), up, True) for ep in eps if ep["q"] == q)
        blocks += f'''<div class="series-block" data-q="q{q}"><h3 class="with-icon"><span class="q-tile sm" aria-hidden="true">{q_icon(q, 22)}</span><a href="{series_href(q)}">Q{q} \u00b7 {e(s['title'])}</a></h3><p class="meta" style="color:var(--gray)">{e(s['sub'])}</p><ul class="grid">{cards}</ul></div>'''
    filt = '<button class="btn" type="button" data-filter="all" aria-pressed="true">All topics</button>' + "".join(
        f'<button class="btn" type="button" data-filter="q{q}" aria-pressed="false">{e(s["title"])}</button>' for q, s in SERIES.items())
    n = len(eps)
    return "".join([head("All episodes \u00b7 Paths of Curiosity in an AI World", "Every episode of Paths of Curiosity in an AI World, grouped by year and series, with topic filters.", up, "All episodes"),
        header(up, "episodes"),
        f'''<main id="main">
<div class="hero"><div class="wrap">
  <p class="eyebrow">Every episode</p>
  <h1>All episodes</h1>
  <p class="lede">Every conversation so far, grouped by year and series. Pick a topic to see just that series.</p>
  <div class="filters" role="group" aria-label="Filter by topic">{filt}</div>
  <p id="filter-status" class="meta" role="status" data-noun="episodes" style="margin-top:10px">Showing {n} episodes.</p>
</div></div>
<section aria-labelledby="y1"><div class="wrap">
  <h2 id="y1">Year 1 \u00b7 {YEAR}</h2>
  {blocks}
</div></section>
<section aria-labelledby="y2"><div class="wrap">
  <h2 id="y2">Year 2 \u00b7 2027</h2>
  <p>Our next series starts January 5, 2027, with new episodes on the first and third Tuesday of each month.</p>
</div></section>
</main>''', footer(up)])

def bookshelf_page(gs):
    up = ""
    by_books, by_pods, recs = "", "", ""
    nb = nr = 0
    for g in gs:
        gl = f'<a href="{guest_href(g)}">{e(g["name"])}</a>'
        for b in g["books_by"]:
            nb += 1
            by_books += f'''<li class="card" data-q="q{g['q']}"><p class="num">Q{g['q']} \u00b7 Book by {gl}</p><h3>{e(b['title'])}</h3><p class="meta">{e(b['meta'])}</p><p>{e(b['about'])}</p><a class="more" href="{e(link_for(b))}">Find it at a library</a></li>'''
        for b in g["made_by"]:
            by_pods += f'''<li class="card" data-q="q{g['q']}"><p class="num">Q{g['q']} \u00b7 {e(b['kind'])} by {gl}</p><h3>{e(b['title'])}</h3><p class="meta">{e(b['meta'])}</p><a class="more" href="{e(link_for(b))}">Listen</a></li>'''
        for r in g["recommended"]:
            nr += 1
            recs += f'''<li class="card" data-q="q{g['q']}"><p class="num">Q{g['q']} \u00b7 Recommended by {gl}</p><p class="tag">{e(r['kind'])}</p><h3>{e(r['title'])}</h3><p class="meta">{e(r['meta'])}</p><a class="more" href="{e(link_for(r))}">{'Find it at a library' if 'q' in r else 'Open'}</a></li>'''
    filt = '<button class="btn" type="button" data-filter="all" aria-pressed="true">All topics</button>' + "".join(
        f'<button class="btn" type="button" data-filter="q{q}" aria-pressed="false">{e(s["title"])}</button>' for q, s in SERIES.items())
    return "".join([head("Guest Bookshelf \u00b7 Paths of Curiosity in an AI World", "Books written by Paths of Curiosity guests, and the books, podcasts and reading they recommend to students.", up, "Guest Bookshelf"),
        header(up, "bookshelf"),
        f'''<main id="main">
<div class="hero"><div class="wrap">
  <p class="eyebrow">Keep learning from our guests</p>
  <h1>Guest Bookshelf</h1>
  <p class="lede">Books our guests wrote, so you can learn more from each of them, plus the books, podcasts and reading they recommend for students.</p>
  <p class="note">Library links search WorldCat, which shows libraries near you. If yours doesn\u2019t have a book, ask about interlibrary loan. It\u2019s usually free.</p>
  <div class="filters" role="group" aria-label="Filter by topic">{filt}</div>
  <p id="filter-status" class="meta" role="status" data-noun="items" style="margin-top:10px">Showing {nb + nr + by_pods.count('<li')} items.</p>
</div></div>
<section aria-labelledby="by"><div class="wrap">
  <h2 id="by">Books by our guests</h2>
  <ul class="grid">{by_books}</ul>
  <h2 style="margin-top:40px">Podcasts our guests host</h2>
  <ul class="grid">{by_pods}</ul>
</div></section>
<section aria-labelledby="rec"><div class="wrap">
  <h2 id="rec">Recommended by our guests</h2>
  <p>We ask every guest what a curious student should read or listen to next. Q4 picks will be added after the full series is out.</p>
  <ul class="grid">{recs}</ul>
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
        sections += f'''<section aria-labelledby="run-{yr}-q{qq}"><div class="wrap">
  <p class="eyebrow">{yr} \u00b7 Q{qq} \u00b7 {e(ss['status'])}</p>
  <h2 id="run-{yr}-q{qq}">{e(ss['sub'])}</h2>
  <p>{e(ss['desc'])} <a href="../{series_href(qq)}">Series page with Path Finders</a></p>
  <ul class="grid">{cards}</ul>
  <h3 style="margin-top:28px">Free resources</h3>
  <ul class="btns" style="list-style:none">{res}</ul>
</div></section>'''
    fam = f'<p class="note" id="family-note"><span aria-hidden="true">* </span>{e(s["family"])}</p>' if s.get("family") else ""
    tnav = "".join(f'<a class="btn" href="{SERIES[n]["topic"]}.html"{" aria-current=\"page\"" if n == q else ""}>{e(SERIES[n]["short"])}</a>' for n in SERIES)
    return "".join([head(f"{s['title']} \u00b7 Paths of Curiosity in an AI World", f"Every Paths of Curiosity in an AI World series on {s['title']}: {s['areas']}.", up, f"Topic {s['short']}"),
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

# ---------- "Meet the guests" block on the home page (between markers in index.html) ----------
def home_guests_block(gs):
    cols = []
    for q, s in SERIES.items():
        items = "".join(
            f'<li><a href="{guest_href(g)}">{e(g["name"])}</a>'
            + ('<a class="fn" href="#family-note" aria-label="Family member, see note">*</a>' if g["family"] else "")
            + f'<span>{e(g["role_short"])}</span></li>'
            for g in sorted((g for g in gs if g["q"] == q), key=lambda g: g["ep"]))
        cols.append(f'<div class="guests-col"><h4><span class="q-tile-sm" aria-hidden="true">{q_icon(q, 18)}</span>Q{q} \u00b7 {e(s["short"])}</h4><ul>{items}</ul></div>')
    return ('<!-- guests-strip:start (generated by tools/guest-pages/build_site.py) -->\n'
            '<div class="meet-guests" id="guests">\n  <h3>Meet the guests</h3>\n'
            '  <p>Every guest has their own page with how they got where they are, their Path Finder card, their advice for students and the books they recommend.</p>\n'
            f'  <div class="guests-cols">{"".join(cols)}</div>\n'
            f'  <p class="family-note" id="family-note"><span aria-hidden="true">* </span>{e(SERIES[1]["family"])}</p>\n</div>\n<!-- guests-strip:end -->')

def update_home(gs):
    import re
    p = OUT / "index.html"; s = p.read_text(encoding="utf-8")
    new, n = re.subn(r"<!-- guests-strip:start.*?<!-- guests-strip:end -->", lambda m: home_guests_block(gs), s, flags=re.S)
    if n == 1: p.write_text(new, encoding="utf-8")
    else: print("index.html: guests-strip markers not found, home block not updated")

if __name__ == "__main__":
    eps = episodes(); gs = guests()
    for d in ("guests", "path-finder", "series", "topics"): (OUT / d).mkdir(exist_ok=True)
    for g in gs:
        (OUT / "guests" / f"{g['slug']}.html").write_text(guest_page(g, gs), encoding="utf-8")
        if g["has_pf"]:
            (OUT / "path-finder" / f"{pf_stem(g)}.html").write_text(card_html(g, False), encoding="utf-8")
            (OUT / "path-finder" / f"{pf_stem(g)}_low-ink.html").write_text(card_html(g, True), encoding="utf-8")
    for q in SERIES:
        (OUT / "series" / f"{YEAR}-q{q}.html").write_text(series_page(q, eps, gs), encoding="utf-8")
        (OUT / "topics" / f"{SERIES[q]['topic']}.html").write_text(topic_page(q, eps, gs), encoding="utf-8")
    (OUT / "episodes.html").write_text(episodes_page(eps, gs), encoding="utf-8")
    (OUT / "bookshelf.html").write_text(bookshelf_page(gs), encoding="utf-8")
    update_home(gs)
    print(len(gs), "guests,", sum(g["has_pf"] for g in gs), "Path Finders")
