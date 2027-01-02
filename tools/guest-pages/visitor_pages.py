"""One short page for each kind of visitor. Words for the pages and their one-page printouts live here.

PAGES: file name -> title, description, body, and the scripts it needs. build_site.py writes them.
Printouts: python3 tools/guest-pages/visitor_pages.py .   makes teach/visitors/*.pdf (black on white, one page each),
then run tools/a11y/fix_pdf_tags.py on them.
Guest quotes must match the transcript word for word: said() in guest_quotes.py stops the build if one doesn't.
"""
import html, pathlib, re, subprocess, sys, tempfile
import ai_pages, career_day_page, compare_jobs, majors, map_pages, money_pages, student_year, teacher_tools
from guest_quotes import said
from paths import P
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
e = html.escape
PDF = "teach/visitors/"

def hero(eyebrow, h1, lede, art):
    return f'''<div class="hero"><div class="wrap"><div class="txt">
  <p class="eyebrow">{eyebrow}</p>
  <h1>{h1}</h1>
  <p class="lede">{lede}</p>
</div>{ART[art]}</div></div>
<div class="wrap v-grid">'''

# Flat drawings for the top of each page: the majors guide's style
_svg = lambda x: f'<svg viewBox="0 0 250 150" width="250" height="150" aria-hidden="true">{x}</svg>'
ART = {
 "steps": _svg('<g stroke="#fff" stroke-width="3"><rect x="14" y="112" width="52" height="30" rx="6" fill="#f2c14e"/><rect x="70" y="86" width="52" height="56" rx="6" fill="#139a83"/><rect x="126" y="60" width="52" height="82" rx="6" fill="#2f62d9"/><rect x="182" y="34" width="52" height="108" rx="6" fill="#0f38a0"/></g><path d="M208 30V6l24 8-24 8" fill="#f2c14e" stroke="#0a1140" stroke-width="4" stroke-linejoin="round"/>'),
 "letter": _svg('<path d="M30 70 125 18l95 52v80H30z" fill="#0f38a0"/><rect x="52" y="30" width="146" height="110" rx="5" fill="#fff"/><path d="M70 52h64M70 68h108M70 82h108M70 96h72" stroke="#9db8ea" stroke-width="6" stroke-linecap="round"/><path d="M30 70l95 56 95-56v80H30z" fill="#2f62d9"/><path d="M30 150l78-34M220 150l-78-34" stroke="#0f38a0" stroke-width="3"/><circle cx="178" cy="50" r="13" fill="#f2c14e"/>'),
 "signs": _svg('<g stroke="#0a1140" stroke-width="7" stroke-linecap="round"><path d="M48 80v70M125 66v84M202 80v70"/></g><rect x="14" y="36" width="68" height="50" rx="9" fill="#0f38a0"/><rect x="84" y="16" width="82" height="58" rx="9" fill="#fff"/><rect x="168" y="36" width="68" height="50" rx="9" fill="#139a83"/><g font-family="Georgia,serif" font-weight="700" text-anchor="middle"><text x="48" y="70" font-size="26" fill="#fff">AI</text><text x="125" y="53" font-size="24" fill="#0a1140">both</text></g><circle cx="202" cy="53" r="8" fill="#fff"/><path d="M186 78c0-20 32-20 32 0z" fill="#fff"/>'),
 "cards": _svg('<g transform="rotate(-9 62 100)"><rect x="24" y="40" width="70" height="100" rx="9" fill="#fff"/><path d="M40 62h38M40 76h28" stroke="#9db8ea" stroke-width="6" stroke-linecap="round"/><path d="M34 52l50 76M84 52l-50 76" stroke="#d8453a" stroke-width="7" stroke-linecap="round"/></g><rect x="92" y="28" width="70" height="108" rx="9" fill="#0f38a0"/><path d="M108 52h38M108 66h26" stroke="#c9d8fb" stroke-width="6" stroke-linecap="round"/><circle cx="127" cy="102" r="15" fill="#f2c14e"/><g transform="rotate(9 200 100)"><rect x="164" y="40" width="70" height="100" rx="9" fill="#139a83"/><path d="M180 62h38M180 76h28" stroke="#d6f5ef" stroke-width="6" stroke-linecap="round"/><path d="M186 118l14-26 14 26z" fill="#fff"/></g>'),
 "talk": _svg('<path d="M20 12h104a13 13 0 0 1 13 13v58a13 13 0 0 1-13 13H62l-25 22V96H20A13 13 0 0 1 7 83V25a13 13 0 0 1 13-13z" fill="#0f38a0"/><path d="M58 42c0-17 28-17 28 0 0 11-14 11-14 22" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round"/><circle cx="72" cy="79" r="5" fill="#fff"/><path d="M130 62h98a13 13 0 0 1 13 13v36a13 13 0 0 1-13 13h-12v22l-26-22h-60a13 13 0 0 1-13-13V75a13 13 0 0 1 13-13z" fill="#fff" stroke="#0a1140" stroke-width="2.5"/><path d="M136 84h84M136 102h52" stroke="#9db8ea" stroke-width="7" stroke-linecap="round"/>'),
 "ways": _svg('<g fill="none" stroke="#0a1140" stroke-width="6" stroke-linecap="round"><path d="M125 146V112M125 112C125 84 38 104 38 66M125 112C125 90 96 96 96 52M125 112c0-22 29-16 29-60M125 112c0-28 87-8 87-46"/></g><circle cx="38" cy="50" r="19" fill="#f2c14e"/><circle cx="96" cy="32" r="19" fill="#0f38a0"/><circle cx="154" cy="32" r="19" fill="#139a83"/><circle cx="212" cy="50" r="19" fill="#2f62d9"/>'),
 "coins": _svg('<path d="M8 118h234" stroke="#0a1140" stroke-width="6" stroke-linecap="round"/><g stroke="#fff" stroke-width="3"><rect x="24" y="92" width="52" height="24" rx="6" fill="#f2c14e"/><rect x="98" y="68" width="52" height="24" rx="6" fill="#139a83"/><rect x="98" y="92" width="52" height="24" rx="6" fill="#f2c14e"/><rect x="172" y="44" width="52" height="24" rx="6" fill="#2f62d9"/><rect x="172" y="68" width="52" height="24" rx="6" fill="#139a83"/><rect x="172" y="92" width="52" height="24" rx="6" fill="#f2c14e"/></g><path d="M198 10 232 24l-34 14-34-14z" fill="#0a1140"/><path d="M232 24v16" stroke="#0a1140" stroke-width="4" stroke-linecap="round"/>'),
 "abc": _svg('<rect x="22" y="26" width="92" height="112" rx="9" fill="#0f38a0"/><rect x="136" y="26" width="92" height="112" rx="9" fill="#fff"/><path d="M125 30v112" stroke="#0a1140" stroke-width="7" stroke-linecap="round"/><text x="68" y="86" font-family="Georgia,serif" font-weight="700" font-size="40" fill="#fff" text-anchor="middle">Aa</text><path d="M40 106h56M40 120h36" stroke="#9db8ea" stroke-width="6" stroke-linecap="round"/><path d="M154 52h56M154 70h40M154 92h56M154 110h30" stroke="#9db8ea" stroke-width="6" stroke-linecap="round"/><circle cx="206" cy="116" r="13" fill="#f2c14e"/>'),
 "drawers": _svg('<rect x="40" y="14" width="170" height="130" rx="9" fill="#0f38a0"/><g fill="#fff"><rect x="52" y="26" width="146" height="32" rx="5"/><rect x="52" y="64" width="146" height="32" rx="5"/><rect x="52" y="102" width="146" height="32" rx="5"/></g><path d="M113 42h24M113 80h24M113 118h24" stroke="#0a1140" stroke-width="5" stroke-linecap="round"/><circle cx="72" cy="42" r="7" fill="#f2c14e"/><circle cx="72" cy="80" r="7" fill="#139a83"/><circle cx="72" cy="118" r="7" fill="#2f62d9"/>'),
 "bell": _svg('<rect x="20" y="22" width="150" height="96" rx="8" fill="#0f38a0"/><path d="M40 46h74M40 64h100M40 82h58" stroke="#c9d8fb" stroke-width="6" stroke-linecap="round"/><path d="M20 126h150" stroke="#0a1140" stroke-width="7" stroke-linecap="round"/><circle cx="196" cy="98" r="38" fill="#fff" stroke="#0a1140" stroke-width="5"/><path d="M196 74v24l16 10" stroke="#0a1140" stroke-width="5" fill="none" stroke-linecap="round"/>'),
 "scales": _svg('<rect x="18" y="26" width="98" height="116" rx="9" fill="#fff"/><rect x="134" y="26" width="98" height="116" rx="9" fill="#0f38a0"/><circle cx="67" cy="54" r="15" fill="#f2c14e"/><circle cx="183" cy="54" r="15" fill="#139a83"/><path d="M36 88h62M36 104h44M36 120h54" stroke="#9db8ea" stroke-width="6" stroke-linecap="round"/><path d="M152 88h50M152 104h62M152 120h36" stroke="#c9d8fb" stroke-width="6" stroke-linecap="round"/>'),
 "tables": _svg('<g stroke="#0a1140" stroke-width="5" stroke-linecap="round"><path d="M20 140l8-34M88 140l-8-34M162 140l8-34M230 140l-8-34M91 92l8-28M159 92l-8-28"/></g><rect x="10" y="98" width="88" height="14" rx="5" fill="#0f38a0"/><rect x="152" y="98" width="88" height="14" rx="5" fill="#139a83"/><rect x="82" y="54" width="86" height="13" rx="5" fill="#2f62d9"/><path d="M34 98l8-36h28l8 36z" fill="#f2c14e"/><path d="M176 98l8-36h28l8 36z" fill="#f2c14e"/><path d="M107 54l7-36h24l7 36z" fill="#f2c14e"/><path d="M48 76h16M190 76h16M118 32h16" stroke="#0a1140" stroke-width="5" stroke-linecap="round"/>'),
 "think": _svg('<rect x="18" y="58" width="124" height="82" rx="8" fill="#fff"/><path d="M36 80h74M36 96h88M36 112h52" stroke="#9db8ea" stroke-width="6" stroke-linecap="round"/><path d="M104 118 156 66l14 14-52 52-19 5z" fill="#f2c14e"/><path d="M156 66l14 14" stroke="#0a1140" stroke-width="4"/><path d="M150 10h78a11 11 0 0 1 11 11v32a11 11 0 0 1-11 11h-26l-16 16V64h-36a11 11 0 0 1-11-11V21a11 11 0 0 1 11-11z" fill="#139a83"/><path d="M182 30c0-10 17-10 17 0 0 7-8 7-8 12" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round"/><circle cx="191" cy="52" r="3.4" fill="#fff"/>'),
 "mic": _svg('<rect x="28" y="30" width="150" height="100" rx="10" fill="#0a1140"/><rect x="38" y="40" width="62" height="80" rx="5" fill="#c4f1ea"/><rect x="106" y="40" width="62" height="80" rx="5" fill="#fff3c4"/><circle cx="69" cy="70" r="13" fill="#0f38a0"/><path d="M47 120c0-38 44-38 44 0z" fill="#0f38a0"/><circle cx="137" cy="70" r="13" fill="#139a83"/><path d="M115 120c0-38 44-38 44 0z" fill="#139a83"/><path d="M12 150h182l-12-20H24z" fill="#2f62d9"/><rect x="204" y="46" width="24" height="46" rx="12" fill="#2f62d9"/><path d="M196 74c0 34 40 34 40 0M216 100v50" stroke="#0a1140" stroke-width="5" fill="none" stroke-linecap="round"/>'),
}

