"""Class slides: one deck per series, as PowerPoint, PDF and low-ink PDF in teach/.
Usage: python3 tools/teach/class_slides.py .   then   node tools/teach/render_slides.js .
Needs python-pptx and pillow. Text is in slide_data.py; clips, episode links and minutes come from the guest page tools (clips.json).
The PDFs use the site fonts. PowerPoint uses Georgia and Arial, which school computers already have."""
import html, pathlib, re, sys
from pptx import Presentation
from pptx.util import Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from PIL import Image
sys.dont_write_bytecode = True
REPO = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
sys.path.insert(0, str(REPO / "tools" / "guest-pages"))
from site_data import SERIES, guests
from teach_this import MINUTES, SUBJECTS
from clip_guide import clips, clock, minutes
from slide_data import SERIES_SLIDES, GUEST_SLIDES
OUT, BUILD = REPO / "teach", REPO / "tools" / "teach" / "_build"
BUILD.mkdir(exist_ok=True)
SITE = "pathsofcuriosity.com"
FAMILY = "* Erin Holve and Chris Longhurst are our aunt and uncle. Every other guest came through outreach."
ABOUT = {k: t[0].upper() + t[1:] for _, items in SUBJECTS for k, t in items}
CLIPS = {(c["q"], c["ep"]): c for c in clips()}
WRITE = ["What surprised me", "What I\u2019m still wondering", "One career that now seems more interesting"]
STEPS = ["Pick one guest and ask the \u201cBefore you listen\u201d question. Students write a quick guess.",
         f"Play the clip. Each one is about {min(map(minutes, CLIPS.values()))} to {max(map(minutes, CLIPS.values()))} minutes.",
         "Talk about the \u201cAfter the clip\u201d question, first in pairs, then together.",
         "Finish with the five-minute writing slide."]
LEGAL = ["\u00a9 2026 Paths of Curiosity in an AI World \u00b7 Created by Acadia & Alora Holve \u00b7 pathsofcuriosity@gmail.com",
         "Free to share and adapt for non-commercial use under CC BY-NC-SA 4.0"]

def split_question(t):
    """Lead-in sentences and the question itself: "Both clinics used the same prediction." + "What made one use fair...?" """
    parts = re.split(r"(?<=[.?!])\s+|(?<=[.?!]\u201d)\s+", t); n = 0
    while n < len(parts) - 1 and "?" not in parts[n]: n += 1
    return " ".join(parts[:n]), " ".join(parts[n:])

clip_len = lambda g: f'{minutes(g["clip"])} min' if g["clip"] else "\u2013"

