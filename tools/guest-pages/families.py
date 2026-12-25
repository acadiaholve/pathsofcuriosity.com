"""The page for parents and families (families.html)."""
import html
from teach_this import MINUTES
from listening_notes import BEFORE
e = html.escape

# First episodes to try, by what the student is into
FIRST = [((1, 6), "Likes gadgets, sports or health", "What your earbuds could one day tell your doctor."),
         ((3, 6), "Is thinking about college", "The AI says skip your dream school. Should you listen?"),
         ((4, 2), "Loves space or science", "Where the iron in your blood came from.")]

QUESTIONS = ["What part of that job sounded fun, and what part sounded hard?",
             "What did AI do in that job, and what still needed a person?",
             "How did the guest end up there? What would you have done at that turn?"]

def body(series, gs, guest_href):
    by = {(g["q"], g["ep"]): g for g in gs}
    first = "".join(f'<div><h3>{e(who)}</h3><p>{e(about)} <a href="{guest_href(by[k])}">{e(by[k]["name"])}</a>, {MINUTES[k]} minutes.</p></div>' for k, who, about in FIRST)
    ask = "".join(f"<li>{e(q)}</li>" for q in QUESTIONS)
    notes = "".join(f'<dt><a href="{guest_href(by[k])}">{e(by[k]["name"])}</a></dt><dd>{e(t)}</dd>' for k, t in BEFORE.items())
    lengths = [m for (q, ep), m in MINUTES.items() if ep <= 6]
    return f'''<main id="main">
<div class="hero"><div class="wrap">
  <p class="eyebrow">For parents and families</p>
  <h1>Listen together</h1>
  <p class="lede">A free podcast where students ask people how AI is changing their jobs, and how they found their way there. You don\u2019t need to know anything about AI to enjoy it with your student.</p>
  <nav class="qnav" aria-label="On this page"><a class="btn" href="#first">First episode</a><a class="btn" href="#talk">Questions to ask</a><a class="btn" href="#know">Good to know</a><a class="btn" href="#before">Before you listen</a></nav>
</div></div>
<section aria-labelledby="first"><div class="wrap">
  <h2 id="first">Pick a first episode</h2>
  <p>You can listen in any order. Try one that fits your student.</p>
  <div class="ways">{first}</div>
  <div class="btns"><a class="btn gold" href="episodes.html">See all episodes</a><a class="btn" href="start-here.html#quiz">Take a five-minute quiz first</a></div>
</div></section>
<section class="band alt" aria-labelledby="talk"><div class="wrap">
  <h2 id="talk">Three questions for the car or the dinner table</h2>
  <ol class="talk">{ask}</ol>
  <p class="alt-plan"><strong>Want to go further?</strong> Read the guest\u2019s Path Finder together. It shows the turns from college to today, including the detours. Then look up a job in the <a href="careers.html">career library</a>. It has official pay figures, the ways in and <a href="careers.html#no-degree">jobs that don\u2019t need a four-year degree</a>.</p>
</div></section>
<section aria-labelledby="know"><div class="wrap">
  <h2 id="know">Good to know</h2>
  <dl class="know-list">
    <dt>Cost</dt><dd>Everything is free. There is nothing to buy and no account to make.</dd>
    <dt>Length</dt><dd>Interviews run from {min(lengths)} to {max(lengths)} minutes. Each one also has a <a href="clip-guide.html">short clip</a> and a <a href="transcripts.html">transcript</a>.</dd>
    <dt>Ads</dt><dd>We don\u2019t have ads or sponsors. YouTube and podcast apps may show their own.</dd>
    <dt>Privacy</dt><dd>Students can use every episode and handout without giving us a name or email. The site sets no cookies. Our <a href="privacy.html">privacy page</a> explains the rest.</dd>
    <dt>Age</dt><dd>We make it for high school and early college students. Younger listeners may like it with an adult.</dd>
    <dt>Who makes it</dt><dd>Two sisters, Acadia and Alora Holve. <a href="about.html">Read our story</a>.</dd>
  </dl>
</div></section>
<section class="band alt" aria-labelledby="before"><div class="wrap">
  <h2 id="before">Before you listen</h2>
  <p>Most episodes stick to work, school and science. In these, guests also talk about heavier subjects or share strong opinions. The opinions are the guests\u2019 own.</p>
  <dl class="know-list wide">{notes}</dl>
</div></section>
<section aria-labelledby="ask"><div class="wrap">
  <h2 id="ask">Ask us anything</h2>
  <p>Your student can <a href="index.html#ask">send a question for a guest</a> without a name or email. If they are under 13, please send it for them. You can also <a href="index.html#contact">write to us</a>.</p>
</div></section>
</main>'''
