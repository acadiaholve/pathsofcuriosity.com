"""Two pages for students and families: other-ways.html (paths that aren't four years of college) and paying.html (paying for college or training).

EVERY FIGURE HERE GOES OUT OF DATE. The monthly check opens each link in SOURCES, compares it with the words below and moves CHECKED.
What changes when: Pell amount (January to spring), FAFSA (new form each fall), loan interest (each July), GI Bill (each August 1),
College Board prices (each fall). Never estimate: read the number at its source.
Listed in visitor_pages.py. Printouts: python3 tools/guest-pages/visitor_pages.py .
"""
import html, re
import careers
e = html.escape
CHECKED = "January 2, 2027"
strip = lambda s: re.sub(r"<[^>]+>", "", s)
L = lambda url, t: f'<a href="{url}">{t}</a>'
TAX = "We aren\u2019t financial advisors, and rules change. If this page and an official page disagree, trust the official one."

# ---------- shared sources ----------
BOARD = "https://research.collegeboard.org/trends/college-pricing/highlights"
SCORE = "https://collegescorecard.ed.gov/"
FINDER = "https://www.apprenticeship.gov/apprenticeship-job-finder"
FAFSA = "https://studentaid.gov/h/apply-for-aid/fafsa"
WPELL = "https://www.ed.gov/about/news/press-release/us-department-of-education-issues-final-rule-create-new-workforce-pell-grant-program"

def jobs(*slugs):
    for s in slugs: assert s in careers.BY, s
    return '<ul class="mj-chips">' + "".join(f'<li><a href="careers/{s}.html">{e(careers.BY[s]["name"])}</a></li>' for s in slugs) + "</ul>"

LIVING = "<strong>These prices don\u2019t include housing, food and other living costs, which can really add up.</strong>"

