"""Episode transcripts: one page per interview and recap in transcripts/, plus the list at transcripts.html.

The words live in transcripts/q<N>-<NN>-<slug>.txt next to this file. The first two lines are a title and are
not shown. After that: [Intro], [Interview] and [Outro] start a part ([Recap] in a recap), "Name [m:ss]: text" starts a new speaker
(the time is where it begins in the podcast audio) and a blank line starts a new paragraph.
Correct a transcript there, then run build_site.py. Never change what a guest meant.
"""
import html, pathlib, re, sys
from site_data import YEAR
e = html.escape
HERE = pathlib.Path(__file__).resolve().parent
PARTS = {"[Intro]": "Introduction", "[Interview]": "Interview", "[Outro]": "Closing", "[Recap]": "The recap"}
HOSTS = {"Acadia": "Acadia Holve", "Alora": "Alora Holve"}
TURN = re.compile(r"^((?:Dr|Mr|Ms)\. [A-Z][\w'\u2019-]+|Acadia|Alora)(?: \[(\d+:\d\d)\])?: ")

# Mistakes in what was said on the recording. The words in the transcript stay as spoken and the note sits above them.
# If a line is cut from the recording and the transcript, remove its note here.
CORRECTIONS = {
    "erin-holve": "The introduction says Dr. Holve \u201chelped write the laws meant to protect you.\u201d That goes too far. Dr. Holve helped develop some of the first HIPAA privacy documents, including the notice patients get at the doctor\u2019s office.",
    "syon-bhanot": "Acadia\u2019s question at 1:36 says the program in Kenya made people \u201ctwo-thirds more likely to finish\u201d their tuberculosis treatment. The study found that it cut unsuccessful treatment by about two-thirds: 4% of patients who used the program, compared with 13% of those who didn\u2019t.",
    "mind-body-living-systems-recap": "The recap says Dr. Holve helped write HIPAA and the laws that protect your medical records. That goes too far. Dr. Holve helped develop some of the first HIPAA privacy documents, including the notice patients get at the doctor\u2019s office. Also, the five lives a month come from two emergency departments at UC San Diego, not one.",
    "data-behavior-human-systems-recap": "At 3:29, the recap says a program in Kenya made patients \u201ctwo-thirds more likely to finish\u201d their tuberculosis treatment. The study found that it cut unsuccessful treatment by about two-thirds: 4% of patients who used the program, compared with 13% of those who didn\u2019t. At 8:14, the word in brackets is hard to hear. Most states do allow gender to be used in pricing car insurance.",
}

def recaps(eps, series):
    """The recap episodes that have a transcript, shaped like guests so the pages below can show them. Episode 7 of each series is its recap."""
    rs = [dict(q=ep["q"], ep=ep["ep"], slug=f"{series[ep['q']]['topic']}-recap", name=f"{series[ep['q']]['title']}: the recap",
               role_short="Acadia and Alora look back at the series", family=series[ep["q"]].get("family"), episode=ep, recap=True)
          for ep in eps if ep["ep"] == 7]
    return [r for r in rs if has(r)]

def source(g): return HERE / "transcripts" / f"q{g['q']}-{g['ep']:02d}-{g['slug']}.txt"
def has(g): return source(g).exists()
def href(g, up=""): return f"{up}transcripts/{g['slug']}.html"

def paragraphs(g):
    """Yields (part, id, speaker, start time, is this the speaker's first paragraph, text). The ids are what the topic finder links to."""
    part = who = at = None; n = 0
    for line in source(g).read_text(encoding="utf-8").splitlines()[2:]:
        line = line.strip()
        if not line: continue
        if line in PARTS: part = line; continue
        if not part: sys.exit(f"{source(g).name}: text before the first part, such as [Intro]")
        m = TURN.match(line); n += 1
        if m: who, at, line = m[1], m[2], line[m.end():]
        yield part, f"p{n}", who, at, bool(m), line

def words(g):
    out = ""; opened = None
    for part, pid, who, at, first, text in paragraphs(g):
        if part != opened:
            out += ("</section>\n" if opened else "") + f'<section class="t-part" aria-labelledby="{part[1:-1].lower()}"><h2 id="{part[1:-1].lower()}">{PARTS[part]}</h2>\n'
            opened = part
        if first:
            name = HOSTS.get(who, who)
            when = f' <span class="t-at">{at}</span>' if at else ""
            out += f'<p class="t-who{" host" if who in HOSTS else ""}"><strong>{e(name)}</strong>{when}</p>\n'
        out += f'<p id="{pid}">{e(text)}</p>\n'
    return out + "</section>"

def page_body(g, series, listen):
    s = series[g["q"]]
    fam = f'<p class="note">{e(g["family"])}</p>' if g["family"] else ""
    fix = f'\n<p class="note"><strong>Correction:</strong> {e(CORRECTIONS[g["slug"]])}</p>' if g["slug"] in CORRECTIONS else ""
    recap = g.get("recap")
    lede = "The full transcript of our recap, where Acadia and Alora look back at the six interviews." if recap else f"The full transcript of our interview, from {s['title']}."
    more = f'<a class="btn gold" href="../series/{YEAR}-q{g["q"]}.html">Series page</a>' if recap else f'<a class="btn gold" href="../guests/{g["slug"]}.html">Guest page</a>'
    return f'''<main id="main">
<div class="hero"><div class="wrap">
  <p class="eyebrow"><a href="../transcripts.html" style="color:inherit">Transcripts</a> \u00b7 Year 1 \u00b7 Q{g['q']} \u00b7 Episode {g['ep']}</p>
  <h1>{e(g['name'])}</h1>
  <p class="lede">{e(lede)}</p>
  {fam}
  <div class="btns" role="group" aria-label="Listen to the episode">{listen}{more}</div>
</div></div>
<div class="wrap transcript">
<p class="t-note">Lightly edited so it is easier to read, so it is not word for word. The recording is the full record. Times are for the podcast audio, and the YouTube video can differ by a few seconds. See a mistake? <a href="mailto:pathsofcuriosity@gmail.com">Tell us</a>.</p>{fix}
{words(g)}
</div>
</main>'''

def list_body(gs, series, q_icon):
    blocks = ""
    for q, s in series.items():
        li = "".join(f'<li><a href="{href(g)}">{e(g["name"])}</a><span>Episode {g["ep"]} \u00b7 {e(g["role_short"])}</span></li>'
                     for g in gs if g["q"] == q and has(g))
        blocks += f'''<div class="series-block"><h2 class="with-icon"><span class="q-tile sm" aria-hidden="true">{q_icon(q, 22)}</span>Q{q} \u00b7 {e(s["title"])}</h2><ul class="t-list">{li}</ul></div>'''
    return f'''<main id="main">
<div class="hero"><div class="wrap">
  <p class="eyebrow">Year 1</p>
  <h1>Transcripts</h1>
  <p class="lede">Read any interview or recap from start to finish, on screen or printed. Looking for one subject? Try the <a href="topic-finder.html" style="color:inherit">topic finder</a>.</p>
</div></div>
<section aria-label="Transcripts by series"><div class="wrap">{blocks}</div></section>
</main>'''
