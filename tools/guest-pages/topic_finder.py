"""The topic finder: topic-finder.html, one page per question in questions/, and the search data for js/topic-finder.js.

Questions and quotes live in topic_questions.json. The questions, introductions and "talk about it" lines are ours.
Every quote must match the guest's transcript word for word: the build stops if one does not, so when a transcript
is corrected, correct the quote too. "words" are extra search words that should bring up the question.
"about" is a short line of ours above a quote that is hard to follow without knowing the subject.
Searching happens in the visitor's browser. What someone types is never sent anywhere or counted.
"""
import html, json, pathlib, sys
import connect, site_search
import clip_guide, transcripts
from site_data import SERIES
e = html.escape
HERE = pathlib.Path(__file__).resolve().parent
INDEX = "js/topic-index.json"

def href(q, up=""): return f"{up}questions/{q['slug']}.html"

def _answers(g):
    """The guest's own paragraphs from the interview: (id, start time, text, the question Acadia had just asked)"""
    out = []; asked = ""; when = "0:00"
    for part, pid, who, at, first, text in transcripts.paragraphs(g):
        when = at or when  # a very short reply can have no time of its own
        if part != "[Interview]": continue
        if who == "Acadia": asked = text if first else f"{asked} {text}"; continue
        out.append((pid, when, text, asked)); asked = ""
    return out

def load(gs):
    questions = json.loads((HERE / "topic_questions.json").read_text(encoding="utf-8"))
    by = {g["slug"]: g for g in gs}
    for q in questions:
        for x in q["quotes"]:
            found = [(pid, at) for pid, at, text, asked in _answers(by[x["guest"]]) if x["quote"] in text]
            if len(found) != 1:
                sys.exit(f"topic_questions.json, {q['slug']}: the {x['guest']} quote is in {len(found)} transcript paragraphs, it should be in 1: {x['quote'][:70]}")
            x["pid"], x["at"] = found[0]
    return questions

def index(gs, questions):
    """Search data: each guest's paragraphs, with the question Acadia had just asked"""
    everyone = gs  # a new guest can be found by name before the transcript is up
    gs = [g for g in gs if transcripts.has(g)]
    at = {g["slug"]: i for i, g in enumerate(gs)}
    out = {"guests": [], "questions": [{"url": href(q), "q": q["question"], "words": q["words"],
                                         "quotes": [[at[x["guest"]], x["pid"], _dots(x["quote"]), x.get("about", "")] for x in q["quotes"]]} for q in questions],
           "site": site_search.rows(everyone)}
    for g in gs:
        rows = [[pid, _seconds(at), text, asked] for pid, at, text, asked in _answers(g)]
        out["guests"].append({"slug": g["slug"], "name": g["name"], "role": g["role_short"], "tag": f"Q{g['q']} \u00b7 Episode {g['ep']}",
                              "family": bool(g["family"]), "video": clip_guide.video(g["episode"], 0).split("&t=")[0], "p": rows})
    return json.dumps(out, ensure_ascii=False, separators=(",", ":")) + "\n"

def _seconds(at):
    m, s = at.split(":"); return int(m) * 60 + int(s)

def _dots(s):
    """Show where a quote starts or stops partway through a sentence"""
    return ("\u2026 " if s[0].islower() else "") + s + ("" if s[-1] in ".?!\"" else " \u2026")

def _family():
    note = SERIES[1]["family"]
    return f'<p class="note" id="family-note">* {e(note)}</p>'

