"""Guest suggestions: "Not sure where to start? Try ..." on the home page and Start here, and "Pick a first episode" on Families.

We never pick a favorite (Acadia, Jan 1, 2027): each visit shows guests picked at random, so every guest gets an equal turn. The browser picks:
nothing is saved, sent or counted. With scripts off, the line points to the full list of guests.
Each hook finishes the sentence "Try <guest> on ...", and must be something that guest talks about in the episode.
"""
import html, json
e = html.escape

HOOKS = {
    "christopher-longhurst": "the mission control center that keeps a hospital moving",
    "julia-adler-milstein": "why it\u2019s so hard for people to catch AI\u2019s mistakes",
    "gabriel-wardi": "an AI that warns doctors about sepsis hours early",
    "natalie-pageler": "how the same AI prediction can lead to two very different choices",
    "erin-holve": "who your health information belongs to",
    "mayank-goel": "what your earbuds could one day tell your doctor",
    "nathan-wessler": "what your phone tells people as you walk around town",
    "veena-dubal": "why two drivers can be offered different pay for the same ride",
    "maura-grossman": "the day she took a broken earring to an AI judge",
    "ramesh-srinivasan": "how two people on the same app can see two different worlds",
    "clarence-okoh": "what AI may do with your job application before a person sees it",
    "jennifer-leonard": "how new lawyers will learn when AI does the beginner work",
    "syon-bhanot": "why a school cafeteria might put the fruit at eye level",
    "aaron-klein": "why car insurance can ask things a credit card can\u2019t",
    "alex-rosenblat": "what she learned from four years of riding with Uber drivers",
    "jathan-sadowski": "how to tell whether a technology makes your life better",
    "kentaro-toyama": "what happened when five students shared one computer",
    "berkeley-dietvorst": "what to do when AI says to skip your dream school",
    "daniel-whiteson": "a discovery that vanished after six months of checking",
    "artemis-spyrou": "how stars made the iron in your blood",
    "michael-zevin": "the ripples black holes make when they collide",
    "brian-oshea": "growing galaxies inside a supercomputer",
    "noah-kurinsky": "the hunt for dark matter, which no one has caught yet",
    "shohini-ghose": "how a particle can be in more than one state at once",
}

# Families page: one guest from each series, under what the student is into. Six guests each, so turns stay equal.
INTO = {1: "Likes health or medicine", 2: "Cares about fairness or the law", 3: "Is curious about people, money or apps", 4: "Loves space or science"}

def _phrase(g, minutes, guest_href):
    """<guest> on <hook> (N minutes)."""
    if g["slug"] not in HOOKS: raise SystemExit(f"guest_pick.py: add {g['slug']} to HOOKS")
    note = '<a href="year-1.html#family-note" aria-label="Family member, see note">*</a>' if g["family"] else ""
    m = minutes(g)
    length = f" ({m} minutes)" if m else ""
    return f'<a href="{guest_href(g)}">{e(g["name"])}</a>{note} on {e(HOOKS[g["slug"]], quote=False)}{length}.'

def _spot(id, picks, fallback):
    """Shows one of the picks at random. The script sits right after its spot, so the guest is in place before the page is drawn."""
    data = json.dumps(picks, ensure_ascii=False).replace("</", "<\\/")
    return (f'<span id="{id}">{fallback}</span>'
            f'<script>(function(p){{document.getElementById("{id}").innerHTML=p[Math.floor(Math.random()*p.length)]}})({data})</script>')

def line(gs, minutes, guest_href):
    """The sentence after "Not sure where to start?", as HTML. minutes(g) is the episode length."""
    return _spot("guest-pick", [f"Try {_phrase(g, minutes, guest_href)}" for g in gs],
                 f'Try <a href="year-1.html#guests">any of our {len(gs)} guests</a>.')

def by_interest(series, gs, minutes, guest_href, series_href, heads_up):
    """One pick per interest for the Families page. heads_up(g) is true when "Before you listen" has a note on that guest."""
    out = ""
    for q, into in INTO.items():
        picks = [_phrase(g, minutes, guest_href) + (' <a href="#before">Read this before you listen</a>.' if heads_up(g) else "") for g in gs if g["q"] == q]
        out += f'<div><h3>{e(into)}</h3><p>{_spot(f"guest-pick-{q}", picks, f"""Any guest in <a href="{series_href(q)}">{e(series[q]["title"])}</a>.""")}</p></div>'
    return out