# name, one line, how it works, cost, questions to ask, jobs (slugs), a line under the jobs, where to look
WAYS = [
 ("Apprenticeship", "A job that trains you. You\u2019re paid from the first day.",
  "You work with someone experienced and take classes alongside. Your pay goes up as you learn, and you finish with a credential other employers accept. Electricians and plumbers usually take four to five years.",
  "You earn while you train. Ask whether you\u2019d need to buy tools or books.",
  ["Is it a Registered Apprenticeship?", "What\u2019s the pay now, and after each year?", "Who pays for classes and tools?", "How many people finish?"],
  ("electrician", "plumber", "machinist", "farm-equipment-mechanic"), "",
  [(FINDER, "Find an apprenticeship"), ("https://www.apprenticeship.gov/educators/youth-apprenticeship", "Programs for ages 16 to 24")]),
 ("Community college", "Two years close to home, for a job or as the first half of a longer degree.",
  "An associate\u2019s degree takes about two years of full-time study. Some lead straight to a job. Others let you move to a four-year college and finish there.",
  "Tuition and fees average $4,210 a year, compared with $12,290 at a public four-year college in your state (2026 to 2027). On average, grants cover tuition and fees for first-time, full-time community college students. " + LIVING,
  ["Which of my credits will count where I want to go next?", "Is there a written transfer agreement?", "How many students in this program get a job or move on?"],
  ("registered-nurse", "medical-scribe", "project-manager"), "Nurses can start with a two-year nursing degree and a license.",
  [(SCORE, "Compare colleges"), (BOARD, "Where the prices come from")]),
 ("Certificate", "Weeks or months of training for one kind of job.",
  "Community colleges, trade schools and some employers run them. Some jobs also need a license or an exam afterward, so check both.",
  "It varies a lot, so ask for the full price, with books, tools and exam fees. Since July 2026, federal Pell Grants can help pay for some approved programs that take 8 to 14 weeks.",
  ["Do local employers ask for this one?", "Does it include the exam or license I\u2019ll need?", "What share of students finish and get hired?", "Can I use a Pell Grant here?"],
  ("medical-scribe", "farm-equipment-mechanic", "machinist"), "",
  [("https://www.careeronestop.org/Toolkit/Training/find-certifications.aspx", "Look up a certification"), (WPELL, "Pell Grants for short programs")]),
 ("Military", "A paid job with training, housing and money for school. It\u2019s also a legal commitment.",
  "Most people sign up for about four years of active duty, as part of a commitment that usually adds up to eight years. Everyone who enlists takes a test called the ASVAB, which helps decide the jobs open to you. You can join at 18, or at 17 with a parent\u2019s consent.",
  "You\u2019re paid. After 36 months of active duty, the GI Bill can cover full in-state tuition and fees at a public college, or help pay for training. Money for housing is separate.",
  ["Is the job I want written in my contract?", "How many years in total, active and reserve?", "Where could I be sent, and for how long?", "Which training counts toward a license outside the military?", "Can I take the contract home and read it with someone I trust?"],
  ("farm-equipment-mechanic", "electrician", "registered-nurse"), "The military trains people for work like this, though the job titles differ.",
  [("https://www.bls.gov/ooh/military/military-careers.htm", "Military jobs, from the Labor Department"), ("https://www.usa.gov/join-military", "Who can join"), ("https://www.va.gov/education/", "GI Bill benefits")]),
]
STARTERS = ("cartoonist", "musician", "podcast-producer", "community-organizer", "farmer", "rideshare-driver")
WAY_SOURCES = [(BOARD, "College Board, 2026 to 2027 prices"), ("https://www.apprenticeship.gov/sites/default/files/Apprenticeship101-20260501.pdf", "Apprenticeship basics, U.S. Department of Labor"),
 ("https://www.bls.gov/ooh/construction-and-extraction/electricians.htm", "Electricians, Bureau of Labor Statistics"), ("https://www.bls.gov/ooh/military/military-careers.htm", "Military careers, Bureau of Labor Statistics"),
 ("https://www.goarmy.com/army-life/intro-to-army-life/time-commitment.html", "Length of service, U.S. Army"), ("https://www.va.gov/education/benefit-rates/post-9-11-gi-bill-rates/", "GI Bill rates, Veterans Affairs"),
 (WPELL, "Short-program Pell Grants, U.S. Department of Education"), ("https://pnpi.org/wp-content/uploads/2026/05/PNPI-Transfer-Students-Factsheet-May26.pdf", "Transfer facts, Postsecondary National Policy Institute")]

src = lambda rows: "".join(f"<li>{L(u, e(t))}</li>" for u, t in rows)
checked = f'<p class="v-note">Checked {CHECKED}. We check this page every month. US only.</p>'

def ways_page(hero, pdf_link):
    cards = ""
    for i, (name, line, how, cost, ask, js, note, look) in enumerate(WAYS):
        cards += f'''<section aria-labelledby="w-{i}"><h2 id="w-{i}">{name}</h2><p><strong>{line}</strong></p>
<dl class="v-dl"><dt>How it works</dt><dd>{how}</dd><dt>What it costs</dt><dd>{cost}</dd><dt>Ask before you say yes</dt><dd><ul class="v-list">{"".join(f"<li>{q}</li>" for q in ask)}</ul></dd>
<dt>Jobs to look at</dt><dd>{note and f"<p>{note}</p>"}{jobs(*js)}</dd></dl><p class="v-links">{" ".join(L(u, t) for u, t in look)}</p></section>'''
    return f'''<main id="main" class="v mint">
{hero("For students", "More ways in than four years of college", "Four paths, what each one costs, and what to ask before you choose.", "ways")}
{cards}
<section aria-labelledby="try"><h2 id="try">Jobs you can start by doing</h2>
  <p>No certificate decides who gets to begin these. What you\u2019ve made or done is what people look at.</p>{jobs(*STARTERS)}
  <p class="v-print">All {sum(c["school"] == "none" for c in careers.CAREERS)} jobs you can start <a href="careers.html#no-degree">without a four-year degree</a>.</p></section>
<section aria-labelledby="switch"><h2 id="switch">You can change paths later</h2>
  <p>Credits, paid work and training can all count toward what comes next. About one in three community college students moves on to a four-year college within six years.</p>
  <p>Before you start, ask what will transfer, and get the answer in writing.</p>
  <p class="v-print"><a href="paying.html">How to pay for college or training</a></p></section>
<section class="wide" aria-labelledby="more"><h2 id="more">Print it, or check our facts</h2>{pdf_link("More_Ways_In_low-ink.pdf", "Print the one-page version (PDF)")}
  <details class="v-src"><summary>Sources</summary><ul class="v-list">{src(WAY_SOURCES)}</ul></details>{checked}</section>
</div></main>'''