# ---------- Students: email someone whose job you like ----------
SWAPS = [("Can you tell me about your career?", "What did you think this job was before you started?"),
         ("Do you like your job?", "Which part of your week do you look forward to?"),
         ("Is AI taking over your field?", "What has AI changed in your work so far?"),
         ("How do I get a job like yours?", "What could I try this month to see if I\u2019d like it?")]
SAFE = ["<strong>Show a parent or another adult you trust</strong> before you send it. Under 13? Ask them to send it for you.",
        "<strong>Write to a work email,</strong> not a personal account or a private message.",
        "<strong>Use your first name.</strong> Leave out your address, phone number, school and photos.",
        "<strong>Meet by video or at their workplace,</strong> with an adult you trust there.",
        "<strong>If anything feels odd, stop</strong> and show an adult. You don\u2019t owe anyone a reply."]
AFTER = [("First", "Pick someone", "Someone nearby, like a vet or a city planner. The author of a book you liked. Or ask your counselor about a former student."),
         ("They answer", "Say thank you within a day", "Tell them one thing you\u2019ll do because of it."),
         ("A week goes by", "Send one short, friendly reminder", "Then leave it."),
         ("Still nothing", "Write to someone else", "It happens to everyone.")]

def email_page():
    swaps = "".join(f'<li><span class="no">Instead of \u201c{e(a)}\u201d</span><span class="yes"><span class="sr-only">Ask: </span><span>{e(b)}</span></span></li>' for a, b in SWAPS)
    f = lambda i, label, eg, cls="", more="": f'<div{cls}><label class="v-f" for="v-{i}">{label}</label><input type="text" id="v-{i}" placeholder="{e(eg)}" autocomplete="off" maxlength="160"/>{more}</div>'
    m = lambda i, eg: f'<mark data-f="{i}">{e(eg)}</mark>'
    return f'''<main id="main" class="v sun">
{hero("For students", "Email someone whose job you like", "A few sentences can get you a real answer. Write yours here.", "letter")}
<section class="wide" aria-labelledby="write">
  <h2 id="write">Write your email</h2>
  <p>Nothing you type is sent, saved or counted. You copy it and send it yourself.</p>
  <div class="v-mail plain" id="v-mail">
    <form id="v-form" class="v-form" hidden>
      {f("to", "Who is it to?", "Dr. Rivera")}
      {f("field", "What do they work on?", "coral reefs")}
      {f("found", "How did you find them?", "your talk at our library")}
      {f("me", "Your first name", "Sam")}
      {f("q", "Your one question", SWAPS[0][1], ' class="full"', '<button type="button" class="v-idea" id="v-idea">Give me a question</button>')}
      <fieldset class="full"><legend>What are you asking for?</legend>
        <label><input type="radio" name="v-ask" id="v-reply" checked/> A short reply</label>
        <label><input type="radio" name="v-ask" id="v-call"/> A 15-minute video call</label>
      </fieldset>
    </form>
    <div>
      <div class="v-letter" id="v-letter" role="group" aria-label="Your email">
        <p class="subj"><strong>Subject:</strong> A student\u2019s question about your work</p>
        <p>Hello {m("to", "Dr. Rivera")},</p>
        <p>I\u2019m a student, and I\u2019m curious about {m("field", "coral reefs")}. I found you through {m("found", "your talk at our library")}.</p>
        <p>I have one question: {m("q", SWAPS[0][1])}</p>
        <p data-ask="reply">Even a sentence or two would help.</p>
        <p data-ask="call" hidden>Could we talk about it for 15 minutes by video? A parent or teacher will be there too.</p>
        <p>Thank you for your time,<br/>{m("me", "Sam")}</p>
      </div>
      <div class="v-copy" id="v-copyrow" hidden><button type="button" class="btn ink" id="v-copy">Copy my email</button><p id="v-said" role="status"></p></div>
    </div>
  </div>
</section>
<section aria-labelledby="ask">
  <h2 id="ask">Ask one thing they can answer fast</h2>
  <ul class="v-swap">{swaps}</ul>
</section>
<section class="tint" aria-labelledby="safe">
  <h2 id="safe">Stay safe</h2>
  <ul class="v-list">{"".join(f"<li>{s}</li>" for s in SAFE)}</ul>
</section>
<section class="wide" aria-labelledby="next">
  <h2 id="next">Before and after you send it</h2>
  <ul class="v-plan">{"".join(f'<li><span class="m">{a}</span><h3>{b}</h3><div><p>{c}</p></div></li>' for a, b, c in AFTER)}</ul>
  <div class="v-pair">{said("aaron-klein", "People will respond. You reached out to me, and I didn\u2019t know you.", "[Aaron Klein], economist, on saying yes to our interview")}
  {said("gabriel-wardi", "don\u2019t get discouraged if you reach out to someone you really want to work with and they don\u2019t respond.", "[Dr. Gabriel Wardi], emergency doctor")}</div>
  <p class="v-print">Want us to ask an expert for you? <a href="index.html#ask">Send us your question</a>, and we may ask it in a future interview.</p>
  {pdf_link("Email_Someone_low-ink.pdf", "Print a fill-in copy (PDF)")}
</section>
</div></main>'''

