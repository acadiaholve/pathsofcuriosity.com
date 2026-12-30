"""The light view: navy text on cream, which every page opens in. The button at the top switches to the dark view.

build_site.py runs this first. It reads each style sheet in css/ (and the styles inside index.html, 404.html and the
quizzes and career maps), works out a light color for every dark one, and writes the result in a marked block at the
end of the same file. Never edit that block: change the normal rule above it, or the lists below, and rebuild.

  PALETTE          the whole palette (Acadia, Dec 30: really pale, colors that go together, professional): cream page,
                   near-white cards, navy text, navy buttons, blue links, and four pale tints. Don't add bright colors.
  BG, TEXT, LINE   color in the dark view -> color in the light view, by what it colors. Others are worked out from how dark they are.
  KEEP             parts that keep their own colors in both views (book covers, colored buttons, posters)
  EXTRA            rules written by hand for what the lists can't work out
  SKIP             files that are already light

The button and its script are in js/light-view.js. The choice travels in the page address (?view=dark). Nothing is saved.
"""
import pathlib, re, sys
A, B = "/* LIGHT VIEW: made by tools/guest-pages/light_view.py. Don't edit below this line. */", "/* END LIGHT VIEW */"
ON = 'html[data-view="light"]'
SKIP = {"job-games.css", "visitors.css", "games.css"}
INLINE = ["index.html", "404.html"] + [f"Q{q} Resources/{f}" for q, fs in {
    1: ("Career_Landscape_Map_-_AI_in_Healthcare (1).html", "whats_your_spark_quiz.html"), 2: ("Q2_Career_Landscape_Map.html", "Q2_Whats_Your_Spark_Quiz.html"),
    3: ("Q3_Career_Landscape_Map.html", "Q3_Whats_Your_Spark_Quiz.html"), 4: ("Q4_Career_Landscape_Map.html", "Q4_Whats_Your_Spark_Quiz.html")}.items() for f in fs]
# PALETTE
CREAM, CARD, INK, SOFT, GRAY, BLUE, TEAL, RUST, EDGE, RULE = "#f7f4ed", "#fffdf9", "#0a1140", "#2c345a", "#4a5578", "#0f38a0", "#0b6557", "#8a2a1c", "#66749c", "#d5d2c8"
SKY, MINT, LILAC, BUTTER, PALE, SAND = "#e9f2ff", "#e5f5f1", "#f1edfc", "#fdf5dc", "#f1f5fc", "#efece3"

# What the shared names mean in the light view
VARS = {"--white": INK, "--text": SOFT, "--gray": GRAY, "--gold": BLUE, "--cobalt-light": BLUE, "--teal-light": BLUE, "--navy": SKY, "--panel": CARD, "--off-white": CREAM,
        "--line": RULE, "--focus": BLUE, "--teal-pale": CARD, "--teal-mid": "#c9d8fb", "--gray-light": CREAM, "--gold-pale": BUTTER, "--gold-light": BUTTER,
        # majors: nine groups, all from the same pale family. Each group is always named in words too
        "--health": MINT, "--science": "#ebf4e6", "--computing": SKY, "--engineering": "#faf0e3", "--business": BUTTER, "--society": LILAC, "--education": "#f3ede4", "--humanities": "#e3f3f6", "--arts": "#f0eef6"}
BG = {"#081e6a": SKY, "#060d36": SKY, "#0f38a0": SKY, "#0d1545": CREAM, "#07090f": CREAM, "#0a1238": "#fff", "#22307c": "#dfe9fb", "#3a4a9c": "#c9d8fb", "#33407f": "#dfe3f3",
      "#c0e0ff": SKY, "#cbf2b6": MINT, "#ffd0ee": LILAC, "#fff4ae": BUTTER, "#e0d4ff": LILAC, "#f3d98f": BUTTER, "#ffc4bb": MINT, "#ffd09c": "#faf0e3", "#ecdfce": "#f3ede4", "#b0f1e8": "#e3f3f6", "#e8b84b": BUTTER, "#f1cf7e": BUTTER,
      "var(--gold)": BUTTER, "var(--teal)": SKY, "var(--white)": CREAM, "var(--dark)": SAND}
