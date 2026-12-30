"""One short page for each kind of visitor. Words for the pages and their one-page printouts live here.

PAGES: file name -> title, description, body, and the scripts it needs. build_site.py writes them.
Printouts: python3 tools/guest-pages/visitor_pages.py .   makes teach/visitors/*.pdf (black on white, one page each),
then run tools/a11y/fix_pdf_tags.py on them.
Guest quotes must match the transcript word for word: said() stops the build if one doesn't.
"""
import html, pathlib, re, subprocess, sys, tempfile
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
e = html.escape
PDF = "teach/visitors/"

def said(slug, quote, who, href="guests/"):
    text = next((HERE / "transcripts").glob(f"q*-{slug}.txt")).read_text(encoding="utf-8")
    flat = lambda s: s.replace("\u2019", "'").replace("\u201c", '"').replace("\u201d", '"')
    if flat(quote) not in flat(text): sys.exit(f"visitor_pages.py: not word for word in {slug}'s transcript: {quote}")
    return f'<blockquote><p>\u201c{"\u2026" if quote[0].islower() else ""}{e(quote, quote=False)}\u201d</p></blockquote>\n  <p>{who.replace("[", f"""<a href="{href}{slug}.html">""").replace("]", "</a>")}</p>'

def hero(eyebrow, h1, lede, nav=()):
    links = "".join(f'<a class="btn" href="#{i}">{e(t)}</a>' for i, t in nav)
    return f'''<div class="hero"><div class="wrap">
  <p class="eyebrow">{eyebrow}</p>
  <h1>{h1}</h1>
  <p class="lede">{lede}</p>
  {f'<nav class="qnav" aria-label="On this page">{links}</nav>' if nav else ""}
</div></div>'''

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
WHO = [("Someone nearby", "A vet, a builder, a city planner. Look for a work email on their website."),
       ("Someone you read about", "A name in a news story, or the author of a book you liked."),
       ("Someone who was in your shoes", "Ask your counselor if a former student does the job now.")]

def email_page():
    swaps = "".join(f'<li><span class="no"><span class="k">Instead of</span><span>{e(a)}</span></span><span class="yes"><span class="k">Ask</span><span>{e(b)}</span></span></li>' for a, b in SWAPS)
    f = lambda i, label, eg, auto="off": f'<label class="v-f" for="v-{i}">{label}</label><input type="text" id="v-{i}" placeholder="{e(eg)}" autocomplete="{auto}" maxlength="160"/>'
    m = lambda i, eg: f'<mark data-f="{i}">{e(eg)}</mark>'
    return f'''<main id="main" class="v">
{hero("For students", "Email someone whose job you like", "A few sentences can get you a real answer. Write yours here.")}
<section class="v-band" aria-labelledby="write"><div class="wrap">
  <h2 id="write">Write your email</h2>
  <p>Nothing you type is sent, saved or counted. You copy it and send it yourself.</p>
  <div class="v-mail plain" id="v-mail">
    <form id="v-form" hidden>
      {f("to", "Who is it to?", "Dr. Rivera")}
      {f("field", "What do they work on?", "coral reefs")}
      {f("found", "How did you find them?", "your talk at our library")}
      {f("q", "Your one question", SWAPS[0][1])}
      <button type="button" class="v-idea" id="v-idea">Give me a question</button>
      {f("me", "Your first name", "Sam")}
      <fieldset><legend>What are you asking for?</legend>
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
      <div class="v-copy" id="v-copyrow" hidden><button type="button" class="btn dark" id="v-copy">Copy my email</button><p id="v-said" role="status"></p></div>
    </div>
  </div>
</div></section>
<section class="v-band sun" aria-labelledby="ask"><div class="wrap">
  <h2 id="ask">Ask one thing they can answer fast</h2>
  <ul class="v-swap">{swaps}</ul>
</div></section>
<section aria-labelledby="safe"><div class="wrap">
  <h2 id="safe">Stay safe</h2>
  <ul class="v-list">{"".join(f"<li>{s}</li>" for s in SAFE)}</ul>
</div></section>
<section class="v-band leaf" aria-labelledby="who"><div class="wrap">
  <h2 id="who">Who could you write to?</h2>
  <ul class="v-cols">{"".join(f"<li><h3>{e(t)}</h3><p>{e(d)}</p></li>" for t, d in WHO)}</ul>
  <p style="margin-top:18px">Is it for one of our guests? <a href="index.html#ask">Send us the question</a>, and we may ask it in an interview.</p>
  {said("aaron-klein", "People will respond. You reached out to me, and I didn\u2019t know you.", "[Aaron Klein], economist, on saying yes to our interview")}
</div></section>
<section class="v-band rose" aria-labelledby="next"><div class="wrap">
  <h2 id="next">Then what?</h2>
  <ul class="v-cols">
    <li><h3>They answer</h3><p>Say thank you within a day. Tell them one thing you\u2019ll do because of it.</p></li>
    <li><h3>A week goes by</h3><p>Send one short, friendly reminder. Then leave it.</p></li>
    <li><h3>Still nothing</h3><p>It happens to everyone. Write to someone else.</p></li>
  </ul>
  {said("gabriel-wardi", "don\u2019t get discouraged if you reach out to someone you really want to work with and they don\u2019t respond.", "[Dr. Gabriel Wardi], emergency doctor")}
  <p class="v-print"><a href="{PDF}Email_Someone_low-ink.pdf" data-track="Email Someone|view">Print a fill-in copy (PDF)</a></p>
</div></section>
</main>'''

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

PAGES = {
 "email-someone.html": dict(name="Email someone", title="How to email someone whose job you like \u00b7 Paths of Curiosity",
    desc="Write a short email to someone whose job you like: fill in five blanks, ask one good question, stay safe, and know what to do if nobody answers.",
    body=email_page, js=("email-helper",), nav="start",
    card=("email-someone", "For students", "Email Someone Whose Job You Like", "Fill in five blanks and ask one good question", "mail"),
    search=("Email someone whose job you like", "Fill in five blanks and copy your email.", "write letter contact professional mentor network informational interview reach out shadow volunteer")),
}
PRINTS = {"Email_Someone_low-ink.pdf": ("Email someone whose job you like", "email-someone.html", email_print)}

PRINT_CSS = """@page{size:letter;margin:.6in .75in .55in}*{box-sizing:border-box;margin:0;padding:0}
body{font:12pt/1.38 'DM Sans',Arial,sans-serif;color:#000}
h1{font:900 23pt/1.1 'Playfair Display',Georgia,serif}h2{font:700 14.5pt/1.2 'Playfair Display',Georgia,serif;margin:8pt 0 2pt}h3{font-size:12pt}
.sub{margin:3pt 0 8pt}ul,ol{padding-left:16pt}li{margin-top:2pt}p+p{margin-top:5pt}a{color:#000}
.letter{border:1.2pt solid #000;border-radius:4pt;padding:10pt 14pt}.letter p+p{margin-top:5pt}
.ln{display:inline-block;width:3.6in;border-bottom:1pt solid #000;height:14pt;vertical-align:baseline}.ln.full{width:100%}
table{width:100%;border-collapse:collapse}th,td{text-align:left;vertical-align:top;padding:2.5pt 8pt 2.5pt 0;border-bottom:.75pt solid #777}
.foot{display:flex;gap:10pt;align-items:center;margin-top:7pt;padding-top:5pt;border-top:1pt solid #000;font-size:9pt;break-inside:avoid}.foot svg{width:.62in;height:.62in;flex:none}
.new{break-before:page}"""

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