def ways_print():
    rows = "".join(f"<tr><td><strong>{n}</strong><br/>{line}</td><td>{cost}</td><td>{'<br/>'.join(ask)}</td></tr>" for n, line, how, cost, ask, *_ in WAYS)
    return f'''<h1>More ways in than four years of college</h1><p class="sub">Four paths, what each one costs, and what to ask before you choose.</p>
<table style="font-size:10.5pt"><thead><tr><th style="width:1.75in">Path</th><th style="width:2.35in">What it costs</th><th>Ask before you say yes</th></tr></thead><tbody>{rows}</tbody></table>
<h2>Where to look</h2><p>Apprenticeships: apprenticeship.gov. Colleges and certificates: collegescorecard.ed.gov. Military: usa.gov/join-military. Pay and outlook for any job: mynextmove.org.</p>
<h2>One I\u2019ll look up this week</h2><span class="ln full"></span><p class="sub" style="font-size:9pt">US only. Checked {CHECKED}. Sources are on the web page.</p>'''

# ---------- paying.html ----------
ORDER = [("1", "Money you don\u2019t pay back", "<strong>Grants and scholarships.</strong> The Pell Grant, for students whose families need help paying, goes up to $7,395 a year (2026 to 2027). States, colleges and local groups have their own."),
 ("2", "Money you earn", "<strong>Work-study</strong> is a part-time job for students who need help paying. Not every college has it, and the money can run out. In an <a href=\"other-ways.html\">apprenticeship</a>, the training itself is paid."),
 ("3", "Federal student loans", "You pay these back with interest: 6.52% for loans made from July 2026 to June 2027. Most first-year students can borrow up to $5,500 if they\u2019re full-time. Payments can be tied to what you earn."),
 ("4", "Private loans, last", "Banks set the terms. Rates can go up over time, and there\u2019s usually less help if you can\u2019t pay.")]
STICKER = [("Community college", "$4,210", "Covered by grants, on average"), ("Public college, in your state", "$12,290", "About $1,920"), ("Private college (nonprofit)", "$46,350", "About $17,280")]
STEPS = [("Make a StudentAid.gov account", "You need one, and so does each parent whose information goes on the form. Do it before you start the form."),
 ("Fill in the FAFSA", "It\u2019s the free form behind federal aid, and many states and colleges use it too. Some ask for another form as well. Starting college between summer 2027 and spring 2028? Use the 2027\u201328 form, which is open now."),
 ("Check three dates", "The last day for the 2027\u201328 form is June 30, 2028, but many states and colleges stop much earlier, and some money runs out. Write down the date for your state and for each college."),
 ("Compare the offers", "Take the full cost for a year, with housing, food, books and travel, then subtract only grants and scholarships. What\u2019s left is what you\u2019d pay, earn or borrow."),
 ("Ask them to look again", "If your family\u2019s money has changed since the tax year on the form, tell the college\u2019s financial aid office. They can review your case.")]