TEXT = {"#fff": INK, "white": INK, "#e8f0fa": INK, "#a8b4cc": GRAY, "#8892b0": GRAY, "#b4bccd": GRAY, "#c084fc": BLUE,
        "var(--navy)": INK, "var(--dark)": INK, "var(--c)": INK, "var(--cobalt)": BLUE, "var(--teal)": BLUE}
PANEL = {"#255ff1": SKY, "#1a2a6a": "#dfe9fb", "var(--teal-light)": SKY}  # the colored title bars of the quizzes and career maps
LINE = {"#fff": INK, "#7f9cf0": EDGE, "#8fb0ff": EDGE, "#5b87f5": EDGE, "#e8f0fa": INK, "var(--gold)": RULE, "#e8b84b": RULE}
# Colored buttons turn navy with white text
BUTTON = re.compile(r"var\(--(cobalt|cobalt-light|royal|ink|a)\)|#255ff1|#5a68b8|#2538a0|#2a4bbf|#0a1140|#5b87f5", re.I)
GOLDEN = re.compile(r"var\(--gold\)|#e8b84b|#f1cf7e", re.I); PRESS = re.compile(r"btn|button|play|aria-|skip|pf-mk|submit")

# Selectors left alone in both views
KEEP = {"bookshelf.css": r"\.(cover|c\d|s\d|thing|plate|guest|open-book|page-|part|hard|lines|kind)\b|^\.js ",
        "majors.css": r"\.(bub|lake|mars|days|sign|film|beat)\b|#card",
        "pages.css": r"\.(feedback|g-band|three|back)\b",
        "index.html": r"\.(contact-form|form-group|ask-note|logo-container|nav-logo-mark)\b"}
THIN = "box-shadow: inset 0 0 0 1px rgba(10,17,64,.14);"
EXTRA = {
"pages.css": """
.band.alt { background: #fffdf9; } .hero { border-bottom: 1px solid #d5d2c8; } .feedback { --navy: #0a1140; } [style*="#8fb0ff"] { color: #0f38a0 !important; }
.site-nav { background: #fffdf9; border-color: #d5d2c8; } .nav-search { color: #0a1140; } .nav-links a { color: #2c345a; } .nav-links a:hover, .nav-links a[aria-current] { color: #0f38a0; }
footer.site { background: #efece3; border-color: #d5d2c8; } .mj-chips.mj-chips.mj-chips.mj-chips li a, .sf-try button { """ + THIN + """ }
""",
"bookshelf.css": """
.s0, .c1 { background: #d9e6fc; color: #0a1140; } .s1, .c0 { background: #fdf0cc; color: #0a1140; } .s2 { background: #e9f2ff; color: #0a1140; } .s4 { background: #ece4d6; color: #0a1140; } .s5, .c3 { background: #d9eee8; color: #0a1140; } .s6, .c4 { background: #e4ddf5; color: #0a1140; }
.cover.podcast { background: #e4ddf5; color: #0a1140; } .cover.podcast i { background: radial-gradient(circle, #0a1140 0 2px, transparent 2.4px) 0 0/11px 11px; } .say .kind { color: #0f38a0; } .shelves { border-color: #d9ceb8; background: #fffdf9; } .guest { background: none; } .guest h3 { background: #d9ceb8; border-top-color: #efe6d4; box-shadow: 0 4px 6px rgba(10,17,64,.14); } .say::before { background: #efe6d4; border-bottom-color: #d9ceb8; }
.js .plate[aria-expanded="true"] { background: #0a1140; color: #fff; } .thing, .cover { box-shadow: 0 2px 5px rgba(10,17,64,.16), inset 0 0 0 1px rgba(10,17,64,.12); } .start { background: #fffdf9; } .thing:focus-visible, .plate:focus-visible { outline-color: #0f38a0; }
""",
"majors.css": ".key a, .ms a { " + THIN + " } .toy svg, .toy p.ink, .toy .fz { background: #0a1140; border-radius: 10px; } .cd.toy { color: #0a1140; } .seq button[aria-pressed=true] { background: #b9cdf5; border-color: #0f38a0; } .bub:nth-child(2) { background: #efece3; } .bub:nth-child(2) h3, .bub:nth-child(2) p { color: #0a1140; } .toy .fz .btn { color: #fff; border-color: #fff; } .toy .btn.f { background: #0a1140; border-color: #0a1140; color: #fff; }",
"index.html": """
body { background: #fffdf9; } nav { background: rgba(255,253,249,.98); border-color: #d5d2c8; } .nav-search { color: #0a1140; } .hero-glow, .hero-glow-2 { display: none; }
h1 em { background: none; color: #0f38a0; -webkit-text-fill-color: #0f38a0; } .res-tab.active, .res-tab.active * { color: #fff; opacity: 1; } .hero-do a { """ + THIN + """ }
"""}