def email_print():
    line = '<span class="ln"></span>'
    return f'''<h1>Email someone whose job you like</h1>
<p class="sub">Fill in the blanks, then type it up and send it yourself.</p>
<div class="letter"><p><strong>Subject:</strong> A student\u2019s question about your work</p>
<p>Hello {line},</p>
<p>I\u2019m a student, and I\u2019m curious about {line}.</p><p>I found you through {line}.</p>
<p>I have one question: {line}</p><p><span class="ln full"></span></p>
<p>Even a sentence or two would help.</p>
<p>Thank you for your time,</p><p>{line}</p></div>
<h2>Ask one thing they can answer fast</h2>
<table><thead><tr><th>Instead of</th><th>Ask</th></tr></thead><tbody>{"".join(f"<tr><td>{e(a)}</td><td><strong>{e(b)}</strong></td></tr>" for a, b in SWAPS)}</tbody></table>
<h2>Stay safe</h2>
<ul>{"".join(f"<li>{s}</li>" for s in SAFE)}</ul>
<h2>Then what?</h2>
<p><strong>They answer:</strong> say thank you within a day. <strong>A week goes by:</strong> send one short reminder. <strong>Still nothing:</strong> it happens to everyone. Write to someone else.</p>'''

def plan(steps):
    return '<ol class="v-plan">' + "".join(f'<li><span class="m">{m} min</span><h3>{t}</h3><div>{d}</div></li>' for m, t, d in steps) + "</ol>"

def pdf_link(f, text): return f'<p class="v-print"><a href="{PDF}{f}" data-track="{f[:-12].replace("_", " ")}|view">{text}</a></p>'

# ---------- Teachers: a class built on the majors guide and the games ----------
# Guesses for the whole class: (major, start of the task). The words, answers and sources are the majors guide's own.
ROUNDS = [("music", "Flood a streaming"), ("nursing", "Spot a patient"), ("robotics-and-mechatronics", "Tidy a real"), ("elementary-education", "Plan next week"), ("theatre", "Save the show")]
GROUPS = ["nursing", "computer-science", "robotics-and-mechatronics", "accounting", "elementary-education", "music"]
ANSWER = {"a": "AI", "b": "Both", "p": "A person"}
STD = __import__("runpy").run_path(str(ROOT / "tools/teach/lessons/standards.py"))["BANK"]
major = {m["slug"]: m["name"] for m in majors.all_majors()}
page_no = {m["slug"]: i + 4 for i, m in enumerate(majors.all_majors())}  # page in Majors_Guide_low-ink.pdf: nursing is page 4

def rounds():
    for m, start in ROUNDS:
        yield (m,) + tuple(next(q for q in majors.short()[m]["q"] if q[0].startswith(start)))

