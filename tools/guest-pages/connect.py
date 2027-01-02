"""Links between jobs, guests, questions, the career quiz and the majors guide.

Most come from the majors guide itself: a major that lists a job or an episode gets a link back from that job or guest.
EXTRA adds majors for jobs the guide doesn't name. A job that needs no degree and has no close major gets none.
"""
import functools, html, sys
import majors
e = html.escape

EXTRA = {
    "ai-auditor": "artificial-intelligence data-science-and-analytics philosophy legal-studies",
    "pediatrician": "biology biochemistry-and-molecular-biology health-sciences neuroscience",
    "emergency-physician": "biology biochemistry-and-molecular-biology health-sciences biomedical-engineering",
    "medical-scribe": "health-sciences biology health-information-and-informatics",
    "health-informatics-specialist": "health-information-and-informatics nursing information-science",
    "chief-information-officer": "information-technology-and-information-systems computer-science business-administration",
    "judge": "legal-studies political-science philosophy history",
    "judicial-law-clerk": "legal-studies political-science english-literature-and-writing",
    "policy-analyst": "public-policy-and-administration political-science economics",
    "community-organizer": "social-work sociology political-science ethnic-and-gender-studies",
    "ethnographer": "anthropology sociology",
    "research-assistant": "psychology statistics data-science-and-analytics",
    "cartoonist": "studio-art animation graphic-design",
    "podcast-producer": "communication-and-media-studies journalism film-and-video-production",
}

# These replace what the guide gives, where the guide's own links would mislead
ONLY = {
    "school-counselor": "psychology human-development-and-family-studies social-work",
    "bank-loan-officer": "finance business-administration economics accounting",
    "high-school-teacher": "secondary-education mathematics english-literature-and-writing history",
    "epidemiologist": "public-health biology statistics",
    "clinical-psychologist": "psychology neuroscience cognitive-science",
    "journalist": "journalism english-literature-and-writing communication-and-media-studies political-science",
    "astronomer": "astronomy-and-astrophysics physics",
    "computational-biologist": "bioinformatics biology computer-science data-science-and-analytics",
    "animal-behavior-scientist": "biology psychology animal-and-veterinary-science forestry-wildlife-and-natural-resources",
    "synthetic-biologist": "biochemistry-and-molecular-biology chemistry microbiology chemical-engineering",
    "college-professor": "",  # any subject, so no short list
}

@functools.lru_cache(None)
def _all():
    S = majors.short(); names = {m["slug"]: m["name"] for m in majors.all_majors()}; field = {t["g"]: t["f"] for t in majors.tiles()}
    jobs, guests = {}, {}
    for g in names:
        for i, p in enumerate(S[g]["pay"]):
            if len(p) > 3 and p[3]: jobs.setdefault(p[3], []).append((i, len(jobs.get(p[3], [])), g))
        for h in S[g]["hear"]: guests.setdefault(h[0], []).append(g)
    jobs = {k: list(dict.fromkeys(g for *_, g in sorted(v))) for k, v in jobs.items()}
    for k, v in [*EXTRA.items(), *ONLY.items()]:
        bad = [g for g in v.split() if g not in names]
        if bad: sys.exit(f"connect.py: no such major: {', '.join(bad)}")
        jobs[k] = v.split() if k in ONLY else list(dict.fromkeys(jobs.get(k, []) + v.split()))
    return names, field, jobs, guests

def for_job(slug, n=4): return _all()[2].get(slug, [])[:n]
def for_guest(slug, n=6): return _all()[3].get(slug, [])[:n]

def chips(slugs, up):
    """Majors as small tiles in their group's color, the same look as the majors guide."""
    names, field = _all()[:2]
    return '<ul class="mj-chips">' + "".join(f'<li><a class="mj-{field[g]}" href="{up}majors/{g}.html">{e(names[g])}</a></li>' for g in slugs) + "</ul>"

# Jobs that start with a plan like pre-med (plans.py), besides the ones each plan lists itself
PLANS = {"pediatrician": "pre-med", "judge": "pre-law", "judicial-law-clerk": "pre-law", "nurse-practitioner": "pre-nursing", "school-counselor": "therapist", "biomedical-engineer": "engineering", "electrical-engineer": "engineering", "chemical-engineer": "engineering"}
def plan_for_job(slug, up):
    by = {p["id"]: p for p in majors.plan_list()}; i = PLANS.get(slug) or next((p["id"] for p in by.values() if slug in [j[3] for j in p["job"]]), None)
    return f'<p class="mj-plan" style="margin-top:12px">Just starting to plan? See <a href="{up}majors/{i}.html">{e(by[i]["name"])}: which majors fit and what comes next</a>.</p>' if i else ""

def quiz_majors(job_slugs):
    """What the career quiz needs: majors for each job, and the hidden tiles it picks from."""
    by = {j: for_job(j, 3) for j in job_slugs if for_job(j)}
    used = list(dict.fromkeys(g for v in by.values() for g in v)); names, field = _all()[:2]
    return by, "".join(f'<li data-major="{g}" hidden><a class="mj-{field[g]}" href="majors/{g}.html">{e(names[g])}</a></li>' for g in used)

# "Where next" links at the end of some question pages
NEXT = {
    "study": [("majors.html", "See what AI is doing to 100 majors"), ("career-quiz.html", "Take the career quiz")],
    "not-sure": [("career-quiz.html", "Take the career quiz"), ("majors.html", "Browse 100 majors"), ("careers.html", "Look up a job")],
    "jobs": [("careers.html", "Look up 47 jobs"), ("majors.html", "Browse 100 majors")],
    "new-jobs": [("careers/ai-auditor.html", "Try being an AI auditor"), ("careers.html", "Look up more jobs")],
    "coding": [("careers/software-developer.html", "Try being a software developer"), ("majors/computer-science.html", "Computer science as a major")],
    "health-care": [("careers.html", "Look up health jobs"), ("majors.html#group-health", "Health majors")],
    "science": [("careers/astronomer.html", "Try being an astronomer"), ("majors.html#group-science", "Science majors")],
    "start": [("career-quiz.html", "Take the career quiz"), ("majors.html", "Find something free to try, by major")],
}
def next_links(slug, up):
    l = NEXT.get(slug)
    return f'<div class="btns">{"".join(f"<a class=btn href=\"{up}{u}\">{e(t)}</a>".replace("class=btn", "class=\"btn\"") for u, t in l)}</div>' if l else ""