TRAIN = ["<strong>Short programs.</strong> Since July 2026, Pell Grants can help pay for some approved job training that takes 8 to 14 weeks. Ask the school if its program is approved.",
 "<strong>Free community college.</strong> More than 20 states have some kind of tuition-free program. Rules differ, and tuition isn\u2019t housing or food. Search your state\u2019s name and \u201ccollege promise.\u201d",
 "<strong>Apprenticeships.</strong> You\u2019re paid while you learn.",
 "<strong>After military service.</strong> After 36 months of active duty, the GI Bill can cover full in-state tuition and fees at a public college, or up to $30,908.34 a year at a private one (August 2026 to July 2027). Those amounts are for tuition and fees. Money for housing is separate."]
SCAM = ["They want money to apply, or to \u201chold\u201d a scholarship.", "They guarantee you\u2019ll win.", "You\u2019re a finalist for something you never entered.", "They ask for your StudentAid.gov password.", "They push you to decide today."]
TOOLS = [(FAFSA, "FAFSA form", "the free application, from the U.S. Department of Education"),
 ("https://studentaid.gov/apply-for-aid/fafsa/fafsa-deadlines", "FAFSA deadlines", "pick your state"),
 (SCORE, "College Scorecard", "what students really pay, finish and earn at each school"),
 ("https://www.careeronestop.org/Toolkit/Training/find-scholarships.aspx", "Scholarship Finder", "a free search, from the U.S. Department of Labor"),
 ("https://www.consumerfinance.gov/paying-for-college/your-financial-path-to-graduation/", "Compare aid offers", "a free tool from the Consumer Financial Protection Bureau"),
 (FINDER, "Apprenticeship finder", "paid training near you"),
 ("https://reportfraud.ftc.gov/", "Report a scam", "Federal Trade Commission")]
PAY_SOURCES = [("https://studentaid.gov/articles/dont-miss-out-on-pell-grants/", "Pell Grants, Federal Student Aid"),
 ("https://fsapartners.ed.gov/knowledge-center/library/dear-colleague-letters/2026-01-30/2026-27-federal-pell-grant-maximum-and-minimum-award-amounts", "Pell amounts, 2026 to 2027, U.S. Department of Education"),
 (WPELL, "Short-program Pell Grants, U.S. Department of Education"), (BOARD, "College prices, College Board"),
 ("https://fsapartners.ed.gov/knowledge-center/library/electronic-announcements/2026-06-04/interest-rates-federal-direct-loans-first-disbursed-between-july-1-2026-and-june-30-2027", "Federal loan interest, U.S. Department of Education"),
 ("https://fsapartners.ed.gov/knowledge-center/fsa-handbook/2026-2027/vol8/ch4-annual-aggregate-and-lifetime-loan-limits", "Federal loan limits, U.S. Department of Education"),
 ("https://www.consumerfinance.gov/ask-cfpb/what-is-the-difference-between-federal-and-private-student-loans-en-545/", "Federal and private loans, Consumer Financial Protection Bureau"),
 ("https://www.ed.gov/media/document/rise-final-rule-fact-sheet-113947.pdf", "New loan rules, U.S. Department of Education"),
 ("https://studentaid.gov/sites/default/files/2027-28-fafsa-form.pdf", "2027\u201328 FAFSA form and dates, Federal Student Aid"),
 ("https://financialaidtoolkit.ed.gov/resources/2027-28-counselors-handbook.pdf", "Counselors\u2019 handbook on student aid, U.S. Department of Education"),
 ("https://www.nber.org/digest/202608/long-term-effects-tuition-free-community-college", "Free community college, National Bureau of Economic Research"),
 ("https://www.va.gov/education/benefit-rates/post-9-11-gi-bill-rates/", "GI Bill rates, Veterans Affairs"),
 ("https://consumer.ftc.gov/how-avoid-scholarship-financial-aid-scams", "Scams, Federal Trade Commission")]
PARENTS = "<strong>For parents:</strong> new federal Parent PLUS loans now have a limit of $20,000 a year and $65,000 in total for each student. Some families who borrowed before July 2026 can still use the older limits."

