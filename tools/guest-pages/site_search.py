"""Everything besides the interviews that the site's search box finds: jobs, majors, episodes and other pages.
topic_finder.py puts this list in js/topic-index.json. Each row is [kind, name, one line, address, other words people type]."""
import html, pathlib, re
import careers, lessons, majors, search_text, visitor_pages
HERE = pathlib.Path(__file__).resolve().parent
plain = lambda s: html.unescape(re.sub(r"<[^>]+>", "", s or "")).replace("**", "")

PAGES = [
    ("Career quiz", "Seven questions, then an episode and jobs to look up.", "career-quiz.html", "test match which job right for me unsure"),
    ("Games", "Try a small part of 44 jobs.", "games.html", "play fun bored"),
    ("Teach the feed", "Can an app learn what you like in six taps?", "games.html#feed", "game algorithm social media tiktok recommend scroll"),
    ("Where did their path lead?", "Guess a guest\u2019s job from the turns they took.", "games.html#paths", "game path guess"),
    ("Career library", "44 jobs: the work, the pay and the ways in.", "careers.html", "jobs salary list"),
    ("Jobs without a four-year degree", "Trades and other ways in.", "careers.html#no-degree", "no college trade trades school vocational community apprenticeship certificate associate"),
    ("100 college majors", "How AI is changing each one.", "majors.html", "college degree list choose"),
    ("Compare two majors", "See them side by side.", "majors/compare.html", "difference between versus vs"),
    ("Three-major challenge", "Pick three, vote and print a card.", "majors/challenge.html", "undecided undeclared"),
    ("Guest Bookshelf", "Books our guests wrote and recommend.", "bookshelf.html", "book reading read author"),
    ("Start here", "Four steps for students.", "start-here.html", "new begin student"),
    ("Teach This", "Free guides, handouts and slides for class.", "teach-this.html", "teacher educator classroom activity kit worksheet slides librarian library printable download pdf standards ngss free club"),
    ("Lessons", "A lesson for every interview.", "lessons.html", "teacher educator classroom plan worksheet pdf standards ngss free rubric scoring answer key"),
    ("For counselors", "A 15-minute one-on-one and a group lesson.", "counselors.html", "counselor academic advisor adviser asca standards"),
    ("Career Day in a Box", "A ready-to-run career day for a school or library.", "counselors.html#career-day", "career fair event poster slides passport librarian counselor kit printable"),
    ("For families", "A first episode to try and questions to ask.", "families.html", "parent mom dad family teen"),
    ("All episodes", "Every conversation, by year and topic.", "episodes.html", "listen podcast spotify apple youtube subscribe follow newsletter new long"),
    ("Life, Decoded", "The 2027 series.", "series/2027-q1.html", "new season january genome genetics dna genes cell animal libbrecht briefer adamala"),
    ("Transcripts", "Every interview, in writing.", "transcripts.html", "transcript captions read"),
    ("Meet Acadia and Alora", "The two sisters behind the podcast.", "about.html", "host hosts acadia alora holve sisters who made created team story"),
    ("How we make it", "Who does what, and where AI helps.", "how-we-make-it.html", "ai use used chatgpt claude behind the scenes about trust sources process"),
    ("Be a guest", "What we talk about, and how it works.", "be-a-guest.html", "guest speaker interview apply invite expert join"),
    ("Press", "Fact sheet, story ideas and photos.", "press.html", "media reporter news interview photo photos logo newspaper article"),
    ("Contact us", "Send a message, or a question for an expert.", "index.html#contact", "email contact message guest ask speaker"),
    ("Clip guide", "One short clip from every interview, with a question for your class.", "clip-guide.html", "short clips video teacher class bell ringer warm up starter discussion"),
    ("The 2026 season", "Four series and 24 guests.", "year-1.html", "year one guests first season list"),
    ("The majors guide, for counselors", "A 15-minute conversation about majors and AI.", "majors/for-counselors.html", "counselor advisor adviser conversation"),
    ("Classroom feedback", "Tell us how it went with your students.", "feedback.html", "feedback review survey testimonial educator"),
    ("Accessibility", "What works, and how to ask for another format.", "accessibility.html", "accessible screen reader large print captions dyslexia disability"),
    ("Privacy", "What we collect, and what we don\u2019t.", "privacy.html", "privacy cookies data"),
]

def major_words():
    f = HERE / "majors" / "search.txt"  # kept by the majors guide
    if not f.exists(): return {t["g"]: " ".join(majors.short()[t["g"]]["fit"]) for t in majors.tiles()}
    return dict(l.split("|", 1) for l in f.read_text(encoding="utf-8").strip().split("\n"))

def rows(gs):
    W = major_words(); out = []
    for c in careers.CAREERS:
        out.append(["Job", c["name"], plain(c["what"]), careers.href(c), careers.TAGS.get(c["slug"], "")])
    for p in majors.plan_list():
        out.append(["Plan", p["name"], p["a"], majors.plan_href(p), p["words"].lower().replace(" school", "")])
    for t in majors.tiles():
        out.append(["Major", t["full"], plain(t["a"]), f'majors/{t["g"]}.html', W[t["g"]].lower()])
    for g in gs:
        out.append(["Episode", g["name"], g["role_short"], f'guests/{g["slug"]}.html', plain(g["episode"]["focus"]).lower()])
    for s, L in lessons.LESSONS.items():
        out.append(["Lesson", lessons.text(L["title"]), lessons.text(L["sub"]), lessons.href(s), f"lesson plan class worksheet teacher {search_text.LESSON_TOPIC[s]} {L['fits']}".lower().replace(",", "")])
    return out + [["Page", *p] for p in PAGES] + [["Page", *v["search"][:2], rel, v["search"][2]] for rel, v in visitor_pages.PAGES.items()]
