"""The part of each career map called "Jobs you can start without a four-year degree". The maps are made by hand, so sync() rewrites only
the part between the markers (build_site.py runs it). Pay, schooling and outlook come from career_facts.json, which
fetch_career_facts.py fills for the codes here too. After a change, print the four low-ink PDFs again (README, "Career map printouts").
"""
import html, re
A, B = "<!-- map jobs:start (made by map_jobs.py) -->", "<!-- map jobs:end -->"
# O*NET code, name, what you'd do, page in the career library (or None), schooling when the Labor Department lists none
JOBS = {1: [("29-1141.00", "Registered nurse", "Care for patients, and notice when something changes.", "registered-nurse", None),
            ("29-2034.00", "X-ray or CT technologist", "Take the scans that doctors, and now AI, read.", None, None),
            ("29-2042.00", "Emergency medical technician", "Give first care on the way to the hospital.", None, "certificate after high school and a license"),
            ("31-9094.00", "Medical scribe or transcriptionist", "Write up visits, and check notes an AI drafts.", "medical-scribe", None)],
        2: [("23-2011.00", "Paralegal", "Research cases and prepare documents for lawyers.", None, None),
            ("27-3092.00", "Court reporter", "Make the official word-for-word record of a trial.", None, None),
            ("43-4031.00", "Court clerk", "Keep a court\u2019s cases, records and calendar in order.", None, None),
            (None, "Community organizer", "Bring people together to change something local.", "community-organizer", None)],
        3: [("43-4131.00", "Loan clerk", "Help people apply for a loan, and check the details.", "bank-loan-officer", None),
            ("15-1232.00", "Computer support specialist", "Fix computer problems and explain the fix.", None, None),
            ("13-1082.00", "Project coordinator", "Keep a team\u2019s work on time.", "project-manager", None),
            ("53-3054.00", "Rideshare driver", "Drive people where an app sends you, and learn how its rules work.", "rideshare-driver", None)],
        4: [("47-2111.00", "Electrician", "Wire buildings, labs and the machines inside them.", "electrician", None),
            ("51-4041.00", "Machinist", "Cut metal parts to an exact size, sometimes for experiments.", "machinist", None),
            ("51-9141.00", "Semiconductor technician", "Run the machines that make computer chips.", None, None),
            ("17-3023.00", "Electronics technician", "Build, test and repair circuits with engineers.", None, None)]}
CODES = {j[0] for v in JOBS.values() for j in v if j[0]}
# the library job's own pay is for project managers, so the card says so
NOTE = {"13-1082.00": " for project managers"}

def block(q):
    import careers
    e = html.escape; out = ""; year = ""
    for code, name, what, slug, edu in JOBS[q]:
        if slug: assert slug in careers.BY, slug
        f = careers.FACTS["jobs"][code] if code else None
        if f:
            year = f["pay_year"]
            s = (edu or f["school"]).replace("associate's degree or other 2-year degree", "two-year degree").replace("no high school diploma/GED", "less").replace("'", "\u2019"); s = s[:1].upper() + s[1:]
            if slug and not edu and slug != "bank-loan-officer": s = careers.schooling(careers.BY[slug])
            pay = f'{careers.money(f["pay"])} {"an hour" if careers.hourly(f) else "a year"}{NOTE.get(code, "")}. {careers.GROWTH[f["growth"]]}.'
        else: s = careers.schooling(careers.BY[slug]); pay = "No official pay figure yet."
        link = f"../careers/{slug}.html" if slug else careers.MNM + code
        out += f'      <div class="path-card">\n        <h3><a href="{link}">{e(name)}</a></h3>\n        <p>{e(what)}</p>\n        <p><strong>{e(s)}.</strong> {e(pay)}</p>\n      </div>\n'
    return f'''{A}
  <div class="path-section map-jobs">
    <div class="path-section-title" role="heading" aria-level="2">Jobs You Can Start Without a Four-Year Degree</div>
    <div class="paths-grid">
{out}    </div>
    <p class="map-src">The schooling shown is what people usually have, so some have a bachelor\u2019s degree. Typical pay is for {year}, United States: half earn more and half earn less. Source: U.S. Department of Labor, My Next Move and O*NET OnLine, CC BY 4.0, shortened. See <a href="../other-ways.html">more ways in</a>.</p>
  </div>
  {B}'''

def sync(out):
    import explore
    for rel in explore.OWN:
        m = re.match(r"Q(\d) Resources/.*Career_Landscape_Map", rel)
        if not m: continue
        f = out / rel; old = f.read_text(encoding="utf-8")
        if old.count(A) != 1: raise SystemExit(f"{rel}: map jobs markers not found")
        s = re.sub(re.escape(A) + ".*?" + re.escape(B), lambda _: block(int(m[1])), old, flags=re.S)
        if s != old: f.write_text(s, encoding="utf-8")
