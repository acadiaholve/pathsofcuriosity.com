"""Guest Bookshelf page (bookshelf.html). Styles: css/bookshelf.css. Behavior: js/bookshelf.js.

Works without JavaScript: every guest's open book is then shown under their books.
Covers and spines are our own drawings, never the publishers' covers.
"""
import html
from shelf_data import START, SHELF, EXTRA, SKIP, NOTE

e = html.escape
FORMATS = {"book": ("Books", "book"), "podcast": ("Podcasts", "podcast"),
           "read": ("Articles and websites", "article or website"), "video": ("Videos", "video")}
FORMAT_ICON = {
    "book": '<path d="M5 4.5A1.5 1.5 0 0 1 6.5 3H19v15H6.5A1.5 1.5 0 0 0 5 19.5zM5 19.5A1.5 1.5 0 0 0 6.5 21H19"/>',
    "podcast": '<path d="M4 14v-2a8 8 0 0 1 16 0v2"/><rect x="3" y="14" width="4" height="6" rx="1.5"/><rect x="17" y="14" width="4" height="6" rx="1.5"/>',
    "read": '<path d="M5 3h14v18H5zM8.5 8h7M8.5 12h7M8.5 16h4"/>',
    "video": '<rect x="3" y="5" width="18" height="13" rx="2"/><path d="M10 9l5 2.5-5 2.5zM8 21h8"/>',
}
OPEN_FIRST = "michael-zevin"   # the open book when the page loads
SPINES = 7   # colors s0 to s6 in css/bookshelf.css

def fmt_icon(look):
    return (f'<svg class="fi" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{FORMAT_ICON[look]}</svg>')

def pub_link(b):
    """Smaller second link for books a guest wrote: the publisher's page (Acadia, Dec 22). Picks get the library link only."""
    if "pub" not in b:
        return ""
    name, url = b["pub"]
    return f'<a class="pub" href="{e(url)}">See it at {e(name)}<span class="sr-only">: {e(b["title"])}</span></a>'

def items_for(g, link_for):
    """All of one guest's items in shelf order: what they made first, then what they recommend."""
    out = []
    for own, src in ((True, g["books_by"] + g["made_by"]), (False, g["recommended"] + EXTRA.get(g["slug"], []))):
        for b in src:
            if (g["slug"], b["title"]) in SKIP:
                continue
            extra = SHELF.get(g["slug"], {}).get(b["title"])
            if extra is None:
                raise SystemExit(f'shelf_data.py has no entry for {g["slug"]}: {b["title"]}')
            look = extra.get("look", "book")
            verb = {"book": "Find it at a library", "podcast": "Listen", "read": "Read it", "video": "Watch"}[look]
            if "q" in b:
                verb = "Find it at a library"
            out.append({"own": own, "title": b["title"], "short": extra["short"], "by": extra.get("by", ""), "look": look,
                        "kind": b.get("kind", "Book"), "meta": b["meta"], "why": extra.get("why") or b.get("about", ""),
                        "hard": extra.get("hard"), "pub": pub_link(b) if own else "", "href": link_for(b), "verb": b.get("link", verb)})
    return out

def is_two(t, by):
    """Long titles take two lines on the spine."""
    return len(t) > 24 or len(t) * 10.4 + len(by) * 7.4 + 66 > 300

def spine(it, gid, n, color, flat=False):
    """One thing on the shelf. A button that opens the guest's book below it."""
    t, by = it["short"], it["by"]
    style = ""
    if it["look"] == "book" and not flat:
        two = is_two(t, by)
        need = (len(t) * (5.2 if two else 10.4)) + len(by) * 7.4 + 66
        style = f' style="--h:{int(min(max(need, 178), 296))}px;--w:{78 if two else 50 + (len(t) * 5) % 13}px"'
    elif flat:
        style = f' style="--fw:{300 if len(t) > 30 else 232}px"'
    by_html = f'<span class="by">{e(by)}</span>' if by else ""
    hidden = f'<span class="sr-only">, {e(FORMATS[it["look"]][1])}</span>'
    art = {"podcast": '<span class="dots" aria-hidden="true"></span>',
           "read": '<span class="lines" aria-hidden="true"></span>',
           "video": '<span class="play" aria-hidden="true"></span>'}.get(it["look"], "")
    return (f'<button type="button" class="thing {it["look"]}{" two" if is_two(t, by) else ""}{" flat" if flat else ""} s{color % SPINES}" data-format="{it["look"]}" '
            f'data-item="{gid}-{n}" aria-expanded="true" aria-controls="open-{gid}"{style}>'
            f'<span class="t">{e(t)}</span>{by_html}{art}{hidden}</button>')