def body(questions, ver):
    groups = {}
    for q in questions: groups.setdefault(q["group"], []).append(q)
    lists = "".join(f'<div class="series-block"><h3>{e(name)}</h3><ul class="t-list">'
                    + "".join(f'<li><a href="{href(q)}">{e(q["question"])}</a><span>{len(q["quotes"])} guests</span></li>' for q in qs) + "</ul></div>"
                    for name, qs in groups.items())
    return f'''<main id="main">
<div class="hero"><div class="wrap">
  <p class="eyebrow">Topic finder</p>
  <h1>What are you curious about?</h1>
  <p class="lede">One search for every job, major and episode, and for what our guests said in their own words.</p>
  <noscript><style>#tf-form {{ display: none; }}</style></noscript>
  <form class="tf-form" id="tf-form" role="search">
    <label for="tf-q">Type a word or a question</label>
    <div class="tf-row"><input id="tf-q" type="search" autocomplete="off" maxlength="200" aria-describedby="tf-help"/><button class="btn gold" type="submit">Search</button></div>
    <p class="fine" id="tf-help">The search runs on your device. We never see what you type.</p>
    <div class="sf-try" role="group" aria-label="Searches to try">{"".join(f'<button type="button">{w}</button>' for w in ("Climate", "Animals", "Money", "Can AI be fair?", "Art"))}</div>
  </form>
  <noscript><p class="note">Search needs JavaScript. Every question below works without it.</p></noscript>
</div></div>
<section id="tf-results" aria-labelledby="tf-count" data-index="{INDEX}?v={ver(INDEX)}" hidden><div class="wrap">
  <h2 id="tf-count" tabindex="-1"></h2>
  <div id="tf-out"></div>
</div></section>
<section class="band alt" aria-labelledby="questions"><div class="wrap">
  <h2 id="questions">Start with a question</h2>
  {lists}
</div></section>
</main>
<script src="js/topic-finder.js?v={ver("js/topic-finder.js")}" defer></script>
'''

def question_body(q, questions, gs):
    by = {g["slug"]: g for g in gs}
    items = ""; family = False
    for x in q["quotes"]:
        g = by[x["guest"]]; name = e(g["name"]); family = family or bool(g["family"])
        about = f'<p class="tf-about">{e(x["about"])}</p>' if x.get("about") else ""
        items += f'''<li>{about}<blockquote><p>{e(_dots(x["quote"]))}</p></blockquote>
<p class="tf-who"><a href="../guests/{g["slug"]}.html">{name}</a>{clip_guide._fn(g)} <span>{e(g["role_short"])} \u00b7 Q{g["q"]} \u00b7 Episode {g["ep"]}</span></p>
<p class="tf-go"><a href="{transcripts.href(g, "../")}#{x["pid"]}" data-track="Topic finder|transcript">Transcript<span class="sr-only">: {name}</span></a><a href="{e(clip_guide.video(g["episode"], _seconds(x["at"])))}" data-track="Topic finder|play">Hear it on YouTube<span class="sr-only">: {name}</span> <span>at {x["at"]}</span></a></p></li>
'''
    more = "".join(f'<li><a href="{r["slug"]}.html">{e(r["question"])}</a><span>{len(r["quotes"])} guests</span></li>' for r in questions if r["group"] == q["group"] and r is not q)
    return f'''<main id="main">
<div class="hero"><div class="wrap">
  <p class="eyebrow"><a href="../topic-finder.html" style="color:inherit">Topic finder</a> \u00b7 {e(q["group"])}</p>
  <h1>{e(q["question"])}</h1>
  <p class="lede">{e(q["intro"])}</p>
</div></div>
<section aria-labelledby="said"><div class="wrap">
  <h2 id="said">What {len(q["quotes"])} guests said</h2>
  <p class="fine">Short parts of longer answers, lightly edited for reading. Open the transcript for everything the guest said.</p>
  <ul class="tf-list">{items}</ul>
  {_family() if family else ""}
</div></section>
<section class="band alt" aria-labelledby="talk"><div class="wrap">
  <h2 id="talk">Think or talk about it</h2>
  <p class="lede">{e(q["talk"])}</p>{connect.next_links(q["slug"], "../")}
</div></section>
<section aria-labelledby="more"><div class="wrap">
  <h2 id="more">More questions</h2>
  <ul class="t-list">{more}</ul>
  <div class="btns"><a class="btn gold" href="../topic-finder.html">Search for something else</a></div>
</div></section>
</main>'''