def teacher_page():
    rs = "".join(f'<details class="v-round"><summary>{e(t, quote=False)}</summary><p class="a"><strong>{ANSWER[a]}</strong>{e(w, quote=False)}</p><p class="w">Source on the <a href="majors/{m}.html">{e(major[m])}</a> page</p></details>' for m, t, a, w in rounds())
    gs = "".join(f'<li><a href="majors/{g}.html">{e(major[g])}</a></li>' for g in GROUPS)
    return f"""<main id="main" class="v lilac">
{hero("For teachers", "One class: who does the job?", "Students guess what AI does at work, then argue about it. 45 minutes, for grades 9 to 12.", "signs")}
<section class="wide" aria-labelledby="plan">
  <h2 id="plan">The plan</h2>
  <p>You need one screen, and a phone or a printed page for each group.</p>
  {plan([(5, "Warm up", "<p>Think of a job you know well. Write down one part you\u2019d let AI do, and one part you\u2019d keep for a person.</p>"),
         (10, "Guess together", '<p>Show the <a href="#guess">five tasks below</a>. Students point to a corner: AI, a person or both. Ask one student why, then show the answer.</p>'),
         (15, "Dig in, in groups", f'<p>Each group takes one major. They guess who does each job, play the game, and read \u201cTwo sides.\u201d</p><ul class="mj-chips">{gs}</ul><p>Or let them pick from <a href="majors.html">all 100</a>.</p>'),
         (10, "Make a case", "<p>One minute each. What surprised your group? Which of the two sides do you take, and what\u2019s your evidence?</p>"),
         (5, "Look back", "<p>Read your warm-up again. What would you change now, and why?</p>")])}
</section>
<section class="wide tint" aria-labelledby="guess">
  <h2 id="guess">Guess together</h2>
  <p>Who does this today: AI, a person or both?</p>
  <div id="v-rounds">{rs}<div class="v-step" id="v-step" hidden><p id="v-at" role="status"></p><button type="button" class="btn" id="v-next">Next one</button></div></div>
  {said("julia-adler-milstein", "that\u2019s actually something that\u2019s really hard for humans to do in general: to look at something that\u2019s right most of the time and catch the few instances when it\u2019s not right.", "[Dr. Julia Adler-Milstein], who studies AI in hospitals, on catching its mistakes")}
</section>
<section class="wide" aria-labelledby="print">
  <h2 id="print">Handouts</h2>
  <ul class="v-cols across">
    <li><h3><a href="{PDF}Who_Does_the_Job_low-ink.pdf" data-track="Who Does the Job|view">Plan and student sheet (PDF)</a></h3><p>Two pages, black on white. The answers are on yours.</p></li>
    <li><h3><a href="teach/majors/Majors_Guide_low-ink.pdf" data-track="Majors Guide|view">All 100 majors (PDF)</a></h3><p>No phones? Print one page per group. The answers are at the bottom, so fold them under.</p></li>
  </ul>
</section>
<section class="wide" aria-labelledby="change">
  <h2 id="change">Make it fit</h2>
  <dl class="know-list v-know">
    <dt>20 minutes</dt><dd>Warm up, guess together, look back.</dd>
    <dt>Homework</dt><dd>The <a href="majors/challenge.html">three-major challenge</a>: pick three, vote and print a card.</dd>
    <dt>Early finishers</dt><dd><a href="games.html">Try a small part of 47 jobs</a>.</dd>
    <dt>\u201cWill AI take my job?\u201d</dt><dd>\u201cNobody knows yet\u201d is an honest answer. Here is <a href="majors/for-counselors.html">what two studies found</a>.</dd>
    <dt>Standards</dt><dd>Common Core ELA {STD["sl1"][1]} (discussion) and {STD["sl4"][1]} (presenting evidence). We matched these ourselves.</dd>
  </dl>
  <p class="alt-plan"><strong>This class is new.</strong> Nobody has taught it yet, so the timing is our best guess. <a href="feedback.html">Tell us how it went</a>.</p>
</section>
</div></main>"""

def teacher_print():
    key = "".join(f"<tr><td>{i}. {e(t, quote=False)}</td><td><strong>{ANSWER[a]}.</strong> {e(w, quote=False)}</td></tr>" for i, (m, t, a, w) in enumerate(rounds(), 1))
    blank = '<span class="ln full"></span>'
    return f"""<h1>Who does the job?</h1><p class="sub">One 45-minute class about AI and work. Teacher\u2019s page.</p>
<table><thead><tr><th style="width:.8in">Time</th><th>What to do</th></tr></thead><tbody>
<tr><td>5 min</td><td><strong>Warm up.</strong> Students think of a job they know well and do part 1 of the sheet.</td></tr>
<tr><td>10 min</td><td><strong>Guess together.</strong> Read out the five tasks below. Students point to a corner: AI, a person or both. Ask one student why, then share the answer.</td></tr>
<tr><td>15 min</td><td><strong>Dig in.</strong> Each group takes one major at pathsofcuriosity.com/majors and does part 2.</td></tr>
<tr><td>10 min</td><td><strong>Make a case.</strong> One minute per group: what surprised you, and which side do you take?</td></tr>
<tr><td>5 min</td><td><strong>Look back.</strong> Students do part 3.</td></tr></tbody></table>
<h2>Guess together: tasks and answers</h2>
<table><thead><tr><th style="width:2.4in">Task</th><th>Who does it today</th></tr></thead><tbody>{key}</tbody></table>
<h2>No phones?</h2>
<p>Print one page per group from the 100-majors PDF on the same website. The answers are at the bottom of each page, so fold them under. Try {", ".join(f"{major[g].lower()} (page {page_no[g]})" for g in GROUPS[:-1])} and {major[GROUPS[-1]].lower()} (page {page_no[GROUPS[-1]]}).</p>
<h2>If someone asks, \u201cWill AI take my job?\u201d</h2>
<p>\u201cNobody knows yet\u201d is an honest answer. Ask which part of the job they\u2019d want to do themselves.</p>
<section class="new"><h1>Who does the job?</h1><p class="sub">Name: <span class="ln"></span></p>
<h2>1. Before</h2><p>A job I know well: <span class="ln"></span></p><p>One part I\u2019d let AI do:</p>{blank}<p>One part I\u2019d keep for a person:</p>{blank}
<h2>2. With your group</h2><p>Our major: <span class="ln"></span></p>
<table class="tall"><thead><tr><th>Task on the page</th><th style="width:1.5in">Our guess</th><th style="width:1.5in">The answer</th></tr></thead><tbody>{"<tr><td>&nbsp;</td><td></td><td></td></tr>" * 3}</tbody></table>
<p>What surprised us:</p>{blank}<p>The side we take in \u201cTwo sides,\u201d and our evidence:</p>{blank}{blank}
<h2>3. After</h2><p>Look at part 1 again. What would you change now, and why?</p>{blank}{blank}</section>"""

# ---------- College advisors: a workshop for undecided students ----------
STAY = [("maura-grossman", "Maura Grossman", (1, 2, 3, 5)), ("jathan-sadowski", "Jathan Sadowski", (0, 1, 3)), ("michael-zevin", "Michael Zevin", (1, 2, 5))]
TELL = [("\u201cWhich major is safe?\u201d", "Nobody knows. Which work would you still like if the tools changed?"),
        ("\u201cEveryone else has decided.\u201d", 'Plenty will change. <a href="https://nces.ed.gov/pubs2018/2018434.pdf">About a third of bachelor\u2019s students switch majors</a> within three years.'),
        ("\u201cMy family wants me to pick this one.\u201d", "What do they hope it gives you? Let\u2019s find every major that could.")]
ADV_STEPS = [(5, "Guess", "Play two rounds of", "Read each turn out loud and let the room shout out a job."),
             (5, "Cross one out", "", "Write three majors you\u2019ve thought about. Cross out one, and say why. That\u2019s progress."),
             (10, "Compare the other two", "", "In pairs, ask: What would you study most days? Which jobs surprised you? What would you miss?"),
             (10, "Plan one small test", "", "Pick something you can do in two weeks. Decide now what a yes and a no would look like.")]
TESTS = ["Sit in on one class", "Do the free activity on the major\u2019s page", "Ask a student in that major what their week is like", "Email someone who does the job"]

