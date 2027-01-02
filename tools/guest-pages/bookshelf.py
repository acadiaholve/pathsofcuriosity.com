"""Guest Bookshelf page (bookshelf.html). Styles: css/bookshelf.css. Behavior: js/bookshelf.js.

Works without JavaScript: every guest's open book is then shown under their books.
Covers are our own drawings (bookshelf_art.py), never the publishers' covers.
"""
import html
import bookshelf_art
from guest_pick import sample
from shelf_data import SHELF, EXTRA, SKIP, NOTE

e = html.escape
FORMATS = {"book": ("Books", "book"), "podcast": ("Podcasts", "podcast"),
           "read": ("Articles and websites", "article or website"), "video": ("Videos", "video")}
FORMAT_ICON = {
    "book": '<path d="M5 4.5A1.5 1.5 0 0 1 6.5 3H19v15H6.5A1.5 1.5 0 0 0 5 19.5zM5 19.5A1.5 1.5 0 0 0 6.5 21H19"/>',
    "podcast": '<path d="M4 14v-2a8 8 0 0 1 16 0v2"/><rect x="3" y="14" width="4" height="6" rx="1.5"/><rect x="17" y="14" width="4" height="6" rx="1.5"/>',
    "read": '<path d="M5 3h14v18H5zM8.5 8h7M8.5 12h7M8.5 16h4"/>',
    "video": '<rect x="3" y="5" width="18" height="13" rx="2"/><path d="M10 9l5 2.5-5 2.5zM8 21h8"/>',
}
CLOTHS = 6   # cloth colors s0 to s5 in css/bookshelf.css
SIZES = [(13.4, 19.6), (14.4, 21.2), (13, 18.6), (14.6, 20.2), (13.6, 21.8)]   # book width and height, in em
WIDTH = {"podcast": 13.6, "read": 13.2, "video": 13.8}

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
            extra = SHELF.get(g["slug"], {}).get(b["title"]) or (b if "why" in b else None)   # newer guests keep it all in their own entry
            if extra is None:
                raise SystemExit(f'shelf_data.py has no entry for {g["slug"]}: {b["title"]}')
            look = extra.get("look", "book")
            verb = {"book": "Find it at a library", "podcast": "Listen", "read": "Read it", "video": "Watch"}[look]
            if "q" in b:
                verb = "Find it at a library"
            out.append({"own": own, "title": b["title"], "short": extra.get("short", b["title"]), "by": extra.get("by", ""), "look": look, "art": extra.get("art"),
                        "kind": b.get("kind", "Book"), "meta": extra.get("meta", b["meta"]), "why": extra.get("why") or b.get("about", ""),
                        "hard": extra.get("hard"), "pub": pub_link(b) if own else "", "href": link_for(b), "verb": b.get("link", verb)})
    return out

def cover(it, k):
    """The front of one thing: a cloth book, a podcast sleeve, a printed article or a video. Sizes are in em, so CSS scales it."""
    t, look = it["short"], it["look"]
    w, h = SIZES[k % len(SIZES)] if look == "book" else (WIDTH[look], None)
    longest = max(len(x) for x in t.replace("-", "- ").split())
    size = min(2.2 if look == "book" else 1.6, (w - 3.6) / (longest * .59), 1.7 if len(t) > 34 else 9)   # no word may break
    if look == "book":
        if not it["art"]:
            raise SystemExit(f'shelf_data.py: "{t}" needs a drawing ("art")')
        art = getattr(bookshelf_art, it["art"])()
    art = {"book": lambda: f'<svg class="art" viewBox="0 0 100 80" width="100" height="80">{art}</svg>',
           "podcast": lambda: f'<svg class="art" viewBox="0 0 100 40" width="100" height="40">{bookshelf_art.wave(t)}</svg>',
           "read": lambda: '<span class="lines"></span>', "video": lambda: '<span class="play"></span>'}[look]()
    style = f"--w:{w}em;--t:{size:.2f}em" + (f";--h:{h}em" if h else "")
    by = f'<span class="by">{e(it["by"])}</span>' if it["by"] else ""
    return (f'<span class="cover {look} l{k % 3} s{k % CLOTHS}" style="{style}" aria-hidden="true">'
            f'<span class="t">{e(t)}</span>{art}{by}</span>')

def thing(it, gid, n, k):
    """One thing on the shelf: a button that opens the guest's notes below it."""
    by = f' by {it["by"]}' if it["by"] else ""
    return (f'<div class="slot" data-format="{it["look"]}"><button type="button" class="thing" data-item="{gid}-{n}" aria-expanded="true" '
            f'aria-controls="open-{gid}" aria-label="{e(it["short"] + by)}, {FORMATS[it["look"]][1]}">{cover(it, k)}</button></div>')

