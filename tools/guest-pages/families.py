"""The page for parents and families (families.html)."""
import html
from guest_quotes import said
from teach_this import MINUTES
from listening_notes import BEFORE
e = html.escape

QUESTIONS = ["What part of that job sounded fun, and what part sounded hard?",
             "What did AI do in that job, and what still needed a person?",
             "How did the guest get there? What would you have done at that turn?"]

PLANS = [("pre-med", "Pre-med"), ("pre-law", "Pre-law"), ("business", "Business"), ("engineering", "Engineering"), ("undecided", "Undecided")]

def body(series, gs, guest_href, first):
    by = {(g["q"], g["ep"]): g for g in gs}
    ask = "".join(f"<li>{e(q)}</li>" for q in QUESTIONS)
    notes = "".join(f'<dt><a href="{guest_href(by[k])}">{e(by[k]["name"])}</a></dt><dd>{e(t)}</dd>' for k, t in BEFORE.items())
    lengths = [m for (q, ep), m in MINUTES.items() if ep <= 6]
    return f'''<main id="main">
<div class="hero"><div class="wrap">
  <p class="eyebrow">For parents and families</p>
  <h1>Listen together</h1>
  <p class="lede">Students ask people how AI is changing their jobs. It\u2019s free, and you don\u2019t need to know anything about AI.</p>
  <nav class="qnav" aria-label="On this page"><a class="btn" href="#first">First episode</a><a class="btn" href="#talk">Questions to ask</a><a class="btn" href="#know">Good to know</a><a class="btn" href="#plans">Pre-med and pre-law</a><a class="btn" href="#before">Before you listen</a></nav>
</div></div>
<section aria-labelledby="first"><div class="wrap">
  <h2 id="first">Pick a first episode</h2>
  <p>Try one that fits your student. The guests change each time you visit.</p>
  <div class="ways" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,360px),1fr))">{first}</div>
  <div class="btns"><a class="btn gold" href="episodes.html">See all episodes</a><a class="btn" href="start-here.html#quiz">Take a five-minute quiz first</a></div>
</div></section>
<section class="band alt" aria-labelledby="talk"><div class="wrap">
  <h2 id="talk">Three questions for the car or the dinner table</h2>
  <ol class="talk">{ask}</ol>
  {said("kentaro-toyama", "your attention is your time, and your time is your life.", "[Dr. Kentaro Toyama], who studies technology and communities")}
  <p class="alt-plan"><strong>Want more?</strong> Here are <a href="talk-at-home.html">12 questions to ask at home</a>, and they print as cards.</p>
  <p class="alt-plan"><strong>Thinking about cost?</strong> Start with <a href="paying.html">paying for college or training</a>, or see <a href="other-ways.html">paths besides four years of college</a>.</p>
  <p class="alt-plan"><strong>Want to go further?</strong> Look up a job in the <a href="careers.html">career library</a>. It has official pay figures and <a href="careers.html#no-degree">jobs that don\u2019t need a four-year degree</a>.</p>
</div></section>
<section aria-labelledby="know"><div class="wrap">
  <h2 id="know">Good to know</h2>
  <dl class="know-list">
    <dt>Cost</dt><dd>Everything is free, with no account to make. We don\u2019t have ads or sponsors, but YouTube and podcast apps may show their own.</dd>
    <dt>Length</dt><dd>Interviews run from {min(lengths)} to {max(lengths)} minutes. Each one also has a <a href="clip-guide.html">short clip</a> and a <a href="transcripts.html">transcript</a>.</dd>
    <dt>Privacy</dt><dd>Your student never has to give us a name or email, and the site sets no cookies. See our <a href="privacy.html">privacy page</a>.</dd>
    <dt>Age</dt><dd>High school and early college. Younger listeners may like it with an adult.</dd>
    <dt>Who makes it</dt><dd>Two sisters, Acadia and Alora Holve. <a href="about.html">Meet them</a>.</dd>
  </dl>
</div></section>
<section aria-labelledby="plans"><div class="wrap">
  <h2 id="plans">\u201cMy student wants to go pre-med\u201d</h2>
  <p>Pre-med and pre-law are plans, and students add them to a major. See which majors fit, which classes to plan for and what to ask each college.</p>
  <div class="btns">{"".join(f'<a class="btn" href="majors/{i}.html">{n}</a>' for i, n in PLANS)}<a class="btn" href="majors.html#plans">All of them</a></div>
</div></section>
<section class="band alt" aria-labelledby="before"><div class="wrap">
  <h2 id="before">Before you listen</h2>
  <p>Most episodes stick to work, school and science. These also cover heavier subjects or share strong opinions, which are the guests\u2019 own.</p>
  <dl class="know-list wide">{notes}</dl>
</div></section>
<section aria-labelledby="ask"><div class="wrap">
  <h2 id="ask">Ask us anything</h2>
  <p>Your student can <a href="index.html#ask">send us a question</a> for a future interview, without a name or email. If they are under 13, please send it for them. You can also <a href="index.html#contact">write to us</a>.</p>
</div></section>
</main>'''