def advisor_page():
    clean = lambda s: s.replace("**", "")
    cols = "".join(f'<li><h3><a href="guests/{s}.html">{n}</a></h3><ol class="v-turns">' + "".join(f'<li>{e(clean(P[s]["stops"][i][2]), quote=False)}</li>' for i in at) + "</ol></li>" for s, n, at in STAY)
    st = [(5, "Guess", f'<p>Play two rounds of <a href="games.html#paths">Where did their path lead?</a> on one screen. {ADV_STEPS[0][3]}</p>'),
          (5, ADV_STEPS[1][1], f"<p>{ADV_STEPS[1][3]}</p>"),
          (10, ADV_STEPS[2][1], f'<p>Put them <a href="majors/compare.html">side by side</a>. {ADV_STEPS[2][3]}</p>'),
          (10, ADV_STEPS[3][1], f"<p>{ADV_STEPS[3][3]}</p>")]
    tests = "".join(f"<li>{t}</li>" for t in [TESTS[0], TESTS[1], TESTS[2], '<a href="email-someone.html">Email someone who does the job</a>'])
    return f"""<main id="main" class="v mint">
{hero("For college advisors", "Undecided? Cross one out", "A 30-minute workshop for a group of undecided students. Each one leaves with one small test to run.", "cards")}
<section class="wide" aria-labelledby="plan">
  <h2 id="plan">The plan</h2>
  <p>Works in a first-year seminar, a residence hall or online. You need one screen, and a phone or laptop for each pair.</p>
  {plan(st)}
  <h3 style="margin-top:12px">Small tests to choose from</h3>
  <ul class="v-list" style="margin-top:6px">{tests}</ul>
  {pdf_link("Undecided_Workshop_low-ink.pdf", "Print the plan and student sheet (PDF)")}
</section>
<section aria-labelledby="say">
  <h2 id="say">When they say\u2026</h2>
  <ul class="v-swap">{"".join(f"""<li><span class="no">{a}</span><span class="yes">{b}</span></li>""" for a, b in TELL)}</ul>
</section>
<section aria-labelledby="after">
  <h2 id="after">Two weeks later</h2>
  <p>Send them this:</p>
  <div class="v-say"><blockquote><p>\u201cWhat did you try? What did it rule out? Come by if you\u2019d like to pick the next one.\u201d</p></blockquote></div>
  <p class="v-print">One student at a time? Use the <a href="majors/for-counselors.html">15-minute conversation</a>.</p>
  {said("jennifer-leonard", "I actually think it\u2019s as important to know what you don\u2019t want to do as it is to know what you do want to do.", "[Jennifer Leonard], lawyer and founder of Creative Lawyers")}
</section>
<section class="wide" aria-labelledby="turns">
  <h2 id="turns">Three paths with a turn</h2>
  <ul class="v-cols across">{cols}</ul>
  <p>A few turns from each path. Their pages have the rest.</p>
</section>
<section class="wide" aria-labelledby="note">
  <h2 id="note">Good to know</h2>
  <p>Use your own catalog for requirements and deadlines. Pay and job figures here are for the whole US. This workshop is new, and nobody has run it yet. <a href="feedback.html">Tell us how it went</a>.</p>
</section>
</div></main>"""

def advisor_print():
    ln = '<span class="ln full"></span>'
    strip = lambda s: re.sub(r"<[^>]+>", "", s)
    return f"""<h1>Undecided? Cross one out</h1><p class="sub">A 30-minute workshop for undecided students. Advisor\u2019s page.</p>
<table><thead><tr><th style="width:.8in">Time</th><th>What to do</th></tr></thead><tbody>
<tr><td>5 min</td><td><strong>Guess.</strong> Play two rounds of \u201cWhere did their path lead?\u201d at pathsofcuriosity.com/games. {ADV_STEPS[0][3]}</td></tr>
<tr><td>5 min</td><td><strong>Cross one out.</strong> {ADV_STEPS[1][3]}</td></tr>
<tr><td>10 min</td><td><strong>Compare the other two</strong> at pathsofcuriosity.com/majors/compare. {ADV_STEPS[2][3]}</td></tr>
<tr><td>10 min</td><td><strong>Plan one small test.</strong> {ADV_STEPS[3][3]}</td></tr></tbody></table>
<h2>When they say\u2026</h2>
<table><thead><tr><th style="width:2.6in">They say</th><th>You could say</th></tr></thead><tbody>{"".join(f"<tr><td>{a}</td><td>{strip(b)}</td></tr>" for a, b in TELL)}</tbody></table>
<p class="sub" style="font-size:9pt">Switching majors: US National Center for Education Statistics, NCES 2018-434.</p>
<h2>Two weeks later, send them this</h2>
<p>\u201cWhat did you try? What did it rule out? Come by if you\u2019d like to pick the next one.\u201d</p>
<h2>Good to know</h2>
<p>Use your own catalog for requirements and deadlines. This workshop is new, and nobody has run it yet.</p>
<section class="new"><h1>Cross one out</h1><p class="sub">Name: <span class="ln"></span></p>
<h2>1. Three majors I\u2019ve thought about</h2><p>Cross out one.</p>{ln}{ln}{ln}<p>Why I crossed it out:</p>{ln}
<h2>2. The two that are left</h2>
<table class="tall"><thead><tr><th style="width:2.2in">Question</th><th>First major</th><th>Second major</th></tr></thead><tbody>{"".join(f"<tr><td>{q}</td><td></td><td></td></tr>" for q in ("What would I study most days?", "Which jobs surprised me?", "What would I miss if I didn\u2019t pick it?"))}</tbody></table>
<h2>3. My small test</h2>
<ul class="boxes">{"".join(f"<li>{t}</li>" for t in TESTS)}<li>Something else: <span class="ln"></span></li></ul>
<p>I\u2019ll do it by: <span class="ln"></span></p><p>It\u2019s a yes if:</p>{ln}<p>It\u2019s a no if:</p>{ln}</section>"""

# ---------- Parents: questions for home ----------
ASKS = [("In the car", ["If you could watch any job for a day, which one?", "What did you see AI do this week? Was it any good?", "What do your friends come to you for help with?"]),
        ("At dinner", ["What should AI never be allowed to do?", "When did you last lose track of time?", "What\u2019s something you\u2019d like to be good at, even if nobody paid you?"]),
        ("After an episode", ["Would you want that person\u2019s Tuesday?", "What would you have asked them?", "What do you think they’re proudest of?"]),
        ("When they\u2019re worried", ["What would help you feel ready?", "Who do we know who does that job?", "What\u2019s one thing we could find out this week?"])]
INSTEAD = [("What do you want to be?", "What do you want to try next?", ""),
           ("AI will take that job.", "Which parts would still need you?", ""),
           ("Is there any money in that?", "Let\u2019s look up what it pays.", '<a href="careers.html">Career library</a>'),
           ("You\u2019ll grow out of it.", "Show me what you like about it.", "")]
TURN = ["What did you want to be at my age?", "Which job taught you the most?", "What has AI changed in your day, if anything?", "What are you glad you tried?"]

