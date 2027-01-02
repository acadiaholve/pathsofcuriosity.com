"""The Explore menu: the same groups and links in every menu on the site (looks: css/explore.css, keys: js/explore.js).

header() in build_site.py uses menu(). The home page, the quizzes, the career maps and 404.html have their own menus, so
sync() rewrites the part between the explore markers there. To change a link, edit GROUPS and run build_site.py.
Keep it easy to scan: about ten links, each with a few plain words."""
import html, re

GROUPS = [
    ("Find your path", [
        ("Career quiz", "Seven questions, then jobs to look up", "career-quiz.html"),
        ("100 college majors", "How AI is changing each one", "majors.html"),
        ("Pre-med, pre-law and more", "Which majors fit each plan", "majors.html#plans"),
        ("Compare two majors", "See them side by side", "majors/compare.html"),
        ("Career library", "What jobs pay, and ways in", "careers.html"),
        ("Compare two jobs", "Pay, schooling and AI", "compare-jobs.html"),
        ("More ways in than college", "Apprenticeships, certificates and more", "other-ways.html"),
        ("Paying for it", "Grants, loans and free tools", "paying.html")]),
    ("Hear from our guests", [
        ("Every guest\u2019s map", "24 real paths, side by side", "guest-maps.html"),
        ("Guest Bookshelf", "Books they wrote and recommend", "bookshelf.html"),
        ("Big questions", "Can AI be fair? See what they said", "topic-finder.html#questions"),
        ("Short clips", "A few minutes from each interview", "clip-guide.html"),
        ("AI words", "What they mean, in plain English", "ai-words.html"),
        ("AI for schoolwork", "Use it and still learn", "ai-for-school.html")]),
    ("Try something", [
        ("Games", "Do a small part of a real job", "games.html"),
        ("Three-major challenge", "Pick three, then print a card", "majors/challenge.html"),
        ("Make your own map", "Your stops so far, on one card", "my-map.html"),
        ("Email someone", "Write to a person whose job you like", "email-someone.html"),
        ("Free resources", "Maps, quizzes and guides to print", "index.html#resources")]),
]
A, B = "<!-- explore:start (made by explore.py) -->", "<!-- explore:end -->"
OWN = {"index.html": "", "404.html": "/", **{f"Q{q} Resources/{n}": "../" for q, ns in {
    1: ("Career_Landscape_Map_-_AI_in_Healthcare (1).html", "whats_your_spark_quiz.html"), 2: ("Q2_Career_Landscape_Map.html", "Q2_Whats_Your_Spark_Quiz.html"),
    3: ("Q3_Career_Landscape_Map.html", "Q3_Whats_Your_Spark_Quiz.html"), 4: ("Q4_Career_Landscape_Map.html", "Q4_Whats_Your_Spark_Quiz.html")}.items() for n in ns}}

def menu(up):
    e = html.escape; out = []
    for i, (name, links) in enumerate(GROUPS, 1):
        items = "".join(f'<li><a class="xp-a" href="{up}{h}"><b>{e(t)}</b> <span>{e(d)}</span></a></li>' for t, d, h in links)
        out.append(f'<div class="xp-g"><p class="xp-h" id="xp-{i}">{e(name)}</p><ul aria-labelledby="xp-{i}">{items}</ul></div>')
    return f'<details class="xp"><summary>Explore</summary><div class="xp-panel">{"".join(out)}</div></details>'

def css(up, ver): return f'<link rel="stylesheet" href="{up}css/explore.css?v={ver("css/explore.css")}"/>\n'
def js(up, ver): return f'<script src="{up}js/explore.js?v={ver("js/explore.js")}"></script>\n'

def sync(out, ver):
    for rel, up in OWN.items():
        f = out / rel; old = s = f.read_text(encoding="utf-8")
        if s.count(A) != 1: raise SystemExit(f"{rel}: explore markers not found")
        here = menu(up).replace('href="index.html#', 'href="#') if rel == "index.html" else menu(up)
        s = re.sub(re.escape(A) + ".*?" + re.escape(B), lambda m: A + here + B, s, flags=re.S)
        s = re.sub(r'<link rel="stylesheet" href="[^"]*css/explore\.css[^>]*>\n|<script src="[^"]*js/explore\.js[^>]*></script>\n', "", s)
        i = s.index("</head>"); s = s[:i] + css(up, ver) + s[i:]
        i = s.rfind("</body>"); i = len(s) if i < 0 else i  # one map has no closing tag, which browsers allow
        s = s[:i] + ("" if s[:i].endswith("\n") else "\n") + js(up, ver) + s[i:]
        if s != old: f.write_text(s, encoding="utf-8")
