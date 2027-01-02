"""compare-jobs.html: two of the jobs in the career library side by side. Everything comes from careers.py, job_ai.txt and job_similar.txt.
js/compare-jobs.js draws it. compare-jobs.html#plumber+electrician opens two jobs. Nothing picked is sent, saved or counted.
"""
import html, json
import careers
e = html.escape
PAIRS = [("electrician+electrical-engineer", "Electrician or electrical engineer?"), ("registered-nurse+pediatrician", "Nurse or pediatrician?"),
         ("high-school-teacher+school-counselor", "Teacher or counselor?"), ("writer+podcast-producer", "Writer or podcaster?")]

def data():
    out = {}
    for c in careers.CAREERS:
        f = careers.facts(c)
        row = careers.AI[c["slug"]][0]
        pay = f'{careers.money(f["pay"])} {"an hour" if careers.hourly(f) else "a year"}' if f else ""
        out[c["slug"]] = dict(n=c["name"], what=c["what"], day=c["day"], pay=pay, low=careers.money(f["low"]) if f else "", high=careers.money(f["high"]) if f else "",
            school=careers.schooling(c), tag=careers.SCHOOL[c["school"]], ways=[a for a, _ in c["paths"]], out=careers.GROWTH[f["growth"]] if f else "", open=f["openings"] if f else "",
            years=f["years"].replace("-", " to ") if f else "", q=row[1], a=f"{row[2]}. {row[5]}", try_=c["try_"], near=[k for k, _ in careers.SIMILAR[c["slug"]]])
    return out

def page(hero):
    names = sorted(((c["name"], c["slug"]) for c in careers.CAREERS), key=lambda x: x[0].lower())
    opts = "".join(f'<option value="{s}">{e(n)}</option>' for n, s in names)
    pairs = "".join(f'<button type="button" class="btn" data-pair="{k}">{v}</button>' for k, v in PAIRS)
    blob = json.dumps(data(), ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    y = careers.facts(careers.CAREERS[0])["pay_year"]
    return f'''<main id="main" class="v">
{hero("For students", "Compare two jobs", "Pick any two. See what you\u2019d do, what it pays, how people get in and what AI is changing.", "scales")}
<section class="wide" aria-labelledby="pick"><h2 id="pick">Which two?</h2>
  <div id="cj" hidden><div class="cj-s"><p><label for="cj-1">First job</label><select id="cj-1" autocomplete="off">{opts}</select></p><p><label for="cj-2">Second job</label><select id="cj-2" autocomplete="off">{opts}</select></p></div>
  <div class="cj-p"><button type="button" class="btn ink" id="cj-r">Surprise me</button>{pairs}</div><p class="sr-only" role="status" id="cj-say"></p></div>
  <div id="cj-o"><p>See every job in the <a href="careers.html">career library</a>.</p></div>
</section>
<section class="wide tint" aria-labelledby="ask"><h2 id="ask">Before you decide</h2><ul class="v-list"><li>Which list of daily tasks would you rather do on an ordinary Tuesday?</li><li>Which way in could you start this year?</li><li>What would you ask someone who does each one? <a href="email-someone.html">Write to them</a>.</li></ul>
<p class="fine">Typical pay means half earn more and half earn less. Pay is for {y}, United States. Source: U.S. Bureau of Labor Statistics, shown on O*NET OnLine and My Next Move by the U.S. Department of Labor, Employment and Training Administration (<a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>). We shortened the wording. Nothing you pick here is sent or saved.</p>
<p class="v-print"><a href="majors/compare.html">Compare two college majors</a></p></section>
</div><script type="application/json" id="cj-d">{blob}</script></main>'''
