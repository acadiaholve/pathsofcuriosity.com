"""Episode transcripts: one page per interview in transcripts/, plus the list at transcripts.html.

The words live in transcripts/q<N>-<NN>-<slug>.txt next to this file. The first two lines are a title and are
not shown. After that: [Intro], [Interview] and [Outro] start a part, "Name [m:ss]: text" starts a new speaker
(the time is where it begins in the podcast audio) and a blank line starts a new paragraph.
Correct a transcript there, then run build_site.py. Never change what a guest meant.
"""
import html, pathlib, re, sys
e = html.escape
HERE = pathlib.Path(__file__).resolve().parent
PARTS = {"[Intro]": "Introduction", "[Interview]": "Interview", "[Outro]": "Closing"}
TURN = re.compile(r"^((?:Dr|Mr|Ms)\. [A-Z][\w'\u2019-]+|Acadia)(?: \[(\d+:\d\d)\])?: ")

# Mistakes in what was said on the recording. The words in the transcript stay as spoken and the note sits above them.
# If a line is cut from the recording and the transcript, remove its note here.
CORRECTIONS = {
    "erin-holve": "The introduction says Dr. Holve \u201chelped write the laws meant to protect you.\u201d That goes too far. Dr. Holve helped develop some of the first HIPAA privacy documents, including the notice patients get at the doctor\u2019s office.",
    "syon-bhanot": "Acadia\u2019s question at 1:36 says the program in Kenya made people \u201ctwo-thirds more likely to finish\u201d their tuberculosis treatment. The study found that it cut unsuccessful treatment by about two-thirds: 4% of patients who used the program, compared with 13% of those who didn\u2019t.",
}

def source(g): return HERE / "transcripts" / f"q{g['q']}-{g['ep']:02d}-{g['slug']}.txt"
def has(g): return source(g).exists()
def href(g, up=""): return f"{up}transcripts/{g['slug']}.html"

def words(g):
    out = ""; opened = False
    for line in source(g).read_text(encoding="utf-8").splitlines()[2:]:
        line = line.strip()
        if not line: continue
        if line in PARTS:
            out += ("</section>\n" if opened else "") + f'<section class="t-part" aria-labelledby="{line[1:-1].lower()}"><h2 id="{line[1:-1].lower()}">{PARTS[line]}</h2>\n'
            opened = True
            continue
        if not opened: sys.exit(f"{source(g).name}: text before the first part, such as [Intro]")
        m = TURN.match(line)
        if m:
            who = "Acadia Holve" if m[1] == "Acadia" else m[1]
            at = f' <span class="t-at">{m[2]}</span>' if m[2] else ""
            out += f'<p class="t-who{" host" if m[1] == "Acadia" else ""}"><strong>{e(who)}</strong>{at}</p>\n'
            line = line[m.end():]
        out += f"<p>{e(line)}</p>\n"
    return out + "</section>"

def page_body(g, series, listen):
    s = series[g["q"]]
    fam = f'<p class="note">{e(g["family"])}</p>' if g["family"] else ""
    fix = f'\n<p class="note"><strong>Correction:</strong> {e(CORRECTIONS[g["slug"]])}</p>' if g["slug"] in CORRECTIONS else ""
    return f'''<main id="main">
<div class="hero"><div class="wrap">
  <p class="eyebrow"><a href="../transcripts.html" style="color:inherit">Transcripts</a> \u00b7 Year 1 \u00b7 Q{g['q']} \u00b7 Episode {g['ep']}</p>
  <h1>{e(g['name'])}</h1>
  <p class="lede">The full transcript of our interview, from {e(s['title'])}.</p>
  {fam}
  <div class="btns" aria-label="Listen to the episode">{listen}<a class="btn gold" href="../guests/{g['slug']}.html">Guest page</a></div>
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
  <p class="lede">Read any interview from start to finish, on screen or printed.</p>
</div></div>
<section aria-label="Transcripts by series"><div class="wrap">{blocks}</div></section>
</main>'''
