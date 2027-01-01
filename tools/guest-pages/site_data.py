"""Shared data: series, episodes (parsed from the live index.html on Dec 20, 2026) and guests."""
import json, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import guests_q1, guests_q2, guests_q3, guests_q4, guests_y2q1
from paths import P as PATHS, TRY

YEAR = 2026
SERIES = {
 1: {"title": "Mind, Body & Living Systems", "sub": "People, Data & Decisions", "short": "Mind & Body",
     "desc": "Six healthcare leaders on what it means to practice medicine, research and policy when AI is in the room.",
     "topic": "mind-body-living-systems", "areas": "Health, biology, environment, cognitive science", "status": "Complete",
     "family": "Erin Holve and Christopher Longhurst are our aunt and uncle. Every other guest came through outreach.",
     "res": [("Career Landscape Map", "Q1%20Resources/Career_Landscape_Map_-_AI_in_Healthcare%20(1).html", "Career Landscape Map"),
             ("What\u2019s Your Spark? quiz", "Q1%20Resources/whats_your_spark_quiz.html", "Whats Your Spark"),
             ("Teach This educator guide (PDF)", "Q1%20Resources/Q1_Educator_Guide.pdf", "Teach This"),
             ("Teach This educator guide (.docx)", "Q1%20Resources/Q1_Educator_Guide.docx", "Teach This")]},
 2: {"title": "Power, Law & Civic Life", "sub": "When Algorithms Govern Your Life", "short": "Power & Law",
     "desc": "Six lawyers and scholars on privacy, courts, work and civil rights when algorithms make the rules.",
     "topic": "power-law-civic-life", "areas": "Justice, governance, democracy, security", "status": "Complete",
     "res": [("Career Landscape Map", "Q2%20Resources/Q2_Career_Landscape_Map.html", "Q2 Career Landscape Map"),
             ("What\u2019s Your Spark? quiz", "Q2%20Resources/Q2_Whats_Your_Spark_Quiz.html", "Q2 Whats Your Spark"),
             ("Teach This educator guide (PDF)", "Q2%20Resources/Q2_Educator_Guide.pdf", "Q2 Teach This"),
             ("Teach This educator guide (.docx)", "Q2%20Resources/Q2_Educator_Guide.docx", "Q2 Teach This")]},
 3: {"title": "Data, Behavior & Human Systems", "sub": "How Data Shapes What We Do, Think, and Become", "short": "Data & Behavior",
     "desc": "Six researchers on how data and algorithms nudge, sort and steer the choices people make.",
     "topic": "data-behavior-human-systems", "areas": "Economics, psychology, markets, decisions", "status": "Complete",
     "res": [("Career Landscape Map", "Q3%20Resources/Q3_Career_Landscape_Map.html", "Q3 Career Landscape Map"),
             ("What\u2019s Your Spark? quiz", "Q3%20Resources/Q3_Whats_Your_Spark_Quiz.html", "Q3 Whats Your Spark"),
             ("Teach This educator guide (PDF)", "Q3%20Resources/Q3_Educator_Guide.pdf", "Q3 Teach This"),
             ("Teach This educator guide (.docx)", "Q3%20Resources/Q3_Educator_Guide.docx", "Q3 Teach This")]},
 4: {"title": "Science & Discovery", "sub": "From the Smallest Particles to the Universe", "short": "Science & Discovery",
     "desc": "Six physicists and astronomers on how AI is changing discovery, from particles to galaxies.",
     "topic": "science-discovery", "areas": "Physics, astronomy, computing, discovery", "status": "Complete",
     "res": [("Career Landscape Map", "Q4%20Resources/Q4_Career_Landscape_Map.html", "Q4 Career Landscape Map"),
             ("What\u2019s Your Spark? quiz", "Q4%20Resources/Q4_Whats_Your_Spark_Quiz.html", "Q4 Whats Your Spark"),
             ("Teach This educator guide (PDF)", "Q4%20Resources/Q4_Educator_Guide.pdf", "Q4 Teach This"),
             ("Teach This educator guide (.docx)", "Q4%20Resources/Q4_Educator_Guide.docx", "Q4 Teach This")]},
}
CURRENT_Q = 4
# Tracking labels used on the home page (Sheet history); 07, 08, 10 had none, so they follow the same numbering.
DATA_EP_FIX = {(1, 7): "Episode 07", (2, 1): "Episode 08", (2, 3): "Episode 10", (4, 6): "Episode 27", (4, 7): "Episode 28"}