def parent_page():
    asks = "".join(f'<li><h3 class="m">{h}</h3><ul>{"".join(f"<li>{e(q)}</li>" for q in qs)}</ul></li>' for h, qs in ASKS)
    sw = "".join(f'<li><span class="no">Instead of \u201c{e(a)}\u201d</span><span class="yes"><span class="sr-only">Try: </span><span>{e(b)}</span>{f" {c}" if c else ""}</span></li>' for a, b, c in INSTEAD)
    return f"""<main id="main" class="v">
{hero("For parents and families", "Questions to ask at home", "Skip \u201cWhat do you want to do with your life?\u201d Start small.", "talk")}
<section class="wide tint" aria-labelledby="one">
  <h2 id="one">Ask one tonight</h2>
  <div class="v-deal" id="v-deal" hidden><div aria-live="polite"><span id="v-when"></span><p id="v-card"></p></div><button type="button" class="btn soft" id="v-more">Another question</button></div>
  <noscript><p>Pick any question below.</p></noscript>
  {pdf_link("Questions_at_Home_low-ink.pdf", "Print all 12 as cards (PDF)")}
</section>
<section class="wide" aria-labelledby="all">
  <h2 id="all">Pick your moment</h2>
  <ul class="v-plan v-moments">{asks}</ul>
</section>
<section aria-labelledby="swap">
  <h2 id="swap">Say it another way</h2>
  <ul class="v-swap">{sw}</ul>
</section>
<section aria-labelledby="turn">
  <h2 id="turn">Now let them interview you</h2>
  <p>Any work counts, paid or not.</p>
  <ol class="v-list">{"".join(f"<li>{e(q)}</li>" for q in TURN)}</ol>
  {said("syon-bhanot", "those moments that get you on a path, and help you develop and figure out what you want to do, can happen well after college, in some cases into your 30s and sometimes even your 40s.", "[Dr. Syon Bhanot], economist")}
</section>
<section class="wide" aria-labelledby="more">
  <h2 id="more">Next step together</h2>
  <ul class="v-cols across">
    <li><h3><a href="families.html">Listen to an episode</a></h3><p>Pick one that fits your student.</p></li>
    <li><h3><a href="games.html">Play a game</a></h3><p>Try a small part of 47 jobs.</p></li>
    <li><h3><a href="email-someone.html">Email someone</a></h3><p>Read it with them before they send it.</p></li>
  </ul>
</section>
</div></main>"""

def parent_print():
    cells = [(h, q) for h, qs in ASKS for q in qs]
    return f"""<h1>Questions to ask at home</h1><p class="sub">Cut these out and keep them in the car or by the table.</p>
<ul class="cut">{"".join(f"<li><span>{h}</span><strong>{e(q)}</strong></li>" for h, q in cells)}</ul>
<h2>Now let them interview you</h2><ol>{"".join(f"<li>{e(q)}</li>" for q in TURN)}</ol>"""

# ---------- Guests: what to expect once they say yes (be-a-guest.html is for people still deciding) ----------
GUEST_BEFORE = [("You see the questions first", "Change them, or add one you wish people asked."), ("Tell us how to introduce you", "How to say your name, and the title you’d like us to use."), ("Think of one story", "An unexpected turn, a first job, a day that changed your mind.")]
GUEST_DAY = [("Open our link", "We record on SquadCast. It runs in your web browser, and you don’t need an account."), ("Find a quiet spot", "Headphones stop echoes. Any pair works."), ("Talk like you would to a student", "Say what the initials stand for. If an answer goes wrong, stop and start it again.")]
GUEST_AFTER = [("Check it if you’d like", "Ask, and you can hear the episode before it comes out."), ("Get your own page", 'With a transcript and the path you took, like <a href="guests/artemis-spyrou.html">Artemis Spyrou’s</a>.'), ("Tell us what’s wrong", "If we got something wrong on your page, we’ll fix it.")]
GUEST_ASKED = ["How would you describe what you do today to your student self?", "Could you walk us through your path?", "How do you use AI in your work, if you do? What still needs a person?", "What could a student do in the next year to move toward this work?", "Which books or podcasts would you recommend?"]

def guest_page():
    cols = lambda x: f'<ul class="v-cols across">{"".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a, b in x)}</ul>'
    return f"""<main id="main" class="v">
{hero("For our guests", "What to expect", "Thank you for saying yes. Here’s how it goes, before, during and after.", "mic")}
<section class="wide" aria-labelledby="before"><h2 id="before">Before</h2>{cols(GUEST_BEFORE)}</section>
<section class="wide" aria-labelledby="day"><h2 id="day">On the day</h2>{cols(GUEST_DAY)}</section>
<section class="wide" aria-labelledby="after"><h2 id="after">After</h2>{cols(GUEST_AFTER)}</section>
<section aria-labelledby="asked">
  <h2 id="asked">Questions that often come up</h2>
  <ul class="v-list">{"".join(f"<li>{q}</li>" for q in GUEST_ASKED)}</ul>
</section>
<section class="tint" aria-labelledby="who2">
  <h2 id="who2">Who’s listening</h2>
  <p>High school and early college students, and the people who help them choose a path. Some may never have met anyone who does your job.</p>
  <p>Anything else? Write to <a href="mailto:pathsofcuriosity@gmail.com">pathsofcuriosity@gmail.com</a>.</p>
</section>
</div></main>"""