def pay_page(hero, pdf_link):
    plan = lambda rows: '<ol class="v-plan">' + "".join(f'<li><span class="m">{n}</span><h3>{t}</h3><p>{d}</p></li>' for n, t, d in rows) + "</ol>"
    return f'''<main id="main" class="v">
{hero("For students and families", "Paying for college or training", "Where the money comes from, what to do first, and the free official tools that help.", "coins")}
<section class="wide" aria-labelledby="order"><h2 id="order">Look for money in this order</h2>{plan(ORDER)}</section>
<section class="wide tint" aria-labelledby="sticker"><h2 id="sticker">The first price you see isn\u2019t what most people pay</h2>
  <div class="v-scroll" tabindex="0" role="region" aria-labelledby="sticker"><table class="v-t"><thead><tr><th scope="col">Tuition and fees only, for a year (2026 to 2027)</th><th scope="col">Listed price</th><th scope="col">After grants, on average</th></tr></thead>
  <tbody>{"".join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td></tr>' for a, b, c in STICKER)}</tbody></table></div>
  <p>{LIVING}</p><p>Listed prices are averages for full-time students. Prices after grants are estimates for first-time, full-time students. To estimate yours, look for the net price calculator on a college\u2019s website.</p></section>
<section class="wide" aria-labelledby="steps"><h2 id="steps">Five steps for a high school senior</h2>{plan([(str(i), t, d) for i, (t, d) in enumerate(STEPS, 1)])}
  <p>Can\u2019t use the FAFSA? Some states and colleges have their own form. Ask your counselor or the college\u2019s aid office.</p></section>
<section aria-labelledby="train"><h2 id="train">Training, trades and short programs</h2><ul class="v-list">{"".join(f"<li>{t}</li>" for t in TRAIN)}</ul></section>
<section aria-labelledby="scam"><h2 id="scam">Signs of a scam</h2><ul class="v-list">{"".join(f"<li>{t}</li>" for t in SCAM)}</ul><p class="v-print">Real help is free. Start with your counselor or the college\u2019s financial aid office.</p></section>
<section class="wide" aria-labelledby="tools"><h2 id="tools">Free tools</h2><ul class="v-tools">{"".join(f'<li>{L(u, t)} <span>{d}</span></li>' for u, t, d in TOOLS)}</ul>{pdf_link("Paying_for_College_or_Training_low-ink.pdf", "Print the one-page version (PDF)")}</section>
<section class="wide" aria-labelledby="know"><h2 id="know">Good to know</h2><p>{PARENTS}</p><p class="v-print">{TAX}</p>
  <details class="v-src"><summary>Sources</summary><ul class="v-list">{src(PAY_SOURCES)}</ul></details>{checked}</section>
</div></main>'''

def pay_print():
    return f'''<h1>Paying for college or training</h1><p class="sub">Look for money in this order.</p>
<table style="font-size:10.5pt"><tbody>{"".join(f"<tr><td style='width:1.9in'><strong>{n}. {t}</strong></td><td>{strip(d)}</td></tr>" for n, t, d in ORDER)}</tbody></table>
<h2>Five steps for a high school senior</h2><ul class="boxes" style="font-size:10.5pt">{"".join(f"<li><strong>{t}.</strong> {d}</li>" for t, d in STEPS)}</ul>
<table style="font-size:10.5pt;margin-top:8pt"><thead><tr><th>My deadlines</th><th>State</th><th>College 1</th><th>College 2</th></tr></thead><tbody><tr><td>Date</td><td></td><td></td><td></td></tr></tbody></table>
<h2>Signs of a scam</h2><p style="font-size:10.5pt">{" ".join(SCAM)} Real help is free.</p>
<h2>Free tools</h2><p style="font-size:10.5pt">studentaid.gov, collegescorecard.ed.gov, careeronestop.org (scholarships), apprenticeship.gov</p>
<p class="sub" style="font-size:9pt">US only. Checked {CHECKED}. {TAX} Sources are on the web page.</p>'''