def shelf_things(items, gid, color):
    """Books stand up. With three or more, the last two lie flat with one podcast on top, like a real shelf."""
    drawn = [(n, it) for n, it in enumerate(items)]
    books = [x for x in drawn if x[1]["look"] == "book"]
    rest = [x for x in drawn if x[1]["look"] != "book"]
    pile = books[-2:] if len(books) >= 3 else []
    stand = [x for x in books if x not in pile]
    top = [x for x in rest if x[1]["look"] == "podcast"][:1] if pile else []
    rest = [x for x in rest if x not in top]
    out = "".join(spine(it, gid, n, color + n) for n, it in stand)
    if pile:
        out += '<div class="pile">' + "".join(spine(it, gid, n, color + n, it["look"] == "book") for n, it in top + pile) + "</div>"
    return out + "".join(spine(it, gid, n, color + n) for n, it in rest)

def entry(it, gid, n):
    hard = '<span class="hard">For a challenge</span>' if it["hard"] else ""
    why = f'<p class="why">{e(it["why"])}</p>' if it["why"] else ""
    return (f'<li id="{gid}-{n}" data-format="{it["look"]}"><p class="kind">{fmt_icon(it["look"])}{e(it["kind"])}{hard}</p>'
            f'<h4>{e(it["short"])}</h4><p class="meta">{e(it["meta"])}</p>{why}'
            f'<a href="{e(it["href"])}">{e(it["verb"])}<span class="sr-only">: {e(it["short"])}</span></a>{it["pub"]}</li>')

def group(g, items, color, guest_href):
    gid = g["slug"]
    own = [(n, it) for n, it in enumerate(items) if it["own"]]
    rec = [(n, it) for n, it in enumerate(items) if not it["own"]]
    body = ""
    for head, part in ((f'By {g["name"]}', own), (f'{g["name"]} recommends', rec)):
        if part:
            body += f'<div class="part"><p class="part-h">{e(head)}</p><ul>' + "".join(entry(it, gid, n) for n, it in part) + "</ul></div>"
    note = f'<p class="extra">{NOTE[gid]}</p>' if gid in NOTE else ""
    fam = f'<p class="extra">{e(g["family"])}</p>' if g["family"] else ""
    return f'''<div class="guest" data-guest="{gid}">
  <div class="things">{shelf_things(items, gid, color)}</div>
  <h3><button type="button" class="plate" aria-expanded="true" aria-controls="open-{gid}">{e(g['name'])}</button></h3>
</div>
<div class="open-book" id="open-{gid}" data-guest="{gid}" role="group" aria-label="{e(g['name'])}\u2019s shelf">
  <div class="page-one"><p class="who">{e(g['name'])}</p><p class="role">{e(g['role_short'])}</p>
    <a href="{guest_href(g)}">Hear {e(g['short'])}\u2019s episode</a>{note}{fam}</div>
  <div class="page-two">{body}</div>
</div>
'''

def cover(it, k):
    by = f'<span class="by">{e(it["by"])}</span>' if it["by"] else ""
    return f'<div class="cover {it["look"]} c{k}" aria-hidden="true"><span class="t">{e(it["short"])}</span>{by}<i></i></div>'