PAGES = {
 "this-year.html": dict(name="What to try this year", title="What to do in 9th, 10th, 11th and 12th grade to explore careers \u00b7 Paths of Curiosity",
    desc="Small things to try in grades 9, 10, 11 and 12, each from a scientist, lawyer, doctor or economist we interviewed. Tick a few and print your list.",
    body=lambda: student_year.year_page(hero, pdf_link), js=("this-year",), nav="start",
    card=("this-year", "For grades 9 to 12", "What to Try This Year", "24 small things, each from a guest", "compass"),
    search=("What to try this year, grades 9 to 12", "24 small things, each from a guest.", "freshman sophomore junior senior 9th 10th 11th 12th grade checklist to do first steps summer explore careers high school timeline")),
 "my-plan.html": dict(name="My plan", title="One-page career plan for high school students, free to print \u00b7 Paths of Curiosity",
    desc="Put one job, one way in and one next step on a single page and print it for yourself, your family or your counselor. Nothing you type is saved.",
    body=lambda: student_year.plan_page(hero, pdf_link), js=("my-plan",), nav="start",
    card=("my-plan", "For students", "My Plan, on One Page", "One job, one way in and one next step", "map"),
    search=("My plan, on one page", "One job, one way in and one next step.", "career plan template worksheet printable goals goal setting counselor meeting postsecondary plan graduation individual learning plan summary")),
 "compare-jobs.html": dict(name="Compare two jobs", title="Compare two jobs side by side: pay, schooling and AI \u00b7 Paths of Curiosity",
    desc="Put two of 47 jobs side by side: what you might do, typical pay, usual schooling, outlook, what AI is changing and one thing to try.",
    body=lambda: compare_jobs.page(hero), js=("compare-jobs",), nav="start",
    card=("compare-jobs", "For students", "Compare Two Jobs", "Pay, schooling, outlook and what AI is changing", "compass"),
    search=("Compare two jobs side by side", "Pay, schooling, outlook and AI.", "versus vs difference between careers which job should i choose better salary school side by side")),
 "find.html": dict(name="Find something to use", title="AI and careers activities, lessons and handouts: find what you need \u00b7 Paths of Curiosity",
    desc="Pick what you need and get a list: a 10-minute clip, a short activity, a full class or something to print, by subject, for teachers and counselors.",
    body=lambda: teacher_tools.find_page(hero, pdf_link), js=("find",), nav="teach",
    card=("find", "For teachers and counselors", "Find Something to Use", "A clip, an activity, a full class or a handout", "compass"),
    search=("Find a lesson, activity or handout", "Pick the kind, the time and the subject.", "filter browse all resources ten minute 10-minute activity worksheet printable class period bell ringer warm up advisory materials quick")),
 "substitute.html": dict(name="Substitute plan", title="Substitute teacher plan: a 45-minute class on AI and work \u00b7 Paths of Curiosity",
    desc="A no-prep, 45-minute class for a substitute teacher, grades 9 to 12: pick one of four short clips, follow six steps and hand out one page.",
    body=lambda: teacher_tools.sub_page(hero, pdf_link), js=(), nav="teach",
    card=("substitute", "For substitute teachers", "A 45-Minute Class, Ready to Go", "One clip, six steps and one page to hand out", "board"),
    search=("A plan for a substitute teacher", "45 minutes, no prep.", "sub plans emergency no prep absent cover lesson folder")),
 "ai-words.html": dict(name="AI words", title="AI words in plain English: a glossary for students \u00b7 Paths of Curiosity",
    desc=f"{ai_pages.COUNT} AI words explained in one line each, from algorithm to token, with a guest using each one, a short quiz and a class handout.",
    body=lambda: ai_pages.words_page(hero, pdf_link), js=("careers",), css=("job-games",), nav="start",
    card=("ai-words", "For students and teachers", "AI Words in Plain English", "What each one means, and a guest who used it", "book"),
    search=("AI words in plain English", "What algorithm, model, token and more mean.", "glossary vocabulary definitions dictionary terms define meaning " + " ".join(w[0].lower() for _, ws in ai_pages.WORDS for w in ws))),
 "ai-for-school.html": dict(name="AI for schoolwork", title="How to use AI for schoolwork and still learn \u00b7 Paths of Curiosity",
    desc="Five good habits, six things to ask AI that keep you thinking, how to credit it, and what studies have found about AI and learning.",
    body=lambda: ai_pages.school_page(hero, pdf_link), js=("careers",), css=("job-games",), nav="start",
    card=("ai-for-school", "For students", "Use AI for Schoolwork, and Still Learn", "Five habits and six things to ask", "compass"),
    search=("Use AI for schoolwork, and still learn", "Five habits and six things to ask.", "chatgpt claude gemini homework essay cheating plagiarism study tips prompts cite citation mla apa policy honest tutor")),
 "guest-maps.html": dict(name="Every guest\u2019s map", title="Career path examples: how 24 guests got there \u00b7 Paths of Curiosity",
    desc="See the real paths of 24 scientists, lawyers, doctors and economists side by side. Filter by first major, switching majors or going back to school.",
    body=map_pages.maps_page, js=("guest-maps",), nav="start",
    card=("guest-maps", "For students", "Every Guest\u2019s Map", "24 real paths, from college to today", "map"),
    search=("Every guest\u2019s map", "24 real paths, side by side.", "career path journey switched majors changed major back to school gap year law school medical school phd timeline")),
 "my-map.html": dict(name="Make your own map", title="Make your own career path map, free \u00b7 Paths of Curiosity",
    desc="Students: map the classes, jobs, clubs and moments that got you here, then print it. Free, no account, and nothing you type is saved.",
    body=map_pages.my_map_page, js=("my-map",), nav="start",
    card=("my-map", "For students", "Make Your Own Map", "Put a few stops on your path, then print it", "map"),
    search=("Make your own map", "Your classes, jobs and moments, on one card.", "my path finder career map template worksheet blank printable reflection timeline activity")),
 "other-ways.html": dict(name="More ways in", title="Careers without a four-year college degree: where to start \u00b7 Paths of Curiosity",
    desc="Apprenticeships, community college, certificates and the military: how each one works, what it costs, what to ask first and jobs it can lead to.",
    body=lambda: money_pages.ways_page(hero, pdf_link), js=(), nav="start",
    card=("other-ways", "For students", "More Ways In Than Four Years of College", "Four paths, what they cost and what to ask", "compass"),
    search=("More ways in than four years of college", "Apprenticeships, community college, certificates, military.", "trade school trades vocational apprentice associate degree army navy air force marines enlist no college skip college transfer gi bill training alternative")),
 "paying.html": dict(name="Paying for college or training", title="How to pay for college or training: what to do first \u00b7 Paths of Curiosity",
    desc="Where the money comes from, five steps for high school seniors, what college really costs after grants, and free official tools. Checked every month.",
    body=lambda: money_pages.pay_page(hero, pdf_link), js=(), nav="start",
    card=("paying", "For students and families", "Paying for College or Training", "What to do first, and the free tools that help", "home"),
    search=("Paying for college or training", "What to do first, with free official tools.", "money cost tuition financial aid fafsa pell grant scholarship scholarships loan loans debt work-study afford free price scam")),
 "email-someone.html": dict(name="Email someone", title="How to email someone whose job you like \u00b7 Paths of Curiosity",
    desc="Write a short email to someone whose job you like: fill in five blanks, ask one good question, stay safe, and know what to do if nobody answers.",
    body=email_page, js=("email-helper",), nav="start",
    card=("email-someone", "For students", "Email Someone Whose Job You Like", "Fill in five blanks and ask one good question", "mail"),
    search=("Email someone whose job you like", "Fill in five blanks and copy your email.", "write letter contact professional mentor network informational interview reach out shadow volunteer")),
 "who-does-the-job.html": dict(name="Who does the job", title="AI and jobs lesson plan: one 45-minute class \u00b7 Paths of Curiosity",
    desc="A free, ready-to-teach class: students guess what AI does at work, dig into one college major in groups, and argue a side. Plan, answers and student sheet.",
    body=teacher_page, js=("visitors",), nav="teach",
    card=("who-does-the-job", "For teachers", "One Class: Who Does the Job?", "Students guess what AI does at work, then argue about it", "board"),
    search=("One class: who does the job?", "A 45-minute class about AI and work.", "teacher lesson plan majors debate activity sub plan advisory")),
 "career-day.html": dict(name="Career Day in a Box", title="Free career day activities for high school \u00b7 Paths of Curiosity",
    desc="A free 45-minute career day kit for schools and libraries, with no speakers to book: video guests, five tables, slides, signs, a poster and student passports.",
    body=lambda: career_day_page.body(hero, plan), js=(), nav="teach",
    card=("career-day", "For schools and libraries", "Career Day in a Box", "45 minutes, five tables and no speakers to book", "board"),
    search=("Career Day in a Box", "A ready-to-run career day for a school or library.", "career day ideas activities games career fair event expo poster slides signs passport middle school high school librarian counselor teacher kit printable")),
 "undecided.html": dict(name="Undecided workshop", title="Undecided major workshop: free, 30 minutes \u00b7 Paths of Curiosity",
    desc="A free 30-minute workshop for college advisors: undecided students cross out a major, compare two and leave with one small test to run.",
    body=advisor_page, js=(), nav="",
    card=("undecided", "For college advisors", "Undecided? Cross One Out", "A 30-minute workshop for undecided students", "compass"),
    search=("Workshop for undecided students", "30 minutes, for college advisors.", "academic advisor adviser undeclared major choose first-year seminar switch change")),
 "talk-at-home.html": dict(name="Questions at home", title="12 questions to ask your teen about work and AI \u00b7 Paths of Curiosity",
    desc="Twelve small questions for the car or the dinner table, better ways to say the usual ones, and four your teen can ask you. Prints as cards.",
    body=parent_page, js=("visitors",), nav="",
    card=("talk-at-home", "For families", "Questions to Ask at Home", "Twelve small ones, for the car or the dinner table", "home"),
    search=("Questions to ask at home", "Twelve, for the car or the dinner table.", "parent family mom dad conversation dinner talk teen worried")),
 "your-interview.html": dict(name="Your interview", title="What to expect as a guest \u00b7 Paths of Curiosity",
    desc="What happens before, during and after an interview on Paths of Curiosity in an AI World.",
    body=guest_page, js=(), nav="",
    card=("your-interview", "For our guests", "What to Expect", "Before, during and after your interview", "mail"),
    search=("What to expect as a guest", "Before, during and after your interview.", "guest prepare squadcast recording")),
}
PRINTS = {"What_to_Try_This_Year_low-ink.pdf": ("What to try this year", "this-year.html", student_year.year_print),
 "My_Plan_low-ink.pdf": ("My plan, on one page", "my-plan.html", student_year.plan_print),
 "Substitute_Plan_low-ink.pdf": ("A 45-minute class, ready to go", "substitute.html", teacher_tools.sub_print),
 "AI_Words_low-ink.pdf": ("AI words in plain English", "ai-words.html", ai_pages.words_print),
 "Using_AI_for_Schoolwork_low-ink.pdf": ("Use AI for schoolwork, and still learn", "ai-for-school.html", ai_pages.school_print),
 "More_Ways_In_low-ink.pdf": ("More ways in than four years of college", "other-ways.html", money_pages.ways_print),
 "Paying_for_College_or_Training_low-ink.pdf": ("Paying for college or training", "paying.html", money_pages.pay_print),
 "My_Map_low-ink.pdf": ("My map", "my-map.html", map_pages.my_map_print),
 "Email_Someone_low-ink.pdf": ("Email someone whose job you like", "email-someone.html", email_print),
 "Who_Does_the_Job_low-ink.pdf": ("Who does the job? A 45-minute class", "who-does-the-job.html", teacher_print),
 "Undecided_Workshop_low-ink.pdf": ("Undecided? Cross one out: a 30-minute workshop", "undecided.html", advisor_print),
 "Questions_at_Home_low-ink.pdf": ("Questions to ask at home", "talk-at-home.html", parent_print)}

