"""Words and tags that search engines read: what each guest talks about, and the path to each page.

Nothing here shows on the page itself. A guest's topic is used in the title of their page and transcript
("Aaron Klein on AI, credit and fair lending"), so keep it short and use words a student or teacher would search for.
"""
import json

SITE = "https://pathsofcuriosity.com"

SUFFIX = " \u00b7 Paths of Curiosity"
SHOW = "Paths of Curiosity in an AI World"
HOME_TITLE = f"{SHOW}: a career podcast for students"

TOPIC = {
    "christopher-longhurst": "leading a hospital with AI",
    "julia-adler-milstein": "checking AI in health care",
    "gabriel-wardi": "using AI to catch sepsis early",
    "natalie-pageler": "AI in children\u2019s health care",
    "erin-holve": "HIPAA and health privacy",
    "mayank-goel": "turning earbuds into health sensors",
    "nathan-wessler": "AI, phone tracking and privacy law",
    "veena-dubal": "gig work when the boss is an algorithm",
    "maura-grossman": "AI in the courts",
    "ramesh-srinivasan": "who controls the internet",
    "clarence-okoh": "AI bias and civil rights law",
    "jennifer-leonard": "how AI is changing law careers",
    "syon-bhanot": "nudges and behavioral economics",
    "aaron-klein": "AI, credit and fair lending",
    "alex-rosenblat": "Uber drivers managed by an app",
    "jathan-sadowski": "smart technology and power",
    "kentaro-toyama": "what technology can and can\u2019t fix",
    "berkeley-dietvorst": "algorithm aversion",
    "daniel-whiteson": "machine learning in physics",
    "artemis-spyrou": "how stars make the elements",
    "michael-zevin": "black holes and gravitational waves",
    "brian-oshea": "simulating the universe",
    "noah-kurinsky": "the search for dark matter",
    "shohini-ghose": "quantum physics and computing",
    "maxwell-libbrecht": "using AI to read the human genome",
}
# The start of each lesson page's title, before "lesson plan for high school": what a teacher would type
LESSON_TOPIC = {
    "christopher-longhurst": "AI in health care",
    "julia-adler-milstein": "AI mistakes and attention",
    "gabriel-wardi": "Medical AI and false alarms",
    "natalie-pageler": "AI predictions and fairness",
    "erin-holve": "HIPAA and health data privacy",
    "mayank-goel": "Wearable sensors and privacy",
    "nathan-wessler": "Fourth Amendment and phone data",
    "veena-dubal": "Gig economy and fair pay",
    "maura-grossman": "AI in the courts",
    "ramesh-srinivasan": "Social media algorithms",
    "clarence-okoh": "AI bias in hiring",
    "jennifer-leonard": "AI and entry-level jobs",
    "syon-bhanot": "Behavioral economics",
    "aaron-klein": "Credit score",
    "alex-rosenblat": "Dark patterns",
    "jathan-sadowski": "Luddites and technology",
    "kentaro-toyama": "Technology and society",
    "berkeley-dietvorst": "Algorithm aversion",
    "daniel-whiteson": "Chance and evidence in science",
    "artemis-spyrou": "Origin of the elements",
    "michael-zevin": "Black holes",
    "brian-oshea": "Scientific models",
    "noah-kurinsky": "Checking AI answers",
    "shohini-ghose": "Quantum entanglement",
}
SERIES_TOPIC = {1: "AI in health care careers", 2: "AI and law careers", 3: "AI, data and behavior careers", 4: "AI in science careers"}

# The start of each topic page's title
TOPIC_TITLE = {1: "Careers in health and biology", 2: "Careers in law and government", 3: "Careers in economics and behavior", 4: "Careers in physics and space"}

def topic(g):
    """What this guest talks about; a new guest without a line above uses the tag on their episode card."""
    return TOPIC.get(g["slug"]) or (g["episode"].get("tag") or "").replace("&amp;", "and").replace("&", "and")

def on_topic(g):
    t = topic(g)
    return f"{g['name']} on {t}" if t else g["name"]

def _script(data):
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False).replace("<", "\\u003c") + "</script>\n"

def crumbs(*steps):
    """The path to a page, as (name, address) pairs from the top, for the line above a search result."""
    return _script({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i, "name": n, "item": f"{SITE}/{h}"} for i, (n, h) in enumerate(steps, 1)]})

def site_name():
    """Tells search engines what to call the site. Home page only."""
    return _script({"@context": "https://schema.org", "@type": "WebSite", "name": SHOW, "alternateName": "Paths of Curiosity", "url": f"{SITE}/"})
