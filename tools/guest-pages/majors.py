"""The guide to AI and 100 college majors: majors.html, majors/<major>.html and the printables.

What students see is short: majors/short/*.txt (read by majors_text.py), majors/first.json (nursing, computer science and music),
majors/what.txt (one line on what you study), majors/table.txt (groups and "What do you like?" letters) and the line icons in majors/icons.json (Lucide, ISC license). majors_art.py has the older drawings, not used now.
The facts and sources behind it are in majors/*.md (one file for each part, one ## heading for each major).
build_site.py makes the pages; tools/handouts/render_majors.js makes the low-ink PDFs from print_html().
"""
from game_notes import note as game_note
import functools, hashlib, html, json, pathlib, re, sys
import majors_text, plans, started
from guest_quotes import said
from quote_times import link

HERE = pathlib.Path(__file__).resolve().parent / "majors"
SITE = "https://pathsofcuriosity.com"
e = html.escape
PARTS = [("health", "04-health"), ("science", "05-life"), ("computing", "06-computing"), ("engineering", "07-engineering"), ("business", "08-business"),
         ("society", "09-society"), ("education", "10-education"), ("humanities", "11-humanities"), ("arts", "12-arts")]
PDF = "teach/majors/"
NAMES = {"health": "Health", "science": "Science", "computing": "Computing", "engineering": "Engineering", "business": "Business",
         "society": "Society", "education": "Education", "humanities": "Humanities", "arts": "Arts"}
def pdf(part): return f"{PDF}Majors_Guide_{NAMES[part]}_low-ink.pdf"
WHOLE, SHEET = PDF + "Majors_Guide_low-ink.pdf", PDF + "Majors_Guide_for_Counselors_low-ink.pdf"
COUNSELORS, METHOD = "majors/for-counselors.html", "majors/how-we-made-it.html"

def slugify(s): return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
def href(m, up=""): return f"{up}majors/{m['slug']}.html"

def plain_text(t): return re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", t).replace("*", "")

def _site_link(u, up):
    return up + u[len(SITE) + 1:] if u.startswith(SITE + "/") else u

def inline(t, up, links=True):
    """**bold**, *italic* and [text](address) to HTML. links=False keeps only the words, for paper."""
    t = e(t.replace("\\*", "\x00"), quote=False)
    t = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", (lambda m: f'<a href="{html.escape(_site_link(html.unescape(m[2]), up))}">{m[1]}</a>') if links else r"\1", t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"\*(.+?)\*", r"<em>\1</em>", t)
    return t.replace("\x00", "*")

def table(lines, up, links, caption):
    rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in lines]
    heads = rows[0]
    if any(len(r) != len(heads) for r in rows): sys.exit(f"majors: uneven table row in {caption}")
    # The roles keep it a table for screen readers when phones show each row as a block
    th = "".join(f'<th role="columnheader" scope="col">{inline(h, up, links)}</th>' for h in heads)
    trs = "".join('<tr role="row">' + f'<th role="rowheader" scope="row">{inline(r[0], up, links)}</th>'
                  + "".join(f'<td role="cell"><span class="m-k" aria-hidden="true">{e(h.split(",")[0])}: </span>{inline(c, up, links)}</td>' for h, c in zip(heads[1:], r[1:])) + "</tr>" for r in rows[2:])
    return f'<table class="m-table" role="table"><caption class="sr-only">{e(caption)}</caption><thead role="rowgroup"><tr role="row">{th}</tr></thead><tbody role="rowgroup">{trs}</tbody></table>'

def blocks(text, up="", links=True, caption="Careers"):
    """The few kinds of Markdown the guide uses: paragraphs, lists and tables."""
    out = []; cur = []
    def flush():
        if not cur: return
        if cur[0].startswith("|"): out.append(table(cur, up, links, caption))
        elif cur[0].startswith("- "): out.append("<ul>" + "".join(f"<li>{inline(l[2:], up, links)}</li>" for l in cur) + "</ul>")
        elif re.match(r"1\. ", cur[0]): out.append("<ol>" + "".join(f"<li>{inline(re.sub(r'^[0-9]+[.] ', '', l), up, links)}</li>" for l in cur) + "</ol>")
        else: out.append("".join(f"<p>{inline(l, up, links)}</p>" for l in cur))
        cur.clear()
    kind = lambda l: "|" if l[0] == "|" else "-" if l.startswith("- ") else "1" if re.match(r"\d+\. ", l) else "p"
    for l in text.strip().split("\n"):
        if not l.strip(): flush(); continue
        if cur and kind(cur[0]) != kind(l): flush()
        cur.append(l)
    flush()
    return "".join(out)

def split(text, mark):
    """Text before the first heading, then (heading, text) pairs."""
    bits = re.split(rf"^{mark} (.+)$", text, flags=re.M)
    return bits[0].strip(), [(bits[i].strip(), bits[i + 1].strip()) for i in range(1, len(bits), 2)]

@functools.lru_cache(None)
def load():
    """-> parts: [{key, title, note, majors: [{name, slug, take, sec, raw}]}]"""
    parts = []; seen = set()
    for key, f in PARTS:
        t = (HERE / f"{f}.md").read_text(encoding="utf-8")
        title = re.match(r"# (.+)\n", t)[1]
        top, entries = split(t, "##")
        note = re.search(r"^\*(Pay is .+)\*$", top, re.M)[1]
        p = dict(key=key, title=title, note=note, majors=[])
        for name, body in entries:
            body = re.sub(r"\n\*Free to share.*$", "", body, flags=re.S)
            take, secs = split(body, "###")
            m = dict(name=name, slug=slugify(name), take=take.strip("*"), sec=dict(secs), part=p, raw=body)
            want = {"What you study", "How AI is used now", "Where experts disagree, or nobody knows yet", "What still depends on people", "Skills worth building", "Try this for free", "Careers it can lead to"}
            if want - set(m["sec"]) or set(m["sec"]) - want - {"Hear it from our guests"}: sys.exit(f"majors: check the headings of {name}")
            if m["slug"] in seen: sys.exit(f"majors: two entries named {name}")
            seen.add(m["slug"])
            p["majors"].append(m)
        parts.append(p)
    return parts

def all_majors(): return [m for p in load() for m in p["majors"]]
def front(name):
    t = (HERE / f"{name}.md").read_text(encoding="utf-8")
    top, secs = split(t, "##")
    return re.sub(r"^# .+\n", "", top + "\n").strip(), dict(secs)

def link_neighbors(text):
    """In "Can't find your major?", turn the majors after "see" into links."""
    short = {}
    for m in all_majors():
        short[m["name"]] = m
        for cut in (" and ", ", "): short.setdefault(m["name"].split(cut)[0], m)
    names = "|".join(sorted(map(re.escape, short), key=len, reverse=True))
    def go(s): return re.sub(rf"\b({names})\b", lambda n: f"[{n[1]}]({SITE}/{href(short[n[1]])})", s[0])
    return re.sub(r"\bsee [^.*]+", go, text)