def deck(q):
    s, x = SERIES[q], SERIES_SLIDES[q]
    gs = []
    for g in sorted((g for g in guests() if g["q"] == q), key=lambda g: g["ep"]):
        d = dict(GUEST_SLIDES[g["slug"]]); clip = CLIPS.get((q, g["ep"])); d["clip"] = clip
        vid = re.search(r"v=([\w-]{11})", g["episode"]["youtube"] if "youtube" in g["episode"] else str(g["episode"])).group(1)
        d.update(slug=g["slug"], ep=g["ep"], min=MINUTES[(q, g["ep"])], family=bool(g["family"]), topic=ABOUT[(q, g["ep"])].replace("the ICU", "intensive care"),
                 url=f"https://www.youtube.com/watch?v={vid}" + (f"&t={clip['start']}s" if clip else ""))
        if clip:
            start, stop = clock(clip["start"]), clock(clip["stop"])
            d["box"] = ("Play the clip", f"{start} to {stop}", clip["title"], "Open the clip on YouTube")
            whole = " ".join(filter(None, (d.get("setup"), d["talk"])))
            d["setup"], d["talk"] = split_question(clip["question"])
            how = (f"The link opens the video at {start}. Stop at {stop}, about {minutes(clip)} minutes. {clip['about']}" + (f"\n\nAbout this clip: {clip['heads_up']}" if clip["heads_up"] else "")
                + f"\n\nHave more time? The full episode is {d['min']} minutes. After the whole episode, ask: {whole}\n\n")
        else:
            d["box"] = ("Listen", f"Full episode, {d['min']} minutes", None, "Open it on YouTube")
            how = f"The full episode is {d['min']} minutes. "
        d["notes"] = ("Before: give students a minute to write a quick guess to the first question.\n\n"
            f"Listen: {how}If YouTube is blocked at your school, this page has the Spotify and Apple Podcasts links: {SITE}/guests/{g['slug']}.html\n\n"
            "After: two minutes in pairs, then together."
            + (f"\n\nKnow first: the full episode includes {d['know']}." if d.get("know") else "") + (f"\n\n{d['tip']}" if d.get("tip") else ""))
        gs.append(d)
    know = [(d["name"], d["know"]) for d in gs if d.get("know")]
    return dict(q=q, title=s["title"], x=x, gs=gs, know=know, tag=f"Year 1 \u00b7 Q{q} 2026", family=any(d["family"] for d in gs),
        links=[("What\u2019s Your Spark? quiz", x["quiz"]), ("Career Landscape Map", "See the jobs in this field and how to start."),
               ("Path Finders", "Follow each guest\u2019s path from college to today."), ("Full episodes", "Listen on YouTube, Spotify or Apple Podcasts.")],
        notes=dict(cover="These slides go with the free educator guide for this series. You don\u2019t need to show every slide: each guest slide works by itself. The last slide has a one-class plan.\n\nGuides, handouts and the Listening Sheet: " + SITE + "/teach-this",
            guests="Ask the class to vote on which guest to hear first, or pick the one that fits your lesson." + (f" There is also a {x['recap']}-minute recap episode that pulls all six conversations together." if x["recap"] else ""),
            write="Career Spark (about 15 minutes, Activity 1 in the educator guide). Students write for five minutes, share in pairs, then open it to the whole group. For the last prompt, open the Career Landscape Map: " + SITE + "/teach-this",
            explore="Guides and handouts are at " + SITE + "/teach-this\n\nUsed these slides with students? Two minutes of feedback helps us decide what to make next: " + SITE + "/feedback",
            teacher="This slide is for you, not the class. It is set to be skipped when you present."))