# ---------- Year 2 (2027) ----------
# The season on top of the home page. Add only guests who are confirmed.
# "release": date shown until the links are in ("Out January 5, 2027" with "On Spotify, Apple and YouTube"). Leave it out for "Coming soon".
# "expected": True while the date could still move: the card reads "Expected March 2, 2027" with no episode number,
# and no listening line. Remove it once the date is firm.
# "open": when we expect episodes with no confirmed guest yet; each shows a "Coming soon" card on the season page. When a guest
# is confirmed, add the episode and delete its entry here. "recap": the last card, until the recap is an episode.
# On release day paste the links into "links" and rebuild: the buttons turn into normal ones everywhere.
# Guest pages for these episodes come from guests_y2q1.py (and the guest's trail in paths.py).
NEXT_YEAR = 2027
NEXT = {"q": 1, "key": "y2q1", "title": "Life, Decoded", "icon": 1, "starts": "January 5, 2027",
        "desc": "Our first series of 2027 opens with a computer scientist who teaches machines to read the genome.",
        "episodes": [
            {"q": 1, "ep": 1, "key": "y2q1", "guest": "Maxwell Libbrecht, PhD",
             "title": "Associate Professor of Computing Science, Simon Fraser University",
             "focus": "Your genome is a very long string of letters, and most of it is still hard to read. Prof. Libbrecht uses machine learning to work out what each part does.",
             "tag": "Genomics & Machine Learning", "release": "2027-01-05", "links": [], "data_ep": "Episode 29"},
            {"q": 1, "ep": 2, "key": "y2q1", "guest": "César de la Fuente, PhD",
             "title": "Presidential Associate Professor, University of Pennsylvania",
             "focus": "Some germs no longer respond to the medicines we have. Dr. de la Fuente’s lab uses AI to search for new antibiotics, even in the genes of extinct animals. The results so far come from lab and mouse studies.",
             "tag": "AI & Antibiotic Discovery", "release": "2027-01-19", "expected": True, "links": [], "data_ep": "Episode 30"},
            # No date yet: "ep" is a stand-in. When the date is set, add "release", "data_ep" and the right "ep".
            {"q": 1, "ep": 3, "key": "y2q1", "guest": "Elizabeth Spelke, PhD",
             "title": "Marshall L. Berkman Professor of Psychology, Harvard University",
             "focus": "How do babies learn so much, so fast? Prof. Spelke studies what infants and young children understand about objects, people and numbers, and what makes human thinking unique.",
             "tag": "Developmental Psychology", "expected": True, "links": []},
            {"q": 1, "ep": 5, "key": "y2q1", "guest": "Elodie Mandel-Briefer, PhD",
             "title": "Associate Professor of Biology, University of Copenhagen",
             "focus": "A pig’s grunt can hint at how the pig feels. Dr. Mandel-Briefer records animals from goats to horses, and her team trains computers to tell pleasant calls from unpleasant ones.",
             "tag": "Animal Behavior & Bioacoustics", "release": "2027-03-02", "expected": True, "links": [], "data_ep": "Episode 33"},
            {"q": 1, "ep": 6, "key": "y2q1", "guest": "Kate Adamala, PhD",
             "title": "Associate Professor of Genetics, Cell Biology and Development, University of Minnesota",
             "focus": "How does chemistry become life? Dr. Adamala’s lab builds cells from parts that aren’t alive. One of them, SpudCell, can grow and divide.",
             "tag": "Synthetic Biology", "release": "2027-03-16", "expected": True, "links": [], "data_ep": "Episode 34"},
        ],
        "open": ["February 2027"], "open_before": "2027-03-01",
        "recap": "We look back at what the guests in this series said about their work and how AI is changing it."}

def _add_listen(eps):
    for e in eps:
        e["data_ep"] = e.get("data_ep") or DATA_EP_FIX.get((e["q"], e["ep"]))
        links = {}
        for l in e["links"]:
            u = l[0] if isinstance(l, list) else l
            k = "Spotify" if "spotify" in u else "Apple Podcasts" if "apple.com" in u else "YouTube" if "youtu" in u else None
            if k: links[k] = u
        e["listen"] = links
    return eps

def episodes():
    return _add_listen(json.load(open(HERE / "episodes.json", encoding="utf-8")))

def next_episodes():
    return _add_listen([dict(e) for e in NEXT["episodes"]])

def guests():
    """The Year 1 guests."""
    return _join(guests_q1.G + guests_q2.G + guests_q3.G + guests_q4.G, episodes())

def next_guests():
    """The 2027 guests who have a page."""
    return _join(guests_y2q1.G, next_episodes())

def released_next_guests():
    """2027 guests whose episode is out (it has at least one listen link). Everything that suggests guests uses these, so nobody shows up early."""
    return [g for g in next_guests() if g["episode"]["listen"]]

def _join(people, episode_list):
    eps = {(e["q"], e["ep"]): e for e in episode_list}
    out = []
    for g in people:
        g = dict(g)
        g.setdefault("year", YEAR)
        e = eps[(g["q"], g["ep"])]
        g["episode"] = e
        name_creds = e["guest"]
        g["creds"] = name_creds.split(", ", 1)[1] if ", " in name_creds else ""
        g.setdefault("now", None); g.setdefault("family", None)
        for k in ("books_by", "recommended", "made_by"): g.setdefault(k, [])
        g.setdefault("recommended_note", None); g.setdefault("stops", None); g.setdefault("bio", [])
        pth = PATHS.get(g["slug"], {})
        g["path"] = pth.get("stops"); g["about"] = pth.get("about"); g["site"] = pth.get("site")
        if pth.get("try_this") or TRY.get(g["slug"]): g["try_this"] = pth.get("try_this") or TRY[g["slug"]]
        g["has_pf"] = bool(g["stops"] and g["path"])
        out.append(g)
    return out
