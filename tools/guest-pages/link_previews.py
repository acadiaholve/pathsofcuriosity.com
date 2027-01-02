"""Link previews: the picture, title and text shown when a page is shared by email, text or social media.

Pictures are 1200 x 630 JPEGs in img/share/, drawn from CARDS below.
build_site.py adds the tags to every page. After changing a name, role or card text, run
  node tools/guest-pages/render_previews.js .
  python3 tools/guest-pages/build_site.py .
(the build says so if a picture is missing or out of date).
Cards use words and line icons only: no guest photos.
"""
import hashlib, html, json, pathlib, re, sys, urllib.parse
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from site_data import SERIES, YEAR, NEXT, NEXT_YEAR, guests, next_guests
import transcripts, careers, lessons, majors, visitor_pages
from quarter_icons import ICONS, SITE_ICONS

SITE = "https://pathsofcuriosity.com"
SITE_NAME = "Paths of Curiosity in an AI World"
START, END = "<!-- link preview:start -->", "<!-- link preview:end -->"
MIC = ('<rect x="9" y="3" width="6" height="11" rx="3" stroke="#e8b84b"/>'
       '<path d="M5.5 11a6.5 6.5 0 0 0 13 0M12 17.5V21M8.5 21h7" stroke="#5b87f5"/>')

def strip_tags(s): return html.unescape(re.sub(r"<[^>]+>", "", s or ""))

def shorten(s, n=200):
    """Whole sentences up to n characters, so a preview never stops mid-thought."""
    if len(s) <= n: return s
    out = ""
    for part in re.split(r"(?<!Dr\.)(?<!Prof\.)(?<=[a-z0-9%\")][.?!]) (?=[A-Z])", s):
        if len(out) + len(part) + 1 > n: break
        out = (out + " " + part).strip()
    return out or s[:n].rsplit(" ", 1)[0] + "\u2026"

