"""The games page (games.html): every job game in one place, dealt one at a time, and a way into the majors games.

The job games themselves are in job_games.py and js/job-games.js. The page only shuffles them.
"""
import html, json
import careers, majors
from job_games import GAMES
e = html.escape
SHORT = {"health": "Health", "law": "Law", "people": "People and money", "science": "Science", "trades": "Hands-on", "arts": "Arts"}

def body():
    deck = [dict(name=c["name"], href=careers.href(c), field=c["field"], q=GAMES[c["slug"]][1], kind=GAMES[c["slug"]][0], data=GAMES[c["slug"]][2]) for c in careers.CAREERS]
    blob = json.dumps(deck, ensure_ascii=False).replace("</", "<\\/")
    fields = "".join(f'<button class="jg-pick" type="button" data-field="{k}" aria-pressed="false">{t}</button>' for k, t in SHORT.items())
    n = len(majors.all_majors())
    links = json.dumps([majors.href(m) for m in majors.all_majors()])
    return f'''<main id="main" class="games">
<div class="hero"><div class="wrap">
  <h1>Play a game</h1>
  <p class="lede">Each one takes about a minute. Nothing you do here is saved or sent.</p>
</div></div>
<section class="g-band" id="jobs" aria-labelledby="g-jobs" data-c="health"><div class="wrap">
  <h2 id="g-jobs">Try a job</h2>
  <p>{len(deck)} jobs, one small part of each.</p>
  <div class="g-picks" role="group" aria-label="Kind of job" hidden><button class="jg-pick" type="button" data-field="all" aria-pressed="true">Surprise me</button>{fields}</div>
  <div class="jg" id="job-game" role="group" aria-labelledby="jg-h" hidden>
    <h3 id="jg-h" tabindex="-1"></h3><p class="jg-q"></p><div class="jg-area"></div><p class="jg-out" role="status"></p>
    <div class="jg-row jg-next"><button type="button" class="jg-b f" id="jg-deal">Try another job</button><a id="jg-more" href="careers.html"></a></div>
    <script type="application/json" id="job-game-data">{blob}</script></div>
  <p><a href="careers.html">See all {len(deck)} jobs</a></p>
</div></section>
<section class="g-band" id="majors" aria-labelledby="g-majors" data-c="majors"><div class="wrap">
  <h2 id="g-majors">Try a college major</h2>
  <p>Guess who does the job: a person, AI or both. Then play that major\u2019s game.</p>
  <div class="g-go"><a class="g-btn" id="g-major" href="majors.html" data-links="{e(links)}">Surprise me</a><a href="majors.html">See all {n} majors</a></div>
</div></section>
</main>'''
