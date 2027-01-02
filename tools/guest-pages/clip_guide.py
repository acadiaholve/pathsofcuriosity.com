"""The clip guide for teachers (clip-guide.html) and its one-page-per-series printable (teach/Clip_Guide.pdf).

Clips live in clips.json: one per episode, with "start" and "stop" in whole seconds of the YouTube video.
A clip without a start time stays off the page. After a change, run build_site.py and then
node tools/teach/render_clip_guide.js .
"""
import html, json, pathlib, re, sys
e = html.escape
HERE = pathlib.Path(__file__).resolve().parent

def clips():
    out = [c for c in json.loads((HERE / "clips.json").read_text(encoding="utf-8")) if c["start"] is not None]
    for c in out:
        if not c["stop"] or c["stop"] <= c["start"]: sys.exit(f"clips.json: Q{c['q']} E{c['ep']} needs a stop time after its start time")
    return out

def clock(s):
    return f"{s // 60}:{s % 60:02d}"

def minutes(c):
    return max(1, round((c["stop"] - c["start"]) / 60))

def video(ep, start):
    vid = re.search(r"[?&]v=([\w-]+)", ep["listen"]["YouTube"])[1]
    return f"https://www.youtube.com/watch?v={vid}&t={start}s"

def _fn(g):
    return '<a class="fn" href="#family-note" aria-label="Family member, see note below">*</a>' if g["family"] else ""

def _index(eps, gs):
    return {(x["q"], x["ep"]): x for x in eps}, {(g["q"], g["ep"]): g for g in gs}

def body(series, eps, gs, q_icon, guest_href):
    ep_by, g_by = _index(eps, gs)
    got = clips(); qs = [q for q in series if any(c["q"] == q for c in got)]
    blocks = ""
    for i, q in enumerate(qs):
        li = ""
        for c in (c for c in got if c["q"] == q):
            g = g_by[(q, c["ep"])]
            heads = f'<p class="clip-heads"><strong>Before you play it:</strong> {e(c["heads_up"])}</p>' if c["heads_up"] else ""
            li += f'''<li class="clip" id="{g["slug"]}">
      <div class="clip-text"><h3>{e(c["title"])}</h3>
        <p class="clip-who"><a href="{guest_href(g)}">{e(g["name"])}</a>{_fn(g)}</p>
        <p>{e(c["about"])}</p>
        <p class="clip-q"><strong>Ask your class</strong>{e(c["question"])}</p>{heads}</div>
      <p class="clip-play"><a class="btn solid" href="{e(video(ep_by[(q, c["ep"])], c["start"]))}" data-track="Clip: {e(g["name"])}|youtube">Play from {clock(c["start"])}<span class="sr-only"> on YouTube, {e(g["name"])}</span></a><span>Stop at {clock(c["stop"])}, about {minutes(c)} minutes</span></p>
    </li>'''
        alt = ' class="band alt"' if i % 2 else ""; n = sum(c["q"] == q for c in got)
        blocks += f'''<section{alt} aria-labelledby="q{q}"><div class="wrap" data-fold="{n} clips">
  <h2 id="q{q}" class="clip-h"><span class="q-tile sm" aria-hidden="true">{q_icon(q, 22)}</span>{e(series[q]["title"])}</h2>
  <ul class="clips">{li}</ul>
</div></section>
'''
    nav = "".join(f'<a class="btn" href="#q{q}">{e(series[q]["short"])}</a>' for q in qs)
    fam = f'<p class="note" id="family-note"><span aria-hidden="true">* </span>{e(series[1]["family"])}</p>' if any(g_by[(c["q"], c["ep"])]["family"] for c in got) else ""
    return f'''<main id="main">
<div class="hero"><div class="wrap">
  <p class="eyebrow">For teachers</p>
  <h1>Clip guide</h1>
  <p class="lede">Short podcast clips for class. Play one, then ask one question. Each button opens the video at the right moment.</p>
  <nav class="qnav" aria-label="Jump to a series">{nav}</nav>
  <div class="btns"><a class="btn gold" href="teach/Clip_Guide.pdf" data-track="Clip Guide|view">Print the guide (PDF)</a></div>
</div></div>
{blocks}<section aria-labelledby="after"><div class="wrap">
  <h2 id="after">After the clip</h2>
  <p>Hand out the guest\u2019s <a href="teach-this.html#guides">Path Finder</a> to show how they got there, or play the whole episode with the <a href="teach-this.html#plan">one-class plan</a>. The clip titles and questions are ours, not quotes from the guests.</p>
  {fam}
  <div class="btns"><a class="btn" href="teach-this.html">Back to Teach This</a><a class="btn" href="feedback.html">Tell us how it went</a></div>
</div></section>
</main>'''