def inline(html, name):
    """Colors written inside the page's own style attributes."""
    out = []
    for st in sorted(set(re.findall(r'style="([^"]*(?:#|rgba?\(|white|var\()[^"]*)"', html))):
        if d := light_rule("", st, name in ("spark", "map")): out.append(f'{ON} [style="{st}"] {{ ' + "; ".join(x.replace(" !important", "") + " !important" for x in d) + "; }")
    return "\n".join(out)

def rgb(c):
    """(red, green, blue, how solid) or None."""
    if m := re.match(r"rgba?\((\d+),(\d+),(\d+)(?:,([\d.]+))?\)", c): return int(m[1]), int(m[2]), int(m[3]), float(m[4] or 1)
    h = c[1:]
    if c[0] != "#" or len(h) not in (3, 6): return None
    return tuple(int(x, 16) for x in (re.findall("..", h) if len(h) == 6 else [d * 2 for d in h])) + (1,)

def swap(value, table, more={}):
    """The light version of one CSS value, or None if it doesn't change."""
    def one(m):
        c = m.group(0); k = c.lower().replace(" ", "")
        if k in more: return more[k]
        if k in table: return table[k]
        v = rgb(k)
        if not v: return c
        R, G, Bl, al = v; lum = (2 * R + 7 * G + Bl) / 10
        if table is BG:
            if min(R, G, Bl) > 220: return c if al == 1 else f"rgba(10,17,64,{min(al, .06):g})"
            if lum < 60 and al > .3: return MINT if G > Bl and G > R else CARD
            if lum < 60: return "rgba(10,17,64,.05)" if al > .05 else c
        if table is TEXT and lum > 95:
            if al < .7: return GRAY
            if R > Bl + 50: return RUST if G < R - 70 and G < 150 else BLUE
            if G > R + 40 and G > Bl + 20: return TEAL
            return BLUE if Bl > R + 45 else SOFT
        if table is LINE and min(R, G, Bl) > 220 and al < 1: return RULE
        return c
    new = re.sub(r"var\(--[\w-]+\)|#[0-9a-fA-F]{3,8}\b|rgba?\([^)]*\)|(?<![\w-])white\b", one, value)
    return new if new != value else None

def light_rule(sel, body, panels=False):
    """Light declarations for one rule."""
    decl = [(p.strip(), v.strip()) for p, _, v in (d.partition(":") for d in re.split(r";(?![^(]*\))", body)) if v.strip()]
    bg = next((v for p, v in decl if p in ("background", "background-color")), "")
    if "gradient" in bg:
        if not re.search(r"var\(--(navy|royal|cobalt|dark)\)|#081e6a|#07090f", bg): return []
        return ["background: " + SKY, "color: " + INK] if "160deg" in bg else ["background: " + INK]
    button = bool(BUTTON.search(bg)) and (not panels or bool(PRESS.search(sel))) or bool(GOLDEN.search(bg) and PRESS.search(sel))
    out = []
    for p, v in decl:
        if p == "--m" and (new := swap(v, BG)): out.append(f"--m: {new}")
        if p.startswith("--"): continue
        imp = " !important" if "!important" in v else ""; bare = v.replace("!important", "").strip(); new = None
        if p in ("background", "background-color"): new = (SOFT if ":hover" in sel else INK) if button else INK if sel.endswith("nav-toggle span") else swap(bare, BG, PANEL if panels else {})
        elif p in ("color", "fill", "stroke"): new = "#fff" if button else swap(bare, TEXT)
        elif p.startswith(("border", "outline", "box-shadow")) and "radius" not in p: new = re.sub(GOLDEN, INK, bare) if button else swap(bare, LINE, {"var(--gold)": INK} if PRESS.search(sel) else {})
        if new and re.fullmatch(r"border(-top|-right|-bottom|-left)?|outline", p):  # only the color, so a rule that removes the line still does
            c = re.findall(r"var\([^)]*\)|#[0-9a-fA-F]{3,8}|rgba?\([^)]*\)", new)
            if not c: continue
            p, new = p + "-color", c[-1]
        if new: out.append(f"{p}: {new}{imp}")
    return out