def bookshelf_page(gs, SERIES, head, header, footer, guest_href, link_for, q_icon, ver):
    by_slug = {g["slug"]: g for g in gs}
    all_items = {g["slug"]: items_for(g, link_for) for g in gs}
    total = sum(len(v) for v in all_items.values())

    start = ""
    for k, (slug, title, why) in enumerate(START):
        g = by_slug[slug]
        it = next(i for i in all_items[slug] if i["title"] == title)
        who = "By" if it["own"] or it["by"] == g["name"].split()[-1] else "Picked by"
        start += f'''<li>{cover(it, k)}<div class="say">
  <p class="kind">{fmt_icon(it["look"])}{e(it["kind"])}</p><h3>{e(it["short"])}</h3>
  <p class="why">{e(why)}</p><p class="by-line">{who} <a href="{guest_href(g)}">{e(g["name"])}</a></p>
  <a class="go" href="{e(it["href"])}">{e(it["verb"])}<span class="sr-only">: {e(it["short"])}</span></a></div></li>'''

    cases, color = "", 0
    for q in sorted(SERIES, reverse=True):          # newest series on top
        groups = ""
        for g in sorted((g for g in gs if g["q"] == q), key=lambda g: g["ep"]):
            items = all_items[g["slug"]]
            if items:
                groups += group(g, items, color, guest_href)
                color += len(items) + 1
        cases += f'''<section class="case" id="shelf-q{q}" aria-labelledby="case-q{q}">
<h2 id="case-q{q}"><span class="q-tile sm" aria-hidden="true">{q_icon(q, 22)}</span>{e(SERIES[q]["title"])}</h2>
<div class="shelves">{groups}</div>
</section>
'''
    filt = '<button class="btn" type="button" data-show="all" aria-pressed="true">Everything</button>' + "".join(
        f'<button class="btn" type="button" data-show="{k}" aria-pressed="false">{fmt_icon(k)}{e(v[0])}</button>' for k, v in FORMATS.items())
    jump = "".join(f'<li><a href="#shelf-q{q}">{e(SERIES[q]["title"])}</a></li>' for q in sorted(SERIES, reverse=True))
    top = head("Guest Bookshelf \u00b7 Paths of Curiosity in an AI World",
               "Books, podcasts, articles and videos that Paths of Curiosity guests made or recommend to students, and why they picked them.",
               "", "Guest Bookshelf")
    top = top.replace("</head>", f'<link rel="stylesheet" href="css/bookshelf.css?v={ver("css/bookshelf.css")}"/>\n</head>', 1)
    end = footer("").replace("</body>", f'<script src="js/bookshelf.js?v={ver("js/bookshelf.js")}"></script>\n</body>', 1)
    return top + header("", "bookshelf") + f'''<main id="main">
<div class="hero"><div class="wrap">
  <h1>Guest Bookshelf</h1>
  <p class="lede">What our guests wrote, and what they\u2019d hand a curious student to read, hear or watch next.</p>
</div></div>
<section class="start" aria-labelledby="start"><div class="wrap">
  <h2 id="start">Start here</h2>
  <p>New to these topics? Any of these five is a friendly first pick.</p>
  <ul class="display">{start}</ul>
</div></section>
<section class="library" data-open="{OPEN_FIRST}" aria-labelledby="shelves"><div class="wrap">
  <h2 id="shelves">Browse the shelves</h2>
  <p class="js-only">Choose a book or a name to see why our guest picked it.</p>
  <div class="tools"><div class="show" role="group" aria-label="Show">{filt}</div>
  <button class="btn all js-only" type="button" aria-pressed="false" id="open-all">Open every book</button></div>
  <p id="shelf-status" class="meta" role="status">Showing all {total} books, podcasts, articles and videos.</p>
  <nav aria-label="Shelves by topic"><ul class="jump">{jump}</ul></nav>
{cases}
  <p class="note">Library links search WorldCat, which shows libraries near you. If yours doesn\u2019t have a book, ask about interlibrary loan. It\u2019s usually free. We drew these books ourselves, so the real covers look different.</p>
</div></section>
</main>''' + end