def print_html(series, eps, gs, qr_svg, license_line):
    """Letter pages, black on white, one per series. Rendered to teach/Clip_Guide.pdf."""
    _, g_by = _index(eps, gs)
    got = clips(); pages = ""
    for q in series:
        mine = [c for c in got if c["q"] == q]
        if not mine: continue
        rows = ""
        for c in mine:
            g = g_by[(q, c["ep"])]; star = "*" if g["family"] else ""
            heads = f'<p class="h"><b>Before you play it:</b> {e(c["heads_up"])}</p>' if c["heads_up"] else ""
            rows += f'<li><p class="t"><b>{clock(c["start"])}</b>stop {clock(c["stop"])}</p><div><h2>{e(c["title"])}</h2><p class="w">{e(g["name"])}{star}, Episode {c["ep"]}</p><p>{e(c["question"])}</p>{heads}</div></li>'
        fam = f'<p class="fam">* {e(series[1]["family"])}</p>' if any(g_by[(q, c["ep"])]["family"] for c in mine) else ""
        pages += f'''<section class="sheet"><header><div><p class="eye">Clip guide for teachers \u00b7 Year 1, Q{q}</p><h1>{e(series[q]["title"])}</h1>
<p>Play the clip on YouTube, then ask the question. Scan the code for links that open each video at the right time.</p></div><div class="qr" role="img" aria-label="QR code to pathsofcuriosity.com/clip-guide">{qr_svg("https://pathsofcuriosity.com/clip-guide.html?src=qr")}</div></header>
<ul>{rows}</ul>{fam}<footer>pathsofcuriosity.com/clip-guide<br/>{license_line}</footer></section>'''
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"/><title>Clip guide for teachers, Year 1 \u00b7 Paths of Curiosity in an AI World</title>
<link rel="stylesheet" href="../fonts/fonts.css"/><style>
@page {{ size: 8.5in 11in; margin: 0; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{ font: 12pt/1.32 'DM Sans', Arial, sans-serif; color: #000; background: #fff; }}
.sheet {{ width: 8.5in; height: 11in; padding: .5in .65in .4in; display: flex; flex-direction: column; break-after: page; overflow: hidden; }}
.sheet:last-child {{ break-after: auto; }}
header {{ display: flex; justify-content: space-between; gap: .3in; padding-bottom: .12in; border-bottom: 1.5pt solid #000; }}
.eye {{ font-weight: 600; }}
h1 {{ font: 900 24pt/1.1 'Playfair Display', Georgia, serif; margin: 2pt 0 4pt; }}
.qr {{ flex: none; width: .95in; }} .qr svg {{ width: .95in; height: .95in; display: block; }}
ul {{ list-style: none; flex: 1; display: flex; flex-direction: column; justify-content: space-between; padding: .08in 0; }}
li {{ display: grid; grid-template-columns: .95in 1fr; gap: .15in; padding-top: .07in; }}
li + li {{ border-top: .5pt solid #777; }}
.t b {{ display: block; font-size: 17pt; line-height: 1.15; }}
h2 {{ font: 700 14pt/1.2 'Playfair Display', Georgia, serif; }}
.w {{ font-weight: 600; }}
.h {{ font-size: 11pt; }}
.fam {{ font-size: 10pt; }}
footer {{ font-size: 9pt; border-top: .5pt solid #777; padding-top: 4pt; }}
</style></head><body>{pages}</body></html>'''