# ---------- PDF pages (HTML) ----------
CSS = """@page { size: 1920px 1080px; margin: 0; }
:root { --navy:#081e6a; --royal:#0f38a0; --gold:#e8b84b; --gold-deep:#8a6514; --paper:#fbfcff; --surface:#f0f4ff; --ink:#0a1228; --muted:#4a5578; --line:#dde2f0; --light:#f7f9ff; --soft:#c9d4ee; }
* { box-sizing:border-box; margin:0; padding:0; }
body { font-family:'DM Sans',Arial,sans-serif; color:var(--ink); }
section { position:relative; width:1920px; height:1080px; overflow:hidden; break-after:page; background:var(--paper); padding:112px 128px; }
section:last-child { break-after:auto; }
h1,h2 { font-family:'Playfair Display',Georgia,serif; }
h2 { font-size:68px; line-height:1.12; font-weight:700; color:var(--royal); }
h3 { font-size:32px; line-height:1.3; font-weight:700; color:var(--gold-deep); }
p, li { font-size:34px; line-height:1.5; }
h1,h2,p,li { text-wrap:pretty; }
a { color:inherit; }
.foot { position:absolute; right:128px; bottom:60px; font-size:26px; color:var(--muted); }
.dark { background:var(--navy); } .dark h2 { color:var(--light); } .dark h3 { color:var(--gold); } .dark p { color:var(--soft); }
.cover .copy { position:absolute; left:128px; top:200px; width:960px; } .tag { display:inline-block; font-size:28px; font-weight:600; border:2px solid var(--gold); border-radius:99px; padding:8px 28px; } .dark .tag { color:var(--gold); }
h1 { margin-top:44px; font-size:112px; line-height:1.06; font-weight:900; color:var(--light); }
.cover .sub { margin-top:40px; width:860px; font-size:40px; line-height:1.45; }
.logo { position:absolute; left:1152px; top:220px; width:640px; height:640px; border-radius:16px; }
.side { position:absolute; left:0; top:0; width:704px; height:1080px; padding:100px 56px 80px 96px; background:var(--navy); display:flex; flex-direction:column; justify-content:space-between; }
.side h2 { font-size:62px; margin-top:14px; } .side .ep { font-weight:600; font-size:30px; color:var(--gold); }
.side .role { font-size:30px; line-height:1.4; color:var(--light); margin-top:20px; } .side .hook { font-size:30px; line-height:1.42; margin-top:20px; }
.box { background:var(--royal); border-radius:16px; padding:28px 34px; } .box p { color:var(--light); } .box .when { font-size:38px; line-height:1.25; font-weight:700; margin-top:4px; } .box .about { font-size:28px; line-height:1.35; margin-top:6px; } .box .play { font-size:30px; font-weight:600; margin-top:10px; }
.main { position:absolute; left:800px; top:112px; width:992px; } .main .open { font-size:40px; line-height:1.42; margin-top:12px; } .main hr { border:0; border-top:2px solid var(--line); margin:48px 0; }
.main .setup { font-size:38px; line-height:1.42; margin-top:14px; } .main .talk { font-size:56px; line-height:1.32; font-weight:600; color:var(--royal); margin-top:18px; } .main .setup + .talk { font-size:52px; }
table { border-collapse:collapse; width:100%; margin-top:40px; } th,td { text-align:left; font-size:38px; line-height:1.3; padding:16px 20px; border-bottom:2px solid var(--line); } th { font-size:30px; color:var(--muted); }
.fine { font-size:28px; color:var(--muted); margin-top:28px; }
.big { position:absolute; left:128px; top:270px; font-family:'Playfair Display',Georgia,serif; font-weight:900; font-size:210px; line-height:1.2; font-variant-numeric:lining-nums; } .dark .big { color:var(--gold); font-size:210px; } .dark .big.long { font-size:170px; top:300px; }
.dark .says { position:absolute; left:128px; top:560px; width:800px; font-size:42px; line-height:1.4; color:var(--light); }
.act { position:absolute; left:1040px; top:320px; width:752px; } .dark .act .but { font-size:42px; line-height:1.4; color:var(--light); } .dark .act .ask { font-size:72px; line-height:1.15; font-weight:700; color:var(--light); margin:44px 0; } .act .how { font-size:36px; }
.prompt { background:var(--surface); border-radius:16px; padding:38px 48px; margin-top:28px; font-size:46px; line-height:1.35; font-weight:600; color:var(--royal); } .lead { margin:20px 0 48px; color:var(--muted); }
.links { position:absolute; left:128px; top:270px; width:1080px; } .links h3 { margin-top:30px; } .links p { font-size:36px; }
.qr { position:absolute; left:1292px; top:270px; width:500px; padding:40px 40px 28px; background:#fff; border-radius:16px; text-align:center; } .qr img { width:420px; height:420px; display:block; } .dark .qr p { color:var(--ink); font-weight:600; font-size:32px; margin-top:12px; }
.legal { position:absolute; left:128px; bottom:60px; } .legal p { font-size:26px; }
.cols { display:flex; gap:80px; margin-top:48px; } .cols > div { flex:1; } ol { padding-left:44px; margin-top:12px; } .cols li, .cols p { font-size:32px; line-height:1.42; margin-top:14px; } ul { list-style:none; }
.lowink { --paper:#fff; --surface:#fff; --royal:#111; --gold-deep:#333; --muted:#333; --ink:#111; --line:#888; --light:#111; --soft:#222; --gold:#333; }
.lowink .dark, .lowink .side, .lowink .box { background:#fff; } .lowink .side { border-right:3px solid #888; } .lowink .box, .lowink .prompt, .lowink .qr { border:2px solid #888; } .lowink .logo { border-radius:0; }
"""
e = lambda t: html.escape(t, quote=False)
def page(d, low):
    x, a, F = d["x"], d["x"]["activity"], f'<p class="foot">{SITE}</p>'
    out = [f'<section class="cover dark"><div class="copy"><p class="tag">{d["tag"]}</p><h1>{e(d["title"])}</h1><p class="sub">{e(x["sub"])}</p></div><img class="logo" src="../../../img/{"logo-print" if low else "logo"}.webp" alt="Paths of Curiosity logo"/>{F}</section>']
    rows = "".join(f'<tr><td>{e(g["name"])}{"*" if g["family"] else ""}</td><td>{e(g["topic"])}</td><td>{clip_len(g)}</td><td>{g["min"]} min</td></tr>' for g in d["gs"])
    out.append(f'<section><h2>{e(x["list_title"])}</h2><table><tr><th scope="col" style="width:31%">Guest</th><th scope="col">What we talk about</th><th scope="col" style="width:12%">Clip</th><th scope="col" style="width:17%">Full episode</th></tr>{rows}</table>' + (f'<p class="fine">{FAMILY}</p>' if d["family"] else "") + F + '</section>')
    for g in d["gs"]:
        h, when, about, link = g["box"]
        out.append(f'''<section><div class="side dark"><div><p class="ep">Episode {g["ep"]} of 6</p><h2>{e(g["name"]).replace("Julia Adler", "Julia<br/>Adler")}</h2><p class="role">{e(g["role"])}</p><p class="hook">{e(g["hook"])}</p></div>
<div class="box"><h3>{h}</h3><p class="when">{when}</p>{f'<p class="about">{e(about)}</p>' if about else ""}<p class="play"><a href="{html.escape(g["url"])}">{link}</a></p></div></div>
<div class="main"><h3>Before you listen</h3><p class="open">{e(g["open"])}</p><hr/><h3>{"After the clip" if g["clip"] else "After you listen"}</h3>{f'<p class="setup">{e(g["setup"])}</p>' if g.get("setup") else ""}<p class="talk">{e(g["talk"])}</p></div>{F}</section>''')
    out.append(f'<section class="dark"><h2>{e(a["title"])}</h2><p class="big{" long" if len(a["big"]) > 5 else ""}">{a["big"]}</p><p class="says">{e(a["says"])}</p><div class="act"><p class="but">{e(a["but"])}</p><p class="ask">{e(a["ask"])}</p><p class="how">{e(a["how"])}</p></div>{F}</section>')
    out.append('<section><h2>Take five minutes to write</h2><p class="lead">Then share one answer with a partner.</p>' + "".join(f'<p class="prompt">{e(t)}</p>' for t in WRITE) + F + '</section>')
    out.append('<section class="dark"><h2>Keep exploring</h2><div class="links">' + "".join(f'<h3>{e(h)}</h3><p>{e(t)}</p>' for h, t in d["links"]) + f'</div><div class="qr"><img src="../../../Q4%20Resources/qr-pathsofcuriosity.png" alt="QR code to {SITE}"/><p>{SITE}</p></div><div class="legal">' + "".join(f"<p>{e(t)}</p>" for t in LEGAL) + '</div></section>')
    right = "<h3>Topics to know about first</h3><ul>" + "".join(f"<li><b>{e(n)}:</b> {e(t)}</li>" for n, t in d["know"]) + "</ul>" if d["know"] else f"<h3>If the science feels new</h3><p>Start with Dr. Whiteson or Dr. Spyrou. Dr. Kurinsky\u2019s episode has the hardest science, and it helps if students already know the word \u201cqubit\u201d.</p>"
    out.append(f'<section><h2>For the teacher: one class, one guest</h2><div class="cols"><div><h3>A simple plan</h3><ol>' + "".join(f"<li>{e(t)}</li>" for t in STEPS) + f'</ol><p>Free guides, handouts and a Listening Sheet for any episode: {SITE}/teach-this</p></div><div>{right}</div></div>{F}</section>')
    t = f'{d["title"]}: class slides{" (low-ink)" if low else ""}'
    return f'<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"/><title>{e(t)}</title><link rel="stylesheet" href="../../../fonts/fonts.css"/><style>{CSS}</style></head><body{" class=lowink" if low else ""}>{"".join(out)}</body></html>'

