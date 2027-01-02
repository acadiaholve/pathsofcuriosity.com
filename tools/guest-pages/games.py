"""The games page (games.html): every job game in one place, dealt one at a time, and a way into the majors games.

The job games themselves are in job_games.py and js/job-games.js. The page only shuffles them.
"""
import html, json
import careers, majors, path_game
from guest_quotes import said
from job_games import GAMES
from game_notes import note
e = html.escape
SHORT = {"health": "Health", "law": "Law", "people": "People and money", "science": "Science", "trades": "Hands-on", "arts": "Arts"}

# Teach the feed: made-up posts, three or four for each topic
FEED = {
    "Animals": ["Dog meets snow for the first time", "Octopus opens a jar from inside", "Why cats knock things over", "A crow that remembers faces"],
    "Space": ["What a black hole sounds like", "What astronauts eat", "A storm bigger than Earth", "Footprints still on the Moon"],
    "Sports": ["The longest shot of the season", "How goalies guess where you\u2019ll kick", "One trick to run faster", "The race that ended in a tie"],
    "Food": ["Noodles in four minutes", "The world\u2019s hottest pepper", "Bread, start to finish", "Can you fry ice cream?"],
    "Music": ["One song, ten instruments", "How a beat gets made", "Singer forgets the words", "A guitar made from a shovel"],
    "Building": ["Tiny house, built in a day", "Fixing a 100-year-old clock", "A robot from old toys", "The tallest block tower yet"],
}
_blob = lambda x: json.dumps(x, ensure_ascii=False).replace("</", "<\\/")

def body(gs):
    deck = [dict(name=c["name"], href=careers.href(c), field=c["field"], q=GAMES[c["slug"]][1], kind=GAMES[c["slug"]][0], data=GAMES[c["slug"]][2], **note("job", c["slug"])) for c in careers.CAREERS]
    blob = _blob(deck)
    fields = "".join(f'<button class="jg-pick" type="button" data-field="{k}" aria-pressed="false">{t}</button>' for k, t in SHORT.items())
    n = len(majors.all_majors())
    links = json.dumps([majors.href(m) for m in majors.all_majors()])
    return f'''<main id="main" class="games">
<div class="hero"><div class="wrap">
  <h1>Play a game</h1>
  <p class="lede">Each one takes a minute or two. Nothing you do here is saved or sent.</p>
  <noscript><p class="lede">The games need JavaScript.</p></noscript>
  <div class="btns"><a class="btn" href="#jobs">Try a job</a><a class="btn" href="#feed">Teach the feed</a><a class="btn" href="#paths">Where did their path lead?</a><a class="btn" href="#majors">Try a major</a></div>
</div></div>
<section class="g-band" id="jobs" aria-labelledby="g-jobs"><div class="wrap">
  <h2 id="g-jobs">Try a job</h2>
  <p>{len(deck)} jobs, one small part of each.</p>
  <div class="g-picks" role="group" aria-label="Kind of job" hidden><button class="jg-pick" type="button" data-field="all" aria-pressed="true">Surprise me</button>{fields}</div>
  <div class="jg" id="job-game" role="group" aria-labelledby="jg-h" hidden>
    <h3 id="jg-h" tabindex="-1"></h3><p class="jg-q"></p><p class="jg-how"></p><div class="jg-area"></div><p class="jg-out" role="status"></p><p class="jg-why"><b>On the job</b> <span></span></p>
    <div class="jg-row jg-next"><button type="button" class="jg-b f" id="jg-deal">Try another job</button><a id="jg-more" href="careers.html"></a></div>
    <script type="application/json" id="job-game-data">{blob}</script></div>
  <p><a href="careers.html">See all {len(deck)} jobs</a></p>
  {said("daniel-whiteson", "how do you know you don\u2019t want something until you try it?", "[Dr. Daniel Whiteson], physicist")}
</div></section>
<section class="g-band" id="feed" aria-labelledby="g-feed"><div class="wrap">
  <h2 id="g-feed">Teach the feed</h2>
  <p>Tap the post you\u2019d open, six times, and watch it learn. Then see if it can guess your next four taps. The posts are made up.</p>
  <div class="jg" id="feed-game" role="group" aria-labelledby="g-feed" hidden></div>
  <p class="g-why"><b>Why it matters</b> Engineers write the rules a feed learns by. Real ones also count things like how long you stay. Once you know the rules, you can see why a post is in front of you.</p>
  <script type="application/json" id="feed-data">{_blob({k: p for k, p in FEED.items()})}</script>
</div></section>
<section class="g-band" id="paths" aria-labelledby="g-paths"><div class="wrap">
  <h2 id="g-paths">Where did their path lead?</h2>
  <p>Read a clue and guess the job, or ask for the next clue. Each clue is a real turn from a guest\u2019s life.</p>
  <div class="jg" id="path-game" role="group" aria-labelledby="g-paths" hidden></div>
  <p class="g-why"><b>Why it matters</b> A first major or job is a start, and you can turn later. As you play, look for the turn that changed what they did next.</p>
  <script type="application/json" id="path-data">{_blob(path_game.people(gs))}</script>
</div></section>
<section class="g-band" id="majors" aria-labelledby="g-majors"><div class="wrap">
  <h2 id="g-majors">Try a college major</h2>
  <p>Guess who does the job: a person, AI or both. Then play that major\u2019s game.</p>
  <div class="g-go"><a class="g-btn" id="g-major" href="majors.html" data-links="{e(links)}">Surprise me</a><a href="majors.html">See all {n} majors</a></div>
</div></section>
</main>'''