def entry(it, gid, n):
    hard = '<span class="hard">For a challenge</span>' if it["hard"] else ""
    why = f'<p class="why">{e(it["why"])}</p>' if it["why"] else ""
    meta = f'<p class="meta">{e(it["meta"])}</p>' if it["meta"] else ""
    return (f'<li id="{gid}-{n}" data-format="{it["look"]}"><p class="kind">{fmt_icon(it["look"])}{e(it["kind"])}{hard}</p>'
            f'<h4>{e(it["short"])}</h4>{meta}{why}'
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
  <div class="things">{"".join(thing(it, gid, n, color + n) for n, it in enumerate(items))}</div>
  <h3><button type="button" class="plate" aria-expanded="true" aria-controls="open-{gid}">{e(g['name'])}</button></h3>
</div>
<div class="open-book" id="open-{gid}" data-guest="{gid}" role="group" aria-label="{e(g['name'])}\u2019s shelf">
  <div class="page-one"><p class="who">{e(g['name'])}</p><p class="role">{e(g['role_short'])}</p>
    <a href="{guest_href(g)}">Hear {e(g['short'])}\u2019s episode</a>{note}{fam}</div>
  <div class="page-two">{body}</div>
</div>
'''

def bookshelf_page(gs, turn, SERIES, head, header, footer, guest_href, link_for, q_icon, ver):
    by_slug = {g["slug"]: g for g in gs}
    all_items = {g["slug"]: items_for(g, link_for) for g in gs}
    total = sum(len(v) for v in all_items.values())

    looks, k = {}, 0          # each guest's first cover number, so a book looks the same in both places
    for q in sorted(SERIES, reverse=True):          # newest series on top
        for g in sorted((g for g in gs if g["q"] == q), key=lambda g: g["ep"]):
            looks[g["slug"]] = k
            k += len(all_items[g["slug"]]) + bool(all_items[g["slug"]])

    # "Start here": five guests at random on every visit, one thing from each. Harder ones only when a guest has nothing else.
    start = []
    for g in turn:
        if g["slug"] not in all_items:   # a 2027 guest: on this row, not yet on the shelves below
            all_items[g["slug"]] = items_for({**g, **{k: [b for b in g[k] if "why" in b] for k in ("books_by", "made_by", "recommended")}}, link_for)
            looks[g["slug"]] = k; k += len(all_items[g["slug"]])
        told = [it for it in all_items[g["slug"]] if it["why"]]
        fn = '<a href="year-1.html#family-note" aria-label="Family member, see note">*</a>' if g["family"] else ""
        cards = []
        for it in [it for it in told if not it["hard"]] or told:
            hard = '<span class="hard">For a challenge</span>' if it["hard"] else ""
            cards.append(f'''<li>{cover(it, looks[g["slug"]] + all_items[g["slug"]].index(it))}<div class="say">
  <p class="kind">{fmt_icon(it["look"])}{e(it["kind"])}{hard}</p><h3>{e(it["short"])}</h3>
  <p class="why">{e(it["why"])}</p><p class="by-line">{"By" if it["own"] or it["by"] == g["name"].split()[-1] else "Picked by"} <a href="{guest_href(g)}">{e(g["name"])}</a>{fn}</p>
  <a class="go" href="{e(it["href"])}">{e(it["verb"])}<span class="sr-only">: {e(it["short"])}</span></a></div></li>''')
        if cards: start.append(cards)

    cases = ""
    for q in sorted(SERIES, reverse=True):
        groups = ""
        for g in sorted((g for g in gs if g["q"] == q), key=lambda g: g["ep"]):
            items = all_items[g["slug"]]
            if items:
                groups += group(g, items, looks[g["slug"]], guest_href)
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
  <p class="lede">What our guests made, and what they\u2019d hand a curious student next.</p>
</div></div>
<section class="start" aria-labelledby="start" hidden><div class="wrap">
  <h2 id="start">Start here</h2>
  <p>Five things from five guests. They change each time you visit.</p>
  <ul class="display" id="first-picks"></ul>{sample("first-picks", start, 5)}
</div></section><script>document.querySelector(".start").hidden=false</script>
<section class="library" aria-labelledby="shelves"><div class="wrap">
  <h2 id="shelves">Browse the shelves</h2>
  <p class="js-only">Choose a title to see what it\u2019s about and why it\u2019s here.</p>
  <div class="tools"><div class="show" role="group" aria-label="Show">{filt}</div>
  <button class="btn all js-only" type="button" aria-pressed="false" id="open-all">Show all notes</button></div>
  <p id="shelf-status" class="meta" role="status">Showing all {total} books, podcasts, articles and videos.</p>
  <nav aria-label="Shelves by topic"><ul class="jump">{jump}</ul></nav>
{cases}
  <p class="note">Library links search WorldCat for libraries near you. Not at yours? Ask about interlibrary loan. It\u2019s usually free. We designed these covers, so the real ones look different.</p>
</div></section>
</main>''' + end