# ---------- PowerPoint ----------
C = {k: RGBColor.from_string(v) for k, v in dict(navy="081E6A", royal="0F38A0", gold="E8B84B", deep="8A6514", paper="FBFCFF", surface="F0F4FF", ink="0A1228", muted="4A5578", light="F7F9FF", soft="C9D4EE", line="DDE2F0", white="FFFFFF").items()}
px = lambda n: Emu(int(n * 6350))
class Slide:
    def __init__(self, prs, title, box, size, color, notes, dark=False):
        self.s = s = prs.slides.add_slide(prs.slide_layouts[5])
        s.background.fill.solid(); s.background.fill.fore_color.rgb = C["navy" if dark else "paper"]
        self.t = s.shapes.title; self.t.left, self.t.top, self.t.width, self.t.height = map(px, box)
        self.fill(self.t.text_frame, [title], size, color, True, "Georgia", 1.05)
        s.notes_slide.notes_text_frame.text = notes
    def fill(self, tf, paras, size, color, bold=False, font="Arial", lh=1.15, after=0, anchor=MSO_ANCHOR.TOP, align=PP_ALIGN.LEFT):
        tf.word_wrap = True; tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0; tf.vertical_anchor = anchor
        for i, runs in enumerate(paras):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.line_spacing, p.space_after, p.space_before, p.alignment = lh, Pt(after), Pt(0), align
            for r in (runs if isinstance(runs, list) else [runs]):
                r = r if isinstance(r, tuple) else (r, {})
                o = r[1]; parts = r[0].split("\v")
                for extra in parts[:-1]:
                    z = p.add_run(); z.text = extra; z.font.size, z.font.bold, z.font.name = Pt(o.get("size", size) / 2), o.get("bold", bold), font; z.font.color.rgb = C[o.get("color", color)]; p.add_line_break()
                run = p.add_run(); run.text = parts[-1]; f = run.font
                f.size, f.bold, f.name = Pt(o.get("size", size) / 2), o.get("bold", bold), font
                if o.get("url"): run.hyperlink.address = o["url"]
                else: f.color.rgb = C[o.get("color", color)]
    def text(self, x, y, w, h, paras, size, color, **k):
        b = self.s.shapes.add_textbox(px(x), px(y), px(w), px(h)); self.fill(b.text_frame, paras if isinstance(paras, list) else [paras], size, color, **k); return b
    def rect(self, x, y, w, h, color, radius=0, back=False, border=None):
        r = self.s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE, px(x), px(y), px(w), px(h))
        if radius: r.adjustments[0] = radius / min(w, h)
        r.fill.solid(); r.fill.fore_color.rgb = C[color]; r.shadow.inherit = False; r.line.fill.background()
        r._element.remove(r._element.find(qn("p:style")))
        if border: r.line.color.rgb = C[border]; r.line.width = Pt(2)
        if back: self.s.shapes._spTree.remove(r._element); self.s.shapes._spTree.insert(2, r._element)
        return r
    def pic(self, path, x, y, w, alt):
        p = self.s.shapes.add_picture(str(path), px(x), px(y), px(w)); p._element.nvPicPr.cNvPr.set("descr", alt)
    def foot(self, color="muted"): self.text(1192, 985, 600, 40, SITE, 26, color, align=PP_ALIGN.RIGHT)