def cards():
    """page path -> eyebrow, title, sub, icon svg, image name, and (for pages without one) a description"""
    c = {}
    def add(rel, img, eyebrow, title, sub, icon, desc=None, alt=None):
        c[rel] = dict(img=f"img/share/{img}.jpg", eyebrow=eyebrow, title=title, sub=sub, icon=icon, desc=desc,
                      alt=alt or f"{title}{'' if title[-1] in '?!' else '.'} {sub}")
    add("index.html", "home", "A student-created podcast", "Exploring Tomorrow\u2019s Careers Through the Lens of AI", "Hosted by Acadia Holve, produced by Alora Holve", MIC)
    for g in guests():
        add(f"guests/{g['slug']}.html", f"guest-{g['slug']}", f"Year {YEAR - 2025} \u00b7 Q{g['q']} \u00b7 Episode {g['ep']}", g["name"], g["role_short"], ICONS[g["q"]],
            shorten(strip_tags(g["episode"]["focus"])))
    for g in next_guests():
        add(f"guests/{g['slug']}.html", f"guest-{g['slug']}", f"Year {g['year'] - 2025} \u00b7 Q{g['q']} \u00b7 Episode {g['ep']}", g["name"], g["role_short"], ICONS[NEXT["icon"]],
            shorten(strip_tags(g["episode"]["focus"])))
    for q, s in SERIES.items():
        add(f"series/{YEAR}-q{q}.html", f"series-{YEAR}-q{q}", f"Q{q} {YEAR} series", s["title"], s["sub"], ICONS[q])
        add(f"topics/{s['topic']}.html", f"topic-{s['topic']}", "Browse by topic", s["title"], s["areas"], ICONS[q])
    add(f"series/{NEXT_YEAR}-q{NEXT['q']}.html", f"series-{NEXT_YEAR}-q{NEXT['q']}", f"Q{NEXT['q']} {NEXT_YEAR} series", NEXT["title"], f"Starts {NEXT['starts']}", ICONS[NEXT["icon"]])
    add("teach-this.html", "teach-this", "For educators", "Teach This", "Free classroom guides, student handouts and a one-class plan", SITE_ICONS["board"])
    add("clip-guide.html", "clip-guide", "For educators", "Clip Guide", "Short parts of our interviews to play in class, with a question to ask", MIC)
    add("lessons.html", "lessons", "For educators", "A Lesson for Every Interview", "Teacher pack, student worksheet and printed clips, all free", SITE_ICONS["board"])
    for s in lessons.LESSONS: c[lessons.href(s)] = dict(c["lessons.html"], desc=None)  # each lesson page shares the picture
    add("families.html", "families", "For families", "Listen Together", "A first episode to try and questions to ask", MIC)
    add("counselors.html", "counselors", "For counselors", "Career Conversations", "A 15-minute one-on-one and a 25-minute group lesson", SITE_ICONS["map"])
    add("bookshelf.html", "bookshelf", "From our guests", "Guest Bookshelf", "Books our guests wrote and the ones they recommend", SITE_ICONS["book"])
    add("year-1.html", "year-1", f"Year 1 \u00b7 {YEAR}", f"The {YEAR} Season", "Four series and 24 guests on how AI is changing their work", MIC)
    add("episodes.html", "episodes", "Listen", "All Episodes", "Every conversation, by year and topic", MIC)
    add("about.html", "about", "The hosts", "Meet Acadia and Alora", "The two sisters behind the podcast", MIC)
    add("be-a-guest.html", "be-a-guest", "For guests", "Be a Guest", "What we talk about and what happens to your interview", MIC)
    add("how-we-make-it.html", "how-we-make-it", "Behind the show", "How We Make It", "Who does what, how we check it, and where AI helps", MIC)
    add("feedback.html", "feedback", "For educators", "Used it with students?", "Tell us how it went", SITE_ICONS["mail"])
    add("press.html", "press", "Press kit", "Press", "Fact sheet, story ideas, guest list and photos", SITE_ICONS["mail"])
    add("careers.html", "careers", "For students", "Career Library", "What the work is like, what it pays and how people get in", SITE_ICONS["compass"])
    add("career-quiz.html", "career-quiz", "For students", "Career Quiz", "Find an episode to start with and jobs to look up", SITE_ICONS["spark"])
    add("games.html", "games", "For students", "Play a Game", "Try a small part of 47 jobs", SITE_ICONS["spark"])
    for rel, v in visitor_pages.PAGES.items():
        img, *words, icon = v["card"]; add(rel, img, *words, SITE_ICONS[icon])
    # Each job page shares the library's picture
    for j in careers.CAREERS: c[careers.href(j)] = dict(c["careers.html"], desc=None)
    add("majors.html", "majors", "For students", "100 College Majors", "How AI is changing each one, and one free thing to try", SITE_ICONS["compass"])
    # Every page of the majors guide shares its picture
    for rel in [majors.COUNSELORS, majors.METHOD, majors.COMPARE, majors.CHALLENGE] + [majors.href(m) for m in majors.all_majors()] + [majors.plan_href(p) for p in majors.plan_list()]: c[rel] = dict(c["majors.html"], desc=None)
    add("topic-finder.html", "topic-finder", "Search our interviews", "Topic Finder", "Ask a question about AI and see what each guest said", SITE_ICONS["compass"])
    # The question pages share the topic finder's picture
    for q in json.loads((pathlib.Path(__file__).resolve().parent / "topic_questions.json").read_text(encoding="utf-8")):
        c[f"questions/{q['slug']}.html"] = c["topic-finder.html"]
    # Transcripts share the guest's picture, and their list shares the home picture
    for g in guests():
        if transcripts.has(g): c[transcripts.href(g)] = dict(c[f"guests/{g['slug']}.html"], desc=None)
    for r in transcripts.recaps([dict(q=q, ep=7) for q in SERIES], SERIES): c[transcripts.href(r)] = dict(c[f"series/{YEAR}-q{r['q']}.html"], desc=None)
    c["transcripts.html"] = c["index.html"]
    c["start-here.html"] = c["index.html"]
    # Policy pages share the home picture
    for p in ("privacy.html", "accessibility.html"): c[p] = c["index.html"]
    maps = {1: "Q1 Resources/Career_Landscape_Map_-_AI_in_Healthcare (1).html"}
    quiz = {1: "Q1 Resources/whats_your_spark_quiz.html"}
    for q, s in SERIES.items():
        add(maps.get(q, f"Q{q} Resources/Q{q}_Career_Landscape_Map.html"), f"map-q{q}", "Free resource", "Career Landscape Map", s["title"], SITE_ICONS["map"],
            f"A free map of careers in {s['title']}: the paths in this field, how AI is changing them, and where our guests sit.")
        add(quiz.get(q, f"Q{q} Resources/Q{q}_Whats_Your_Spark_Quiz.html"), f"quiz-q{q}", "Free quiz", "What\u2019s Your Spark?", s["title"], SITE_ICONS["spark"],
            f"A free quiz for students: find out which corner of {s['title']} fits how you think.")
    return c

def key(card):
    return hashlib.sha1("|".join(card[k] for k in ("eyebrow", "title", "sub", "icon")).encode()).hexdigest()[:10]

def card_html(card):
    e = html.escape
    n = len(card["title"])
    size = 104 if n <= 14 else 88 if n <= 24 else 72 if n <= 34 else 64
    return f'''<div class="card" data-img="{card['img']}"><div class="txt"><p class="eye">{e(card['eyebrow'])}</p><h1 style="font-size:{size}px">{e(card['title'])}</h1><p class="sub">{e(card['sub'])}</p></div>
<div class="pic"><svg viewBox="0 0 24 24" fill="none" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round">{card['icon']}</svg></div>
<p class="foot"><b>Paths of <i>Curiosity</i></b> in an AI World<span>pathsofcuriosity.com</span></p></div>'''