def rules(css):
    """(media, selector, body) for each rule, skipping print, high-contrast and animation blocks."""
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S); i = 0; out = []
    while (j := css.find("{", i)) != -1:
        head = css[i:j].strip(); d = 1; k = j + 1
        while d and k < len(css): d += {"{": 1, "}": -1}.get(css[k], 0); k += 1
        inner = css[j + 1:k - 1]; i = k
        if head.startswith("@media"):
            if not re.search(r"print|forced-colors|reduced-motion", head): out += [(head, s, b) for _, s, b in rules(inner)]
        elif not head.startswith("@"): out.append(("", head, inner))
    return out

def split(sel): return [s.strip() for s in re.split(r",(?![^()]*\))", sel) if s.strip()]
def scoped(s): return ON + (" " + s if not re.match(r"(html|:root)\b", s) else re.sub(r"^(html|:root)", "", s))

def light(name, css):
    keep = re.compile(KEEP.get(name, r"$^")); out = []; last = ""
    def add(media, line):
        nonlocal last
        if media != last:
            if last: out.append("}")
            if media: out.append(media + " {")
            last = media
        out.append(line)
    names = {p for _, s, b in rules(css) if s == ":root" for p in re.findall(r"(--[\w-]+)\s*:", b)} | ({"--focus"} if name == "pages.css" else set())
    if names & set(VARS): add("", ON + " { " + " ".join(f"{k}: {v};" for k, v in VARS.items() if k in names) + " color-scheme: light; }")
    if more := [f"{p}: {new};" for _, r, b in rules(css) if r == ":root" for p, v in re.findall(r"(--[\w-]*bg)\s*:\s*([^;]+)", b) if (new := swap(v.strip(), BG))]: add("", ON + " { " + " ".join(more) + " }")
    for media, sel, body in rules(css):
        if sel == ":root": continue
        ss = [s for s in split(sel) if not keep.search(s)]
        if ss and (d := light_rule(sel, body, name in ("spark", "map"))): add(media, ", ".join(map(scoped, ss)) + " { " + "; ".join(d) + "; }")
    for media, sel, body in rules(EXTRA.get(name, "")): add(media, ", ".join(map(scoped, split(sel))) + " { " + body.strip() + " }")
    if last: out.append("}")
    return "\n".join(out)

def strip(css): return re.sub(r"\s*" + re.escape(A) + r".*?" + re.escape(B), "", css, flags=re.S)
def block(name, css, more=""): return f"\n{A}\n@media screen {{\n{light(name, css)}\n{more}\n}}\n{B}"

def run(out):
    for f in sorted((out / "css").glob("*.css")):
        old = f.read_text(encoding="utf-8"); css = strip(old).rstrip()
        new = css + ("" if f.name in SKIP else block(f.name, css)) + "\n"
        if new != old: f.write_text(new, encoding="utf-8")
    for rel in INLINE:
        f = out / rel; old = f.read_text(encoding="utf-8"); html = strip(old)
        css = "\n".join(re.findall(r"<style>(.*?)</style>", html, re.S)); i = html.index("</style>", html.rindex("<style>")) if "<style>" in html else 0
        name = rel if rel in EXTRA or rel in KEEP else "spark" if "Quiz" in rel or "quiz" in rel else "map" if "Map" in rel else rel
        new = html[:i].rstrip() + block(name, css, inline(html, name)) + "\n" + html[i:]
        if new != old: f.write_text(new, encoding="utf-8")

if __name__ == "__main__": run(pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "."))
