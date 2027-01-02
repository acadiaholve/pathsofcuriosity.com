"""Where each guest started (Acadia, Jan 2, 2027: show students the original majors and unusual paths, and add each new guest).

NEW GUEST: add one entry here, then build. It fills "Where our guests started" on career pages,
"Guests who studied this" on the majors pages, and "Hear how they got there" on the plan pages (pre-med and so on).
  name    as shown on the majors pages
  path    what they studied first and what turned them. Facts only from paths.py, the transcript or an official bio.
  now     their work today, in plain words
  jobs    career pages where the path truly leads to that job (they do it, or did it)
  majors  (majors page, what they studied if the page's name isn't exact)
  plans   plan pages (plans.py) where the path fits
Keep it positive. Never call a path a detour or a wrong turn. Leave out a college major we can't confirm.
"""
STARTED = {
    "christopher-longhurst": dict(name="Dr. Christopher Longhurst", path="Molecular biology, then medical school. He paused it to study computers in medicine.", now="head of a children\u2019s hospital",
        jobs=["pediatrician", "hospital-manager", "health-informatics-specialist"], majors=[("biochemistry-and-molecular-biology", "molecular biology")], plans=["pre-med"]),
    "julia-adler-milstein": dict(name="Dr. Julia Adler-Milstein", path="Human biology, then health care consulting. A research job showed her what she loved, so she earned a PhD.", now="health AI researcher",
        jobs=["health-informatics-specialist", "management-consultant", "research-assistant"], majors=[("biology", "human biology")]),
    "gabriel-wardi": dict(name="Dr. Gabriel Wardi", path="Biomedical engineering. A lab mate suggested medicine, so he volunteered in an emergency room, then went to medical school.", now="emergency doctor",
        jobs=["emergency-physician"], majors=[("biomedical-engineering", "")], plans=["pre-med", "engineering"]),
    "natalie-pageler": dict(name="Dr. Natalie Pageler", path="Engineering physics, then medical school. A new records system got her hooked on technology.", now="head of technology at a children\u2019s hospital",
        jobs=["pediatrician", "chief-information-officer", "health-informatics-specialist"], majors=[("physics", "engineering physics")], plans=["pre-med", "engineering"]),
    "erin-holve": dict(name="Dr. Erin Holve", path="Two degrees at once, in Third World studies and biology, then public health.", now="health data expert",
        jobs=["epidemiologist", "policy-analyst"], majors=[("biology", ""), ("public-health", "")]),
    "mayank-goel": dict(name="Dr. Mayank Goel", path="Computer science. His advisors worked on health, and now he talks to doctors more than to computer scientists.", now="professor who builds health gadgets",
        jobs=["computer-scientist"], majors=[("computer-science", "")]),
    "nathan-wessler": dict(name="Nathan Wessler", path="Political science, then work as an organizer, then law school.", now="privacy lawyer",
        jobs=["lawyer", "community-organizer", "judicial-law-clerk"], majors=[("political-science", "")], plans=["pre-law"]),
    "veena-dubal": dict(name="Dr. Veena Dubal", path="Law school, then work as a public interest lawyer, then back to school for a PhD.", now="law professor",
        jobs=["lawyer", "college-professor"]),
    "maura-grossman": dict(name="Dr. Maura Grossman", path="Psychology. She treated patients for close to a decade, then went to law school.", now="lawyer and computer science professor",
        jobs=["clinical-psychologist", "lawyer"], majors=[("psychology", "")], plans=["pre-law", "therapist", "undecided"]),
    "ramesh-srinivasan": dict(name="Dr. Ramesh Srinivasan", path="Industrial engineering, while working as a college radio DJ. Then a startup in Amsterdam and six months on the Silk Road.", now="professor, author and podcaster",
        jobs=["college-professor", "podcast-producer", "writer"], majors=[("industrial-engineering", "")], plans=["engineering"]),
    "clarence-okoh": dict(name="Clarence Okoh", path="College, then a service job with AmeriCorps in Alabama, then law school.", now="civil rights lawyer",
        jobs=["lawyer"], plans=["pre-law"]),
    "jennifer-leonard": dict(name="Jennifer Leonard", path="Liberal arts, then law school.", now="founder of her own company",
        jobs=["lawyer"], plans=["pre-law"]),
    "syon-bhanot": dict(name="Dr. Syon Bhanot", path="Interested in diplomacy at first. He spent a year working in Kenya, then found the study of how people decide.", now="economics professor",
        jobs=["economist", "college-professor"]),
    "aaron-klein": dict(name="Aaron Klein", path="An internship in the US Senate, then a master\u2019s degree in economics and public finance.", now="economic researcher",
        jobs=["economist", "policy-analyst"], majors=[("public-policy-and-administration", "economics and public finance")]),
    "alex-rosenblat": dict(name="Dr. Alex Rosenblat", path="History, then sociology. She rode more than 5,000 miles with drivers for her book.", now="research director at a newsroom",
        jobs=["ethnographer", "writer"], majors=[("history", ""), ("sociology", "")]),
    "jathan-sadowski": dict(name="Dr. Jathan Sadowski", path="Polymer chemistry, until one elective moved him to philosophy.", now="professor who questions technology",
        jobs=["college-professor", "writer"], majors=[("philosophy", ""), ("chemistry", "polymer chemistry, then switched to philosophy")], plans=["undecided"]),
    "kentaro-toyama": dict(name="Dr. Kentaro Toyama", path="Physics, then computer science. He also taught math in Ghana.", now="professor who studies technology and communities",
        jobs=["computer-scientist", "college-professor", "writer"], majors=[("physics", ""), ("computer-science", "")], plans=["teaching"]),
    "berkeley-dietvorst": dict(name="Dr. Berkeley Dietvorst", path="Finance, until classes on how people decide changed his plan.", now="marketing professor",
        jobs=["college-professor"], majors=[("finance", "finance first, then economics"), ("economics", "")], plans=["business"]),
    "daniel-whiteson": dict(name="Dr. Daniel Whiteson", path="Physics and computer science. He tried plasma physics, then lasers, and kept looking until he found particles.", now="particle physicist",
        jobs=["physicist", "writer"], majors=[("physics", ""), ("computer-science", "")]),
    "artemis-spyrou": dict(name="Dr. Artemis Spyrou", path="Physics, planning to teach high school. Near the end of college she found out her field existed.", now="physicist who studies stars",
        jobs=["physicist", "college-professor"], majors=[("physics", "")], plans=["teaching"]),
    "michael-zevin": dict(name="Dr. Michael Zevin", path="Astronomy and physics, with a minor in music performance. He worked as a musician before his PhD.", now="astronomer at a planetarium",
        jobs=["astronomer", "musician"], majors=[("astronomy-and-astrophysics", ""), ("music", "music performance as a minor")]),
    "brian-oshea": dict(name="Dr. Brian O\u2019Shea", path="Electrical engineering, until one physics class changed his major.", now="physicist who studies galaxies",
        jobs=["physicist", "astronomer"], majors=[("electrical-engineering", "electrical engineering, then switched to engineering physics")], plans=["engineering", "undecided"]),
    "noah-kurinsky": dict(name="Dr. Noah Kurinsky", path="Engineering physics and astrophysics. An unfinished high school project got him started on research.", now="physicist who builds sensors",
        jobs=["physicist"], majors=[("astronomy-and-astrophysics", "engineering physics and astrophysics")]),
    "shohini-ghose": dict(name="Dr. Shohini Ghose", path="Physics and math together. She did her first quantum research one summer in college.", now="physics professor",
        jobs=["physicist", "college-professor"], majors=[("mathematics", "physics and math"), ("physics", "physics and math")]),
}

def check(slugs, jobs, majors, plans):
    """Stops the build on a wrong page name, and says which guests have no entry yet."""
    bad = [(g, x) for g, s in STARTED.items() for x in s["jobs"] if x not in jobs] + [(g, m) for g, s in STARTED.items() for m, _ in s.get("majors", []) if m not in majors] + [(g, p) for g, s in STARTED.items() for p in s.get("plans", []) if p not in plans]
    if bad: raise SystemExit(f"started.py: no such page: {bad}")
    missing = set(slugs) - set(STARTED)
    if missing: print(f"started.py: add where they started: {', '.join(sorted(missing))}")

def live(g):
    import pathlib
    return (pathlib.Path(__file__).resolve().parents[2] / f"guests/{g}.html").exists()
def _pick(key, v): return [(g, s) for g, s in STARTED.items() if live(g) and v in [x if isinstance(x, str) else x[0] for x in s.get(key, [])]]
def for_job(slug): return _pick("jobs", slug)
def for_plan(pid): return _pick("plans", pid)
def for_major(slug): return [(g, s, next(l for m, l in s["majors"] if m == slug)) for g, s in _pick("majors", slug)]