SHEET_CSS = '''*{box-sizing:border-box;margin:0;padding:0}body{background:#000}
.card{position:relative;width:1200px;height:630px;overflow:hidden;color:#e8f0fa;font-family:'DM Sans',Arial,sans-serif;background:linear-gradient(150deg,#07090f 0%,#081e6a 55%,#0f38a0 100%)}
.txt{position:absolute;left:72px;top:0;width:700px;height:510px;display:flex;flex-direction:column;justify-content:center}
.eye{font-size:32px;font-weight:600;color:#e8b84b;margin-bottom:18px}
h1{font-family:'Playfair Display',Georgia,serif;font-weight:900;line-height:1.04;letter-spacing:-.01em;text-wrap:balance}
.sub{font-size:36px;line-height:1.3;color:#d3ddf0;margin-top:24px;text-wrap:balance}
.pic{position:absolute;right:72px;top:95px;width:320px;height:320px;border-radius:50%;background:#0d1545;border:3px solid rgba(91,135,245,.55);display:grid;place-items:center}
.pic svg{width:200px;height:200px}
.foot{position:absolute;left:72px;right:72px;bottom:40px;padding-top:24px;border-top:2px solid rgba(91,135,245,.45);font-size:30px;color:#d3ddf0;display:flex;gap:.3em}
.foot b{color:#fff;font-weight:700}.foot i{font-style:normal;color:#8fadf8}.foot span{margin-left:auto;color:#e8b84b;font-weight:600}'''

def sheet(repo):
    """One page with every picture on it, for render_previews.js"""
    seen = {c["img"]: c for c in cards().values()}
    base = (pathlib.Path(repo).resolve() / "fonts" / "fonts.css").as_uri()
    return f'<!DOCTYPE html><meta charset="utf-8"><link rel="stylesheet" href="{base}"><style>{SHEET_CSS}</style>' + "".join(map(card_html, seen.values()))

def tags(rel, title, desc, card, ver):
    e = html.escape
    url = f"{SITE}/" + ("" if rel == "index.html" else urllib.parse.quote(rel))
    short = title.replace(f" \u00b7 {SITE_NAME}", "").replace(f" | {SITE_NAME}", "").removesuffix(" \u00b7 Paths of Curiosity")
    meta = [("og:type", "website"), ("og:site_name", SITE_NAME), ("og:title", short), ("og:description", card["desc"] or desc), ("og:url", url),
            ("og:image", f"{SITE}/{card['img']}?v={ver(card['img'])}"), ("og:image:width", "1200"), ("og:image:height", "630"), ("og:image:alt", card["alt"])]
    return "\n".join([START, f'<link rel="canonical" href="{e(url)}"/>'] + [f'<meta property="{k}" content="{e(v)}"/>' for k, v in meta]
                     + ['<meta name="twitter:card" content="summary_large_image"/>', END])

def add_tags(repo, ver):
    """Put the tags in every page listed in cards(). Safe to run again: it replaces its own block."""
    repo = pathlib.Path(repo); all_cards = cards(); stale = set()
    mf = repo / "img" / "share" / "cards.json"
    made = json.loads(mf.read_text()) if mf.exists() else {}
    for rel, card in all_cards.items():
        if made.get(card["img"]) != key(card) or not (repo / card["img"]).exists(): stale.add(card["img"])
        p = repo / rel; s = p.read_text(encoding="utf-8")
        s = re.sub(re.escape(START) + ".*?" + re.escape(END) + "\n?", "", s, flags=re.S)
        title = html.unescape(re.search(r"<title>(.*?)</title>", s, re.S)[1].strip())
        m = re.search(r'<meta name="description" content="(.*?)"', s)
        if not m:
            s = re.sub(r"(</title>\n?)", lambda t: t[1] + f'<meta name="description" content="{html.escape(card["desc"])}"/>\n', s, count=1)
        desc = html.unescape(m[1]) if m else card["desc"]
        # right after the description, near the top, where every app looks
        s = re.sub(r'(<meta name="description"[^>]*>\n)', lambda d: d[1] + tags(rel, title, desc, card, ver) + "\n", s, count=1)
        p.write_text(s, encoding="utf-8")
    if stale: print("LINK PREVIEW PICTURES OUT OF DATE, run render_previews.js then build again:", ", ".join(sorted(stale)))

if __name__ == "__main__":
    # used by render_previews.js: --sheet prints the page to draw, --keys prints cards.json
    if sys.argv[2] == "--sheet": print(sheet(sys.argv[1]))
    else: print(json.dumps({c["img"]: key(c) for c in cards().values()}, indent=1, sort_keys=True))