F = {"health": "Health", "science": "Life and earth science", "computing": "Computing, math and physics", "engineering": "Engineering and building", "business": "Business",
     "society": "People and society", "education": "Teaching", "humanities": "Languages and ideas", "arts": "Arts and media"}
LIKE = {"h": "Helping people", "b": "Building things", "a": "Making art", "n": "Nature and animals", "c": "Computers", "m": "Puzzles and math", "s": "Labs and experiments",
        "p": "How people live and think", "w": "Words and big ideas", "o": "Running things"}
OPT = {"a": "AI", "p": "A person", "b": "Both"}

@functools.lru_cache(None)
def tiles():
    """majors/table.txt -> the front page tiles in order: {full, g (page), f (group), k (likes), a, b (the takeaway in two halves)}"""
    by = {m["slug"]: m for m in all_majors()}; T = []; f = None
    for l in (HERE / "table.txt").read_text(encoding="utf-8").split("\n"):
        if "|" not in l: f = l.strip() or f; continue
        g, k = l.strip().split("|")[2:]; m = by.pop(g)
        if m["part"]["key"] != f: sys.exit(f"majors: {g} is under {f} in table.txt")
        x = plain_text(m["take"]).strip(); q = re.match(r"(.+?[.!?]) (.+)$", x, re.S)
        if q: a, b = q.groups()
        else: a, b = "AI is moving into everything.", x.split(", ", 1)[1][0].upper() + x.split(", ", 1)[1][1:]
        T.append(dict(full=m["name"], g=g, f=f, k=k, a=a, b=b))
    if by: sys.exit(f"majors: missing from table.txt: {set(by)}")
    return T

@functools.lru_cache(None)
def short():
    M = majors_text.load({m["slug"]: m for m in all_majors()}); icons = json.loads((HERE / "icons.json").read_text(encoding="utf-8"))
    for g, m in M.items(): m["svg"] = f'<span class="ic"><svg viewBox="0 0 24 24" aria-hidden="true">{icons[g][1]}</svg></span>'
    return M

@functools.lru_cache(None)
def what():
    """majors/what.txt: one line for each major on what you study"""
    W = dict(l.split("|") for l in (HERE / "what.txt").read_text(encoding="utf-8").strip().split("\n"))
    if set(W) != {m["slug"] for m in all_majors()}: sys.exit(f"majors: check what.txt: {set(W) ^ {m['slug'] for m in all_majors()}}")
    return W

def _play(d): return d["play"] if "play" in d else None

# Majors many students haven't heard of, for the last step of the three-major challenge
RARE = "actuarial-science linguistics cognitive-science human-computer-interaction bioinformatics information-science materials-science-and-engineering industrial-engineering supply-chain-and-logistics geography-and-mapping robotics-and-mechatronics medical-laboratory-science health-information-and-informatics respiratory-care pharmaceutical-sciences speech-language-and-hearing-sciences plant-and-soil-sciences agribusiness food-science urban-planning atmospheric-science-and-meteorology human-development-and-family-studies public-policy-and-administration kinesiology-and-exercise-science anthropology".split()
WORDS, COMPARE, CHALLENGE, CARD = "majors/words.json", "majors/compare.html", "majors/challenge.html", PDF + "Three_Major_Challenge_low-ink.pdf"
def words_json():
    """majors/words.json: what the search box, the compare page and the challenge use. Other parts of the site can read it too.
    "words" are the other names and interests people type, from majors/search.txt."""
    W = {}
    for l in (HERE / "search.txt").read_text(encoding="utf-8").strip().split("\n"):
        g, w = l.split("|"); W[g] = [x.strip() for x in w.split(",")]
    slugs = {t["g"] for t in tiles()}
    if set(W) != slugs or set(RARE) - slugs: sys.exit(f"majors: check search.txt and RARE: {set(W) ^ slugs or set(RARE) - slugs}")
    out = []
    for t in tiles():
        d = short()[t["g"]]
        out.append(dict(id=t["g"], url=f"majors/{t['g']}.html", name=t["full"], group=t["f"], what=what()[t["g"]], ai=t["a"], people=t["b"], words=W[t["g"]], like=d["fit"], rare=t["g"] in RARE, near=d["near"],
                        jobs=[dict(name=p[0], pay=p[1], school=p[2][0], growth=p[2][1]) for p in d["pay"]], episodes=[dict(guest=h[0], title=h[2], date=h[4]) for h in d["hear"]]) | {"try": f"{d['tt']}{'' if d['tt'][-1] in '.?!' else '.'} {d['tp']}"})
    return "[\n" + ",\n".join(json.dumps(x, ensure_ascii=False, separators=(",", ":")) for x in out) + "\n]\n"