PRINT_CSS = """@page{size:letter;margin:.6in .75in .55in}*{box-sizing:border-box;margin:0;padding:0}
body{font:12pt/1.38 'DM Sans',Arial,sans-serif;color:#000}
h1{font:900 23pt/1.1 'Playfair Display',Georgia,serif}h2{font:700 14.5pt/1.2 'Playfair Display',Georgia,serif;margin:8pt 0 2pt}h3{font-size:12pt}
.sub{margin:3pt 0 8pt}ul,ol{padding-left:16pt}li{margin-top:2pt}p+p{margin-top:5pt}a{color:#000}
.letter{border:1.2pt solid #000;border-radius:4pt;padding:10pt 14pt}.letter p+p{margin-top:5pt}
.ln{display:inline-block;width:3.6in;border-bottom:1pt solid #000;height:14pt;vertical-align:baseline}.ln.full{width:100%}
table{width:100%;border-collapse:collapse}th,td{text-align:left;vertical-align:top;padding:2.5pt 8pt 2.5pt 0;border-bottom:.75pt solid #777}
.foot{display:flex;gap:10pt;align-items:center;margin-top:7pt;padding-top:5pt;border-top:1pt solid #000;font-size:9pt;break-inside:avoid}.foot svg{width:.62in;height:.62in;flex:none}
.new{break-before:page}.ln.full{height:20pt}.tall td{height:36pt}.boxes{list-style:none;padding:0}.boxes li::before{content:"";display:inline-block;width:10pt;height:10pt;border:1.2pt solid #000;margin-right:7pt}
.cut{list-style:none;padding:0;display:grid;grid-template-columns:1fr 1fr 1fr;border:1pt dashed #000;border-width:1pt 0 0 1pt;margin-top:6pt}.cut li{margin:0;height:1.45in;padding:9pt 11pt;border:1pt dashed #000;border-width:0 1pt 1pt 0;display:flex;flex-direction:column;gap:5pt}.cut span{font-size:10pt}.cut strong{font:700 14pt/1.25 "Playfair Display",Georgia,serif}"""

def make_prints(repo):
    import qrcode, qrcode.image.svg
    repo = pathlib.Path(repo).resolve(); out = repo / PDF; out.mkdir(parents=True, exist_ok=True)
    tmp = pathlib.Path(tempfile.mkdtemp()); jobs = []
    for f, (title, page, body) in PRINTS.items():
        s = qrcode.make(f"https://pathsofcuriosity.com/{page}?src=qr", image_factory=qrcode.image.svg.SvgPathImage, box_size=10, border=1).to_string(encoding="unicode")
        svg = s[s.find("<svg"):].replace("<svg", '<svg role="img" aria-label="QR code to this page on our website"', 1)
        doc = f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{title}</title><link rel="stylesheet" href="{(repo / "fonts/fonts.css").as_uri()}"><style>{PRINT_CSS}</style></head><body><main>{body()}</main><div class="foot">{svg}<p>pathsofcuriosity.com/{page}<br>Paths of Curiosity in an AI World, by Acadia and Alora Holve. Free to copy for non-commercial use, CC BY-NC-SA 4.0.</p></div></body></html>'
        (tmp / (f + ".html")).write_text(doc, encoding="utf-8"); jobs.append(f)
    js = "const{chromium}=require('playwright');(async()=>{const[d,o,...f]=process.argv.slice(1),b=await chromium.launch();for(const x of f){const p=await b.newPage();await p.goto('file://'+d+'/'+x+'.html');await p.evaluate(()=>document.fonts.ready);await p.pdf({path:o+'/'+x,preferCSSPageSize:true,tagged:true,outline:true});console.log('made',x)}await b.close()})()"
    subprocess.run(["node", "-e", js, str(tmp), str(out), *jobs], check=True)

if __name__ == "__main__": make_prints(sys.argv[1] if len(sys.argv) > 1 else ".")