def lines(t, size, w, k=0.52):  # rough line count for Arial, to place what comes next
    n, cur = 1, 0
    for word in t.split():
        l = (len(word) + 1) * size * k
        if cur + l > w: n, cur = n + 1, 0
        cur += l
    return n

def pptx(d):
    prs = Presentation(); prs.slide_width, prs.slide_height = px(1920), px(1080)
    prs.core_properties.title = f'{d["title"]}: class slides'; prs.core_properties.author = "Acadia & Alora Holve, Paths of Curiosity"; prs.core_properties.language = "en-US"
    x, a, N = d["x"], d["x"]["activity"], d["notes"]
    logo = BUILD / "logo.png"; Image.open(REPO / "img" / "logo.webp").convert("RGB").save(logo)
    s = Slide(prs, d["title"], (128, 290, 960, 390), 104, "light", N["cover"], True)
    s.rect(128, 200, 330, 60, "navy", 30, border="gold"); s.text(128, 200, 330, 60, d["tag"], 28, "gold", bold=True, anchor=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.CENTER)
    s.text(128, 300 + 122 * lines(d["title"], 104, 960, .6) + 30, 900, 200, x["sub"], 38, "soft"); s.pic(logo, 1152, 220, 640, "Paths of Curiosity logo"); s.foot("soft")
    s = Slide(prs, x["list_title"], (128, 105, 1664, 90), 64, "royal", N["guests"])
    t = s.s.shapes.add_table(7, 4, px(128), px(230), px(1664), px(7 * 86)).table
    for i, w in enumerate((560, 644, 180, 280)): t.columns[i].width = px(w)
    for r, row in enumerate([("Guest", "What we talk about", "Clip", "Full episode")] + [(g["name"] + ("*" if g["family"] else ""), g["topic"], clip_len(g), f'{g["min"]} min') for g in d["gs"]]):
        for c, v in enumerate(row):
            cell = t.cell(r, c); s.fill(cell.text_frame, [v], 36 if r else 30, "ink" if r else "light", not r); cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.margin_left = px(20); cell.fill.solid(); cell.fill.fore_color.rgb = C["royal" if not r else ("surface" if r % 2 == 0 else "white")]
    if d["family"]: s.text(128, 865, 1664, 50, FAMILY, 28, "muted")
    s.foot()
    for g in d["gs"]:
        name = g["name"] if len(g["name"]) <= 16 else "\v".join(g["name"].rsplit(" ", 1)); nl = 1 + name.count("\v")
        s = Slide(prs, name, (96, 145, 590, 68 * nl), 58, "light", g["notes"])
        s.rect(0, 0, 704, 1080, "navy", back=True); s.text(96, 100, 544, 40, f'Episode {g["ep"]} of 6', 30, "gold", bold=True)
        s.text(96, 165 + 68 * nl, 552, 350, [g["role"], (g["hook"], {"color": "soft"})], 29, "light", after=9)
        h, when, about, link = g["box"]; bh = 235 + 36 * lines(about, 28, 490) if about else 200
        s.rect(96, 1000 - bh, 552, bh, "royal", 16)
        b = s.text(130, 1000 - bh, 490, bh, [(h, {"color": "gold", "bold": True}), (when, {"size": 36, "bold": True})] + ([about] if about else []) + [(link, {"url": g["url"], "bold": True})], 28, "light", after=5, anchor=MSO_ANCHOR.MIDDLE)
        s.text(800, 112, 992, 45, "Before you listen", 32, "deep", bold=True)
        ol = lines(g["open"], 38, 992); s.text(800, 165, 992, 54 * ol, g["open"], 38, "ink", lh=1.2)
        y = 165 + 54 * ol + 45; s.rect(800, y, 992, 2, "line"); y += 45
        s.text(800, y, 992, 45, "After the clip" if g["clip"] else "After you listen", 32, "deep", bold=True); y += 58
        if g.get("setup"): n = lines(g["setup"], 36, 992); s.text(800, y, 992, 52 * n, g["setup"], 36, "ink", lh=1.2); y += 52 * n + 18
        s.text(800, y, 992, 940 - y, g["talk"], 50, "royal", bold=True, lh=1.15); s.foot()
    s = Slide(prs, a["title"], (128, 105, 1664, 90), 64, "light", a["notes"], True)
    s.text(128, 290, 880, 240, a["big"], 180 if len(a["big"]) <= 5 else 130, "gold", bold=True, font="Georgia", lh=1); s.text(128, 560, 800, 300, a["says"], 40, "light", lh=1.2)
    s.text(1040, 320, 752, 600, [a["but"], (a["ask"], {"size": 66, "bold": True}), (a["how"], {"size": 34, "color": "soft"})], 40, "light", after=20); s.foot("soft")
    s = Slide(prs, "Take five minutes to write", (128, 105, 1664, 90), 64, "royal", N["write"]); s.text(128, 215, 1664, 50, "Then share one answer with a partner.", 34, "muted")
    for i, t in enumerate(WRITE): s.rect(128, 315 + i * 170, 1664, 142, "surface", 16); s.text(176, 315 + i * 170, 1568, 142, t, 44, "royal", bold=True, anchor=MSO_ANCHOR.MIDDLE)
    s.foot()
    s = Slide(prs, "Keep exploring", (128, 105, 1100, 90), 64, "light", N["explore"], True)
    for i, (h, t) in enumerate(d["links"]): s.text(128, 275 + i * 145, 1110, 130, [(h, {"color": "gold", "bold": True, "size": 32}), t], 34, "soft", after=2)
    s.rect(1292, 270, 500, 560, "white", 16); s.pic(REPO / "Q4 Resources" / "qr-pathsofcuriosity.png", 1332, 310, 420, f"QR code to {SITE}")
    s.text(1292, 755, 500, 50, SITE, 32, "ink", bold=True, align=PP_ALIGN.CENTER); s.text(128, 945, 1664, 90, LEGAL, 25, "soft")
    s = Slide(prs, "For the teacher: one class, one guest", (128, 105, 1664, 90), 60, "royal", N["teacher"])
    s.text(128, 240, 780, 700, [("A simple plan", {"color": "deep", "bold": True})] + [f"{i}. {t}" for i, t in enumerate(STEPS, 1)] + [f"Free guides, handouts and a Listening Sheet for any episode: {SITE}/teach-this"], 31, "ink", after=9)
    right = [("Topics to know about first", {"color": "deep", "bold": True})] + [[(n + ": ", {"bold": True}), t] for n, t in d["know"]] if d["know"] else [("If the science feels new", {"color": "deep", "bold": True}), "Start with Dr. Whiteson or Dr. Spyrou. Dr. Kurinsky\u2019s episode has the hardest science, and it helps if students already know the word \u201cqubit\u201d."]
    s.text(1000, 240, 792, 700, right, 31, "ink", after=9); s.foot()
    s.s._element.set("show", "0")  # skipped when presenting
    theme = next(r.target_part for r in prs.slide_master.part.rels.values() if r.reltype.endswith("/theme"))
    theme._blob = re.sub(rb"(<a:(?:hlink|folHlink)><a:srgbClr val=\")\w{6}", rb"\g<1>F7F9FF", theme.blob)  # links sit on blue boxes
    prs.save(OUT / f'Class_Slides_Q{d["q"]}.pptx')

for q in SERIES_SLIDES if __name__ == "__main__" else ():  # the Career Day kit imports the slide tools above
    d = deck(q); pptx(d)
    for low in (0, 1): (BUILD / f"slides_q{q}{'_low-ink' if low else ''}.html").write_text(page(d, low), encoding="utf-8")
    print(f"Q{q}: {len(d['gs'])} guests, {sum(bool(g['clip']) for g in d['gs'])} with clip times")