def _json(d): return json.dumps(d, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
def _tile(t, base): return f'<li data-k="{t["k"]}" style="--c:var(--{t["f"]})"><a href="{base}{t["g"]}.html">{e(t["full"])}</a></li>'
def _t(s): return e(s, quote=False)
def _src(rows, note):
    rows = [[re.sub(r"\"([^\"]+)\"", "\u201c\\1\u201d", r[0]), *r[1:]] for r in rows]
    li = "".join(f'<li><a href="{e(s[1])}">{_t(s[0])}</a>{". " + _t(s[2]) if len(s) > 2 else ""}</li>' for s in rows)
    return f'<div class="src"><div class="w"><details><summary>Sources</summary><ul>{li}</ul><p class="fine">{note}</p></details></div></div>'
PAY_NOTE = 'Pay is the midpoint for May 2025, and job growth is a government estimate for 2025 to 2035. Both are from the US Bureau of Labor Statistics. O*NET information is from the US Department of Labor, used under <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>.'

LEAD_NOTE = "This is the schooling people usually need. Bachelor\u2019s: about 4 years. Master\u2019s: about 6 in all. Doctorate: often 7 or more. Job growth is a government estimate, and the average for all US jobs is 3%."
SHRINK_NOTE = " Shrinking jobs still hire, as people retire or move on."  # only where a job on the page is shrinking
def lead_note(text): return LEAD_NOTE + (SHRINK_NOTE if "Jobs shrinking" in text else "")

def _lab(play):
    """The newer games are in js/majors-lab.js. Every page takes the CSS, and only the pages that need it take the script."""
    ROOT = majors_text.ROOT; v = lambda p: hashlib.md5((ROOT / p).read_bytes()).hexdigest()[:8]
    js = play and re.search(rf"^{play[0]}:\{{h:", (ROOT / "js/majors-lab.js").read_text(encoding="utf-8"), re.M)
    return f'<link rel="stylesheet" href="../css/majors-lab.css?v={v("css/majors-lab.css")}">' + (f'<script src="../js/majors-lab.js?v={v("js/majors-lab.js")}"></script>' if js else "")

def _cap(s): return s[:1].upper() + s[1:]
def _watch(slug, quote, name):
    url, at = link(slug, quote)
    return f'<p><a href="{url}">Watch this moment<span class="sr-only"> with {_t(name)} on YouTube, at</span> ({at})</a></p>'

def _studied(slug, full):
    """Guests whose own major this was (started.py)"""
    rows = started.for_major(slug)
    li = "".join(f'<li><a href="../guests/{g}.html"><span aria-hidden="true">\u25b6</span><span><b>{_t(s["name"])}</b> {f"Studied {_t(what)}. " if what else ""}Now: {_t(s["now"])}</span></a></li>' for g, s, what in rows)
    return f'<section class="cd wide say" aria-labelledby="sd"><div><h2 id="sd">{"Guests who studied this" if len(rows) > 1 else "A guest who studied this"}</h2><ul class="ep">{li}</ul></div></section>' if rows else ""

def major_body(m):
    t = next(x for x in tiles() if x["g"] == m["slug"]); d = short()[m["slug"]]; by = {x["g"]: x for x in tiles()}
    opts = "".join(f'<button type="button" data-o="{k}">{v}</button>' for k, v in OPT.items())
    qs = "".join(f'<div class="g"><h3 id="q{i}">{_t(q[0])}</h3><div class="o" role="group" aria-labelledby="q{i}">{opts}</div><p class="a" role="status"></p><noscript><p class="a"><b>{OPT[q[1]]}.</b> {_t(q[2])}</p></noscript></div>' for i, q in enumerate(d["q"]))
    pays = "".join(f'<li><h3>{f"""<a href="../careers/{p[3]}.html">{_t(p[0])}</a>""" if len(p) > 3 else _t(p[0])}</h3><span class="m">{f"${p[1]:,}" if p[1] else "No yearly figure"}</span>{"".join(f"<p>{_t(x)}</p>" for x in p[2] if x)}</li>' for p in d["pay"])
    ep = "".join(f'<li><div class="sn"><span aria-hidden="true">\u25f7</span><span><b>{_t(h[2])}</b> {_t(h[1])}. Coming {h[4]}</span></div></li>' if h[4] else
                 f'<li><a href="../guests/{h[0]}.html"><span aria-hidden="true">\u25b6</span><span><b>{_t(h[2])}</b> {_t(h[1])}, {h[3]} minutes</span></a></li>' for h in d["hear"])
    say = f'<div><blockquote>\u201c{"\u2026" if d["say"][0][0].islower() else ""}{_t(d["say"][0])}\u201d</blockquote><p>{_t(_cap(d["say"][2]))}, {_t(d["say"][3])}</p>{_watch(d["say"][1], d["say"][0], d["say"][2])}</div>' if "say" in d else ""
    heard = f'<section class="cd wide say" aria-labelledby="he"><div><h2 id="he">Hear it on our show</h2><ul class="ep">{ep}</ul></div>{say}</section>' if ep else ""
    P = plans_for(m["slug"]); planned = f'<h3 class="plh">This major can fit these plans</h3><ul class="ms pl">{"".join(f"""<li><a href="{x["id"]}.html">{e(x["name"])}</a></li>""" for x in P)}</ul>' if P else ""
    a = d["arg"]; link = f' <a href="{e(d["link"][1])}">{_t(d["link"][0])}</a>' if "link" in d else ""
    data = _json(dict(q=[[q[1], q[2]] for q in d["q"]], toy=_play(d)[0] if _play(d) else d["toy"], td=_play(d)[1:] if _play(d) else d["td"], **game_note("major", m["slug"])))
    return f"""<main id="main"><div class="mj" style="--c:var(--{t['f']})">
<div class="mh"><div class="w"><div class="t"><a href="../majors.html#group-{t['f']}">{F[t['f']]}</a><h1>{e(t['full'])}</h1><p class="wh">{_t(what()[m['slug']])}</p><p>{_t(t['a'])} <b>{_t(t['b'])}</b></p></div>{d['svg']}</div></div>
<div class="w cards"><section class="cd game" aria-labelledby="g"><h2 id="g">Who does it today? <small>Take a guess.</small></h2>{qs}</section>
<section class="cd toy" id="toy" aria-label="Quick game"><noscript><p>This small game needs JavaScript. Everything else on the page works without it.</p></noscript></section>
<section class="cd arg" aria-labelledby="ar"><p class="kk">Two sides</p><h2 id="ar">{_t(a[0])}</h2><div class="two">{"".join(f'<div class="bub"><h3>{_t(x[0])}</h3><p>{_t(x[1])}</p></div>' for x in a[1:3])}</div><p class="end">{_t(a[3])}</p></section>
<section class="cd try" aria-labelledby="ty"><p class="kk">Try this</p><h2 id="ty">{_t(d['tt'])}</h2><p>{_t(d['tp'])}{link}</p><h3 class="lv">You might love it if you like</h3><ul class="fit">{"".join(f"<li>{_t(x)}</li>" for x in d['fit'])}</ul></section>
<section class="cd wide" aria-labelledby="py"><h2 id="py">Where it can lead <small>Typical US pay for a year. New graduates often start lower.</small></h2><ul class="pay">{pays}</ul><p class="avg">{lead_note(pays)}</p></section>
{heard}{_studied(m["slug"], t["full"])}<section class="wide near" aria-labelledby="nr"><h2 id="nr">Try one of these next</h2><ul class="ms">{"".join(_tile(by[g], "") for g in d['near'])}</ul>{planned}</section></div>
<div class="w links"><a href="../majors.html">All 100 majors</a><a href="compare.html#{m['slug']}">Compare it with another major</a><a href="challenge.html">Three-major challenge</a><a href="../majors.html#print">Printable copies</a><a href="../index.html?page=majors/{m['slug']}.html#mistake">Spot a mistake? Tell us</a></div>
{_src(d['src'], PAY_NOTE)}</div>
<script type="application/json" id="major-data">{data}</script>{_lab(_play(d) or [d["toy"]])}</main>"""

def _fold(id_, title, inner): return f'<div class="src"><div class="w"><details id="{id_}"><summary>{title}</summary>{inner}</details></div></div>'

def hub_body():
    T = tiles(); s = front("01-introduction")[1]; cant = next(k for k in s if k.startswith("Can")); first = next(t for t in T if t["g"] == "music")
    chips = '<button class="btn" type="button" data-k="" aria-pressed="true">Show all 100</button>' + "".join(f'<button class="btn" type="button" data-k="{k}" aria-pressed="false">{v}</button>' for k, v in LIKE.items())
    key = "".join(f'<li style="--c:var(--{k})"><a href="#group-{k}">{v}</a></li>' for k, v in F.items())
    wall = "".join(f'<section class="grp" id="group-{k}" style="--c:var(--{k})" aria-labelledby="h-{k}"><h3 id="h-{k}" tabindex="-1">{v}</h3><ul class="ms">{"".join(_tile(t, "majors/") for t in T if t["f"] == k)}</ul></section>' for k, v in F.items()) + '<p class="cant"><a href="#neighbor">Can\u2019t find your major? See the closest match</a></p>'
    prints = f'<p>Black on white, to save ink. Each major is one page.</p><ul><li><a href="{WHOLE}">The whole guide (PDF)</a></li><li><a href="{CARD}">Three-major challenge card (PDF)</a></li><li><a href="{PLANS_PDF}">Pre-med, pre-law and other plans (PDF)</a></li><li><a href="{SHEET}">One page for counselors (PDF)</a></li>' + "".join(f'<li><a href="{pdf(k)}">{v} (PDF)</a>, {sum(t["f"] == k for t in T)} majors</li>' for k, v in F.items()) + "</ul>"
    return f"""<main id="main">
<div class="top"><div class="w"><div><h1>What is AI doing to your major?</h1><p class="lede">100 majors. Two minutes each.</p></div><div class="hook" id="hook" aria-live="polite" style="--c:var(--{first['f']})"><p class="hn">{first['full']}</p><p class="ha">{_t(first['a'])}</p><p class="hb">{_t(first['b'])}</p><div class="btns"><a class="btn f" href="majors/{first['g']}.html">Open {first['full']}</a><button class="btn" type="button" id="sh" hidden>Show me another</button></div></div></div></div>
<div class="like"><div class="w"><form class="find" role="search" aria-label="Majors" hidden><label for="ms">Find a major, a job or something you like</label><input type="search" id="ms" autocomplete="off" placeholder="Try pre-med, dance or animals"/><p role="status" id="mst"></p><ul id="mr"></ul></form>
<div class="two3"><a href="majors/challenge.html"><b>Take the three-major challenge</b><span>Pick three, vote, and print a card to show a counselor.</span></a><a href="majors/compare.html"><b>Compare two majors</b><span>See them side by side.</span></a></div>
<section class="plans" id="plans" aria-labelledby="pl"><h2 id="pl">Pre-med, pre-law or still deciding?</h2><p>Pre-med and pre-law are plans you add to a major. See which majors fit.</p><ul class="ms pl">{_plan_chips("majors/")}</ul></section>
<h2 id="lk">What do you like?</h2><div class="chips" role="group" aria-labelledby="lk" hidden>{chips}</div>
<p class="sr-only" role="status" id="st"></p><h2 class="kh" id="kh">Or pick a color to jump to that group</h2><ul class="key" aria-labelledby="kh">{key}</ul><div class="wall" id="tb">{wall}</div></div></div>
<section class="three" aria-label="What we noticed"><div class="w"><div><strong>1 in 3</strong><p>or so. That\u2019s how many bachelor\u2019s students change majors within three years. You\u2019re allowed to change your mind.</p></div><div><strong>17%</strong><p>lower on a math exam. In one study, high schoolers practiced with a chatbot, and many just asked it for the answers. Without it on the exam, they did worse than students who never had it. Try first, then ask for a hint.</p></div><div><strong>0</strong><p>people know which majors are \u201csafe.\u201d Pick work you\u2019d enjoy.</p></div>{said("jathan-sadowski", "If I want to take more philosophy classes, I just have to change my major.", "[Dr. Jathan Sadowski], who switched from chemistry to philosophy")}</div></section>
<div class="w links"><a href="{COUNSELORS}">For counselors</a><a href="careers.html#no-degree">Jobs without a four-year degree</a><a href="{METHOD}">How we made this guide</a></div>
{_fold("neighbor", cant, blocks(link_neighbors(s[cant])))}{_fold("print", "Printable copies", prints)}{_src([["Students who changed majors within three years (US Department of Education)", "https://nces.ed.gov/pubs2018/2018434.pdf"], ["Math practice with a chatbot: a study of high school students", "https://doi.org/10.1073/pnas.2422633122", "A version that gave hints instead of answers mostly avoided the problem."]], "We used AI tools to research and write this guide. Every fact links to where we found it. Free to share: CC BY-NC-SA 4.0.")}
<script type="application/json" id="major-data">{_json(dict(hook=T))}</script></main>"""

# ---------- pre-med, pre-law and other plans (words and sources: plans.py) ----------
PLANS_JSON, PLANS_PDF = "majors/plans.json", PDF + "Pre-med_Pre-law_and_Other_Plans_low-ink.pdf"
KIND = {plans.ADD: ("A plan, not a major", "Majors that fit"), plans.IN: ("A starting point", "Majors that fit"), plans.FAM: ("A family of majors", "Choose the part you like")}
LEADS = {"pre-nursing": ("A first step", "Majors to look at"), "undecided": ("A starting point", "Eight majors worth a look"), "therapist": ("A job, not a major", "Majors that fit")}

@functools.lru_cache(None)
def plan_list():
    slugs = {t["g"] for t in tiles()}
    for p in plans.PLANS:
        bad = [g for g, _ in p["fit"] if g not in slugs]
        if bad or p["id"] in slugs: sys.exit(f"plans.py: check {p['id']}: {bad}")
        if sum(o[1] for o in p["guess"][1]) != 1: sys.exit(f"plans.py: {p['id']} needs one right answer")
    return [dict(p, guess=(p["guess"][0], sorted(p["guess"][1], key=lambda o: hash_order(o[0])))) for p in plans.PLANS]  # so the right answer isn't always first
def plan_href(p): return f"majors/{p['id']}.html"
def plans_for(g): return [p for p in plan_list() if p["id"] != "undecided" and g in [x for x, _ in p["fit"]]]
def plans_json():
    """majors/plans.json: what the majors search box shows above the majors"""
    R = [dict(name=p["name"], line=p["a"], url=plan_href(p), words=[x.strip() for x in p["words"].split(",")]) for p in plan_list()]
    R += [dict(name=n, line=l, url=u, words=[x.strip() for x in w.split(",")]) for n, l, u, w in plans.ALSO]
    return "[\n" + ",\n".join(json.dumps(x, ensure_ascii=False, separators=(",", ":")) for x in R) + "\n]\n"
def _plan_chips(base, skip=""): return "".join(f'<li><a href="{base}{p["id"]}.html">{e(p["name"])}</a></li>' for p in plan_list() if p["id"] != skip)

def _extra_text(x, link=True):
    """[words](major) in plans.py "extra" rows: a link on the page, plain words in print"""
    slugs = {t["g"] for t in tiles()}
    for g in re.findall(r"\]\(([^)]+)\)", x):
        if g not in slugs: sys.exit(f"plans.py: no major called {g}")
    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2.html">\1</a>' if link else r"\1", _t(x))
def _extra(p):
    if not p.get("extra"): return ""
    title, lead, rows, end = p["extra"]
    return f'''<section class="cd wide" aria-labelledby="ex"><h2 id="ex">{_t(title)}</h2><p class="avg exl">{_t(lead)}</p><dl class="nx exg">{"".join(f"<div><dt>{_t(a)}</dt><dd>{_extra_text(b)}</dd></div>" for a, b in rows)}</dl>{f'<p class="end">{_t(end)}</p>' if end else ""}</section>\n'''

def plan_body(p):
    by = {t["g"]: t for t in tiles()}; svg = short()[p["icon"]]["svg"]; kind, head = LEADS.get(p["id"], KIND[p["kind"]])
    li = lambda rows: "".join(f"<li>{_t(x)}</li>" for x in rows)
    fit = "".join(f'<li style="--c:var(--{by[g]["f"]})"><a href="{g}.html">{e(by[g]["full"])}</a><span>{_t(why)}</span></li>' for g, why in p["fit"])
    pay = "".join(f'<li><h3>{f"""<a href="../careers/{j[3]}.html">{_t(j[0])}</a>""" if j[3] else _t(j[0])}</h3><span class="m">${j[1]:,}</span><p>{_t(j[2])}</p>{f"<p>{_t(j[4])}</p>" if j[3] else ""}</li>' for j in p["job"])
    pay = f'<section class="cd wide" aria-labelledby="py"><h2 id="py">Where it can lead <small>Typical US pay for a year. New graduates often start lower.</small></h2><ul class="pay">{pay}</ul></section>' if pay else ""
    hear = "".join(f'<li><a href="../guests/{g}.html"><span aria-hidden="true">\u25b6</span><span><b>{_t(n)}</b> {_t(x)}</span></a></li>' for g, n, x in _plan_guests(p))
    say = ""
    if p["id"] in SAY:
        g, q, what = SAY[p["id"]]
        say = f'<div><blockquote>\u201c{_t(("" if q[0].isupper() else "\u2026") + q)}\u201d</blockquote><p>{_t(_cap(majors_text.who(g)))}, {_t(what)}</p>{_watch(g, q, majors_text.who(g))}</div>'
    hear = f'<section class="cd wide say" aria-labelledby="he"><div><h2 id="he">Hear how they got there</h2><ul class="ep">{hear}</ul></div>{say}</section>' if hear else f'<section class="cd wide say" aria-labelledby="he"><div><h2 id="he">Heard on our show</h2></div>{say}</section>' if say else ""
    tip = f'<p class="end">{_t(p["tip"])}</p>' if p.get("tip") else ""
    data = _json(dict(q=[], toy="pick", td=[p["guess"][0], [list(o) for o in p["guess"][1]]]))
    return f"""<main id="main"><div class="mj goal" style="--c:var(--{by[p['icon']]['f']})">
<div class="mh"><div class="w"><div class="t"><a href="../majors.html#plans">{kind}</a><h1>{e(p['name'])}</h1><p class="wh"><b>{_t(p['a'])}</b></p><p>{_t(p['b'])}</p></div>{svg}</div></div>
<div class="w cards"><section class="cd wide" aria-labelledby="ft"><h2 id="ft">{head} <small>Open one to see what AI is doing there.</small></h2><ul class="fitm">{fit}</ul><p class="avg">{_t(p['more'])}</p></section>
{_extra(p)}<section class="cd arg" aria-labelledby="tk"><h2 id="tk">{"Classes to try first" if p["id"] == "undecided" else "Classes to plan for"}</h2><ul class="tick">{li(p['take'])}</ul><p class="end">{"Ask an advisor which ones count toward a degree." if p["id"] == "undecided" else "None of these are required. They\u2019re good practice." if p["id"] == "pre-law" else "Every school has its own list, so check early."}</p></section>
<section class="cd toy" id="toy" aria-label="Quick guess"><noscript><p>This quick guess needs JavaScript. Everything else on the page works without it.</p></noscript></section>
<section class="cd" aria-labelledby="nx"><h2 id="nx">What comes next</h2><dl class="nx">{"".join(f"<div><dt>{_t(a)}</dt><dd>{_t(b)}</dd></div>" for a, b in p['next'])}</dl>{tip}</section>
<section class="cd try" aria-labelledby="ak"><h2 id="ak">Ask each college</h2><ul class="qa">{li(p['ask'])}</ul></section>
{pay}{hear}<section class="wide near" aria-labelledby="ot"><h2 id="ot">Other plans</h2><ul class="ms pl">{_plan_chips("", p['id'])}</ul></section></div>
<div class="w links"><a href="../majors.html">All 100 majors</a><a href="compare.html#{p['fit'][0][0]}+{p['fit'][1][0]}">Compare the first two majors</a><a href="challenge.html">Three-major challenge</a><a href="../{PLANS_PDF}">Print these plans (PDF)</a><a href="../index.html?page=majors/{p['id']}.html#mistake">Spot a mistake? Tell us</a></div>
{_src(p['src'], "Names, classes and rules differ by college." + (" Pay is the midpoint for May 2025, and job growth is a government estimate for 2025 to 2035. Both are from the US Bureau of Labor Statistics." if p["job"] else ""))}</div>
<script type="application/json" id="major-data">{data}</script>{_lab(None)}</main>"""

# One guest quote for a plan's page: (guest page name, words from the transcript, who they are)
SAY = {
    "pre-med": ("gabriel-wardi", "asking to volunteer is probably the easiest way in.", "emergency doctor, on trying out a hospital"),
    "pre-law": ("veena-dubal", "you shouldn\u2019t write off law school because of the expense you anticipate. There are ways to fund your way through law school.", "law professor"),
    "pre-vet": ("christopher-longhurst", "I guarantee you that we\u2019ll still have veterinarians and doctors and others delivering healthcare in ten years.", "hospital leader"),
    "engineering": ("noah-kurinsky", "I have a system and a model for how it works. How do I turn that into something novel, a new type of device to do a new type of measurement?", "physicist who took engineering classes"),
    "teaching": ("artemis-spyrou", "I knew that I liked math and physics and was good at them, and I also liked to explain things.", "who planned to teach high school and now teaches at a university"),
    "business": ("jennifer-leonard", "now I\u2019m a small business owner.", "a lawyer who started her own company"),
    "therapist": ("maura-grossman", "To be a really good clinical psychologist, you have to be a really good listener.", "who was a clinical psychologist for close to a decade"),
    "undecided": ("syon-bhanot", "You just have to make a reasonable choice and move on from there", "economist, on not needing the perfect choice"),
}

def _plan_guests(p):
    """(page, name, what they studied) for the guests on a plan's page. The words are in started.py."""
    return [(g, s["name"], f'{s["path"]} Now: {s["now"]}.') for g, s in started.for_plan(p["id"])]

def _plan_print(p):
    by = {t["g"]: t for t in tiles()}; rows = "".join(f'<tr><th scope="row">{e(by[g]["full"])}</th><td>{_t(why)}</td></tr>' for g, why in p["fit"])
    li = lambda r: "".join(f"<li>{_t(x)}</li>" for x in r); right = next(o for o in p["guess"][1] if o[1])
    pay = "; ".join(f"{j[0]}, ${j[1]:,} a year. {j[2]}" for j in p["job"]); ln = '<span class="wl"></span>'
    ex = f"<h3>{_t(p['extra'][0])}</h3><ul>{''.join(f'<li><b>{_t(a)}:</b> {_extra_text(b, False)}</li>' for a, b in p['extra'][2])}</ul>{f'<p>{_t(p['extra'][3])}</p>' if p['extra'][3] else ''}" if p.get("extra") else ""
    gs = f"""<div class="try"><h3>Quick guess: {_t(p['guess'][0])}</h3><p>{" &nbsp; ".join(f'<span class="box" aria-hidden="true"></span>{_t(o[0])}' for o in p['guess'][1])}</p></div>""" if not ex else ""  # a plan with an extra section has no room for the guess
    an = f"<p><b>Answer.</b> {_t(right[0])}. {_t(right[2])}</p>" if gs else ""
    return f"""<section class="major planp"><h2>{e(p['name'])}</h2><p class="take"><b>{_t(p['a'])}</b> {_t(p['b'])}</p>
<h3>{LEADS.get(p['id'], KIND[p['kind']])[1]}</h3><table class="c"><caption class="sr-only">Majors and why they fit</caption><tbody>{rows}</tbody></table><p>{_t(p['more'])}</p>{ex}
<div class="two"><div><b>{"Classes to try first" if p["id"] == "undecided" else "Classes to plan for"}</b><ul>{li(p['take'])}</ul></div><div><b>What comes next</b><ul>{"".join(f"<li><b class='il'>{_t(a)}:</b> {_t(b)}</li>" for a, b in p['next'])}</ul></div></div>{f"<p>{_t(p['tip'])}</p>" if p.get("tip") and not (p.get("extra") and p["extra"][3]) else ""}
{gs}
<h3>Ask each college</h3><ul>{"".join(f"<li>{_t(x)}<br>{ln}</li>" for x in p['ask'])}</ul>{f"<h3>Typical US pay</h3><p>{_t(pay)}.</p>" if pay else ""}
<div class="ans">{an}<p class="src">Names, classes and rules differ by college. <b>Sources and links:</b> pathsofcuriosity.com/{plan_href(p)}</p></div></section>"""

def _options(first): return (f'<option value="">{first}</option>' if first else "") + "".join(f'<optgroup label="{e(v)}">' + "".join(f'<option value="{t["g"]}">{e(t["full"])}</option>' for t in sorted(tiles(), key=lambda t: t["full"]) if t["f"] == k) + "</optgroup>" for k, v in F.items())
def _tool_page(title, lead, body, page): return f"""<main id="main"><div class="mj" style="--c:var(--computing)">
<div class="mh"><div class="w one"><div class="t"><a href="../majors.html">100 college majors</a><h1>{title}</h1><p>{lead}</p></div></div></div>
<div class="w tool"><noscript><p>This page needs JavaScript. The <a href="../majors.html">100 majors</a> work without it.</p></noscript>{body}</div>
<div class="w links"><a href="../majors.html">All 100 majors</a><a href="{'challenge.html' if page == COMPARE else 'compare.html'}">{'Three-major challenge' if page == COMPARE else 'Compare two majors'}</a><a href="../majors.html#print">Printable copies</a><a href="../index.html?page={page}#mistake">Spot a mistake? Tell us</a></div></div></main>"""

PAIRS = [("computer-science software-engineering", "Computer science or software engineering?"), ("nursing health-sciences", "Nursing or health sciences?"), ("psychology social-work", "Psychology or social work?"),
         ("economics business-administration", "Economics or business?"), ("marketing communication-and-media-studies", "Marketing or communication?"), ("biology marine-biology", "Biology or marine biology?")]
def compare_body():
    pairs = "".join(f'<button class="btn" type="button" data-pair="{k}">{v}</button>' for k, v in PAIRS)
    return _tool_page("Compare two majors", "Stuck between two? Put them side by side.", f"""<div id="cmp" hidden><div class="sel"><div><label for="c1">First major</label><select id="c1" autocomplete="off">{_options("")}</select></div><div><label for="c2">Second major</label><select id="c2" autocomplete="off">{_options("")}</select></div></div>
<div class="chips"><button class="btn f" type="button" id="cmpr">Surprise me</button>{pairs}</div><p class="sr-only" role="status" id="cmps"></p></div><div id="cmpo"></div>
<p class="avg">Pay is typical US pay for a year, and new graduates often start lower. {LEAD_NOTE}{SHRINK_NOTE} Sources are on each major\u2019s page.</p>""", COMPARE)

STEPS = [("One I like", "One you like"), ("One I\u2019m curious about", "One you\u2019re curious about"), ("One I\u2019d never heard of", "One you\u2019ve never heard of")]
ASK = ["Which classes here would let me try one of these?", "Where could I study it, and what would it cost?", "Do you know someone who does this work?"]
def challenge_body():
    votes = lambda i: "".join(f'<label><input type="radio" name="v{i}" value="{v}" autocomplete="off"/> {v}</label>' for v in ("Love it", "Maybe", "Not for me"))
    steps = "".join(f'<section class="st" data-k="{a}" aria-labelledby="t{i}"><h2 id="t{i}">{i}. {b}</h2><label for="m{i}">Major</label><select id="m{i}" autocomplete="off">{_options("Choose one")}</select><button class="btn pk" type="button">Pick one for me<span class="sr-only">: {b.lower()}</span></button><div class="so"></div><fieldset><legend>Your vote</legend>{votes(i)}</fieldset><label for="w{i}">What surprised you?</label><input type="text" id="w{i}" maxlength="90" autocomplete="off"/></section>' for i, (a, b) in enumerate(STEPS, 1))
    ask = "".join(f"<li>{x}</li>" for x in ASK)
    return _tool_page("The three-major challenge", "Pick three. Spend two minutes on each. Print your card and show a counselor.", f"""<div id="chal"><p role="status" id="cs">0 of 3 picked.</p><div class="steps" hidden>{steps}</div>
<div class="cw" hidden><div class="btns"><button class="btn f" type="button" id="pr">Print my card</button><a class="btn" href="../{CARD}">Blank card (PDF)</a></div><p class="fine">Nothing you pick or type is sent or saved, so print before you leave this page.</p>
<article id="card" aria-labelledby="ct"><h2 id="ct">My three-major challenge</h2><p>Name: <span class="ln"></span></p><div class="cg"></div><h3>Ask your counselor</h3><ul>{ask}</ul><p class="cf">pathsofcuriosity.com/majors.html</p></article></div></div>""", CHALLENGE)

def _challenge_print():
    ln = '<span class="wl"></span>'
    box = "".join(f'<div class="try"><h3>{b}</h3><p><b>Major:</b> {ln}</p><p><b>One job it can lead to:</b> {ln}</p><p><b>What surprised me:</b> {ln}</p><p><b>My vote:</b> ' + " &nbsp; ".join(f'<span class="box" aria-hidden="true"></span>{v}' for v in ("Love it", "Maybe", "Not for me")) + "</p></div>" for a, b in STEPS)
    return f'<section class="doc chalp"><h2>The three-major challenge</h2><p>Pick three majors at pathsofcuriosity.com/majors.html. Spend two minutes on each, then vote.</p><p><b>Name:</b> {ln}</p>{box}<h3>Ask your counselor</h3><ul>{"".join(f"<li>{x}</li>" for x in ASK)}</ul><p><b>My next step:</b> {ln}</p></section>'

def doc_body(name, title, page, extra=""):
    top, s = front(name); up = "../"
    lead = inline(re.sub(r"^\*\*In one line:\*\* ", "", top), up)
    cards = "".join(f'<section class="cd doc{" arg" if i == 0 else " try" if i == 1 else ""}{" wide" if i == len(s) - 1 and len(s) % 2 else ""}" aria-labelledby="s{i}"><h2 id="s{i}">{_t(k)}</h2>{blocks(v, up)}</section>' for i, (k, v) in enumerate(s.items()))
    return f"""<main id="main"><div class="mj" style="--c:var(--computing)">
<div class="mh"><div class="w one"><div class="t"><a href="../majors.html">100 college majors</a><h1>{title}</h1><p>{lead}</p>{extra}</div></div></div>
<div class="w cards">{cards}</div>
<div class="w links"><a href="../majors.html">All 100 majors</a><a href="../majors.html#print">Printable copies</a><a href="../index.html?page={page}#mistake">Spot a mistake? Tell us</a></div></div></main>"""

def counselors_body(): return doc_body("02-counselors", "The majors guide, for counselors", COUNSELORS, f'<div class="btns"><a class="btn f" href="../{SHEET}">Print this page (PDF)</a></div>')
def method_body(): return doc_body("03-research", "How we made this guide", METHOD)

# ---------- paper: one page for each major ----------
PRINT_CSS = """@page { size: Letter; margin: 0.5in 0.7in 0.65in; @bottom-left { content: "Paths of Curiosity in an AI World \\00b7  CC BY-NC-SA 4.0 \\00b7  pathsofcuriosity.com/majors.html"; font: 9pt "DM Sans", Arial, sans-serif; } @bottom-right { content: counter(page); font: 9pt "DM Sans", Arial, sans-serif; } }
* { box-sizing: border-box; margin: 0; padding: 0; } body { font: 12pt/1.35 "DM Sans", Arial, sans-serif; color: #000; background: #fff; }
h1, h2 { font-family: "Playfair Display", Georgia, serif; line-height: 1.12; } h1 { font-size: 30pt; } h2 { font-size: 25pt; }
h3 { font: 700 14pt/1.2 "Playfair Display", Georgia, serif; margin-top: 13pt; } h1, h2, h3 { break-after: avoid; } p { margin-top: 4pt; } ul, ol { padding-left: 16pt; } li { margin-top: 3pt; break-inside: avoid; }
.major, .doc { break-before: page; } .major:first-child, .doc:first-child { break-before: auto; } .part { font-size: 10pt; margin: 0; } .take { font-size: 13pt; padding-bottom: 8pt; border-bottom: 1.5pt solid #000; }
.t { width: 100%; border-collapse: collapse; margin-top: 4pt; } .t th { text-align: left; font-weight: 500; padding: 3pt 8pt 3pt 0; } .t td { width: 15%; font-size: 11pt; white-space: nowrap; } .t tr { border-bottom: .75pt solid #000; } .box { display: inline-block; width: 10pt; height: 10pt; border: 1pt solid #000; border-radius: 50%; margin-right: 4pt; vertical-align: -1pt; } .sq { border-radius: 2pt; } .num { width: 20pt; border-radius: 2pt; height: 13pt; vertical-align: -3pt; margin-right: 6pt; }
.two { display: grid; grid-template-columns: 1fr 1fr; gap: 10pt; margin-top: 5pt; } .two div, .try { border: 1pt solid #000; border-radius: 6pt; padding: 6pt 9pt 8pt; } .two b { display: block; } .end { font-weight: 600; }
.try { border-width: 1.75pt; margin-top: 13pt; } .try h3 { margin: 0; } .opts { list-style: none; padding: 0; columns: 2; margin-top: 3pt; } .c { width: 100%; border-collapse: collapse; font-size: 10pt; line-height: 1.22; margin-top: 2pt; } .c th, .c td { text-align: left; vertical-align: top; padding: 2pt 8pt 2pt 0; border-bottom: .75pt solid #000; } .c tbody th { width: 27%; } .c td:nth-child(2) { width: 13%; } .c td:nth-child(3) { width: 40%; } .c td:last-child { padding-right: 0; }
.major { font-size: 11pt; line-height: 1.29; } .major h3 { font-size: 13pt; margin-top: 8pt; } .major p { margin-top: 3pt; } .major li { margin-top: 2pt; } .major { position: relative; } .major .part { position: absolute; right: 0; top: 0; margin: 0; font-size: 9pt; } .major .t th { padding: 2pt 8pt 2pt 0; } .major .take { font-size: 12pt; padding-bottom: 6pt; } .major .try { margin-top: 10pt; } .major .try h3 { margin: 0; } .tight { font-size: 10.5pt; line-height: 1.2; } .tight h2 { font-size: 21pt; } .major.tight .take { padding-bottom: 4pt; } .major.tight .end { margin-top: 1pt; } .tight .c { line-height: 1.15; } .tight .ans { line-height: 1.2; margin-top: 6pt; } .tight .c th, .tight .c td { padding: 1pt 8pt 1pt 0; } .major.tight h3 { margin-top: 6pt; } .major.tight .try { margin-top: 7pt; } .major.tight .try h3 { margin: 0; }
.ans { font-size: 10pt; line-height: 1.27; margin-top: 8pt; padding-top: 4pt; border-top: .75pt solid #000; } .src { font-size: 10pt; margin-top: 4pt; }
.intro { font-size: 11pt; line-height: 1.3; } .intro h3 { margin-top: 10pt; } .intro li { margin-top: 2pt; } .toc h3 { margin-top: 8pt; } .toc p { margin-top: 1pt; font-size: 11pt; } .cols { columns: 2; } .sheet { font-size: 12pt; line-height: 1.33; } .sheet h3 { margin-top: 11pt; }
.wl { display: inline-block; width: 62%; border-bottom: 1pt solid #000; height: 15pt; } .chalp p { margin-top: 7pt; }
.planp .two b.il { display: inline; } .planp .wl { width: 90%; } .planp .c tbody th { width: 38%; } .planp .c td:nth-child(2) { width: 62%; } .m-k { display: none; } .sr-only { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); }"""

def _doc(name, title, cls="doc"):
    top, s = front(name)
    return f'<section class="{cls}"><h2>{e(title)}</h2>{blocks(top, links=False) if top else ""}' + "".join(f"<h3>{_t(k)}</h3>{blocks(v, links=False)}" for k, v in s.items()) + "</section>"

# These need slightly smaller type to stay on one page. render_majors.js says so if another one gets too long.
# Printed pages with no room for the episode list (it is on the website)
NO_HEAR = {"nutrition-and-dietetics", "medical-imaging-and-radiation-therapy", "atmospheric-science-and-meteorology", "elementary-education", "secondary-education"}
LONG = {"computer-science", "information-science", "software-engineering", "history", "communication-and-media-studies", "biology", "psychology", "health-care-administration", "criminal-justice-and-criminology", "international-relations", "business-administration", "health-information-and-informatics", "information-technology-and-information-systems", "ethnic-and-gender-studies", "astronomy-and-astrophysics", "anthropology", "biochemistry-and-molecular-biology", "animal-and-veterinary-science", "forestry-wildlife-and-natural-resources", "biomedical-engineering", "philosophy", "health-sciences", "sociology", "social-work", "human-resources", "public-policy-and-administration", "english-literature-and-writing", "urban-planning", "linguistics"}

def _major_print(m):
    d = short()[m["slug"]]; t = next(x for x in tiles() if x["g"] == m["slug"]); box = '<span class="box" aria-hidden="true"></span>'
    rows = "".join(f'<tr><th scope="row">{_t(q[0])}</th>' + "".join(f"<td>{box}{v}</td>" for v in OPT.values()) + "</tr>" for q in d["q"])
    ans = "Who does it today? " + " ".join(f'<b>{_t(q[0])}:</b> {OPT[q[1]].lower().replace("ai", "AI")}. {_t(q[2])}' for q in d["q"])
    game = ""
    if d["toy"] == "order":
        items = sorted(d["td"][2:], key=lambda x: hash_order(x)); game = f'<h3>{_t(d["td"][0].replace("Tap ", "Number ").replace("tap ", "number "))}</h3><ul class="opts">' + "".join(f'<li><span class="box num" aria-hidden="true"></span>{_t(x)}</li>' for x in items) + "</ul>"
        ans += f' <b>The order:</b> {_t(", then ".join(x[0].lower() + x[1:] if not re.match(r"[A-Z]{2}|I ", x) else x for x in d["td"][2:]))}.'
    elif d["toy"] == "pick":
        game = f'<h3>{_t(d["td"][0])}</h3><ul class="opts">' + "".join(f'<li>{box}{_t(o[0])}</li>' for o in d["td"][1]) + "</ul>"; right = [o for o in d["td"][1] if o[1]]
        ans += " <b>Quick question:</b> " + " ".join(f'{_t(o[0])}{"" if o[0][-1] in ".?!" else "."} {_t(o[2])}' for o in right or d["td"][1])
    a = d["arg"]; hear = "".join(f'<li><b>{_t(h[2])}</b> {_t(h[1])}{f", out {h[4]}, 2027" if h[4] else f", {h[3]} minutes"}</li>' for h in d["hear"]) if m["slug"] not in NO_HEAR else ""
    return f"""<section class="major{" tight" if m["slug"] in LONG else ""}">{f'<p class="part">{F[t["f"]]}</p>' if len(t['full']) < 34 else ''}<h2>{e(t['full'])}</h2>{"" if m["slug"] in LONG else f'<p>{_t(what()[m["slug"]])}</p>'}<p class="take">{_t(what()[m["slug"]]) + " " if m["slug"] in LONG else ""}{_t(t['a'])} <b>{_t(t['b'])}</b></p>
<h3>Who does it today? Take a guess.</h3><table class="t"><caption class="sr-only">Who does each task: AI, a person or both</caption><tbody>{rows}</tbody></table>
{game}<h3>{_t(a[0])}</h3><div class="two">{"".join(f'<div><b>{_t(x[0])}</b>{_t(x[1])}</div>' for x in a[1:3])}</div><p class="end">{_t(a[3])}</p>
<div class="try"><h3>Try this: {_t(d['tt'])}</h3><p>{_t(d['tp'])}</p><p><b>You might love it if you like:</b> {_t("; ".join([d['fit'][0]] + [x[0].lower() + x[1:] if not re.match(r"[A-Z]{2}|I |English|Legos|Lego", x) else x for x in d['fit'][1:]]))}.</p></div>
<h3>Where it can lead</h3><table class="c"><thead><tr><th scope="col">Job</th><th scope="col">Typical pay</th><th scope="col">Schooling</th><th scope="col">Jobs by 2035</th></tr></thead><tbody>{"".join(f'<tr><th scope="row">{_t(p[0])}</th><td><b>{f"${p[1]:,}" if p[1] else "No yearly figure"}</b></td><td>{_t(p[2][0])}</td><td>{_t(p[2][1].replace("Jobs ", "").replace(" by 2035", "").capitalize())}{". " + _t(p[2][2]) if p[2][2] else ""}</td></tr>' for p in d['pay'])}</tbody></table>
{f"<h3>Hear it on our show</h3><ul class='cols'>{hear}</ul>" if hear else ""}<div class="ans"><p><b>Answers.</b> {ans}</p><p class="src">Pay is for a year, and new graduates often start lower. {lead_note(str(d["pay"]))} <b>Sources and links:</b> pathsofcuriosity.com/{href(m)}</p></div></section>"""

def hash_order(x):
    import hashlib
    return hashlib.md5(x.encode()).hexdigest()

def print_docs():
    """output file -> (title, html) for render_majors.js"""
    page = lambda title, body: f'<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><title>{e(title)}</title><link rel="stylesheet" href="FONTS"><style>{PRINT_CSS}</style></head><body><main>{body}</main></body></html>'
    top, s = front("01-introduction"); title = "What is AI doing to your major?"; cant = next(k for k in s if k.startswith("Can"))
    use, about = "How to use this guide", "About the pay and job numbers"
    intro = lambda keys: "".join(f"<h3>{_t(k)}</h3>{blocks(s[k], links=False)}" for k in keys)
    how = '<p class="src">Free to share and adapt for non-commercial use with credit, under the same license (CC BY-NC-SA 4.0). We used AI tools to research and write this guide. Every fact links to its source online at pathsofcuriosity.com/majors.html.</p>'
    toc = '<section class="doc toc"><h2>The 100 majors</h2>' + "".join(f'<h3>{v}</h3><p>{e("; ".join(t["full"] for t in tiles() if t["f"] == k))}</p>' for k, v in F.items()) + "</section>"
    toc_page = toc
    by = {m["slug"]: m for m in all_majors()}; pages = lambda k: "".join(_major_print(by[t["g"]]) for t in tiles() if k in (None, t["f"]))
    out = {WHOLE: page(title, f'<section class="doc intro"><h1>{title}</h1>{blocks(top, links=False)}{intro([use, about, cant])}{how}</section>{toc}' + _doc("02-counselors", "For counselors", "doc sheet") + pages(None) + _doc("03-research", "How we made this guide", "doc intro")),
           SHEET: page("The majors guide, for counselors", _doc("02-counselors", "The majors guide, for counselors", "doc sheet").replace("</section>", how + "</section>"))}
    out[PLANS_PDF] = page("Pre-med, pre-law and other plans", "".join(_plan_print(p) for p in plan_list()))
    out[CARD] = page("The three-major challenge", _challenge_print() + toc_page)
    for k, v in F.items():
        names = [t["full"] for t in tiles() if t["f"] == k]
        out[pdf(k)] = page(f"{title} {v}", f'<section class="doc toc"><h1>{v}</h1><p>{len(names)} of the 100 majors in our free guide, \u201c{title}\u201d</p><h3>In this part</h3><ul class="cols">{"".join("<li>" + e(n) + "</li>" for n in names)}</ul>{intro([use, about])}{how}</section>' + pages(k))
    return out

if __name__ == "__main__":  # used by tools/handouts/render_majors.js: writes the pages to print into a folder
    import json
    out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True); jobs = []
    for i, (f, h) in enumerate(print_docs().items()):
        (out / f"{i}.html").write_text(h.replace("FONTS", (HERE.parents[2] / "fonts" / "fonts.css").as_uri()), encoding="utf-8"); jobs.append([f"{i}.html", f])
    print(json.dumps(jobs))
