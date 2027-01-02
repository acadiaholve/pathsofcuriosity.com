"""Guest suggestions that change on every visit: "Not sure where to start? Try ..." on the home page and Start here, and
"Pick a first episode" on Families. Teach This (teach_this.py), Counselors (counselors.py) and the Guest Bookshelf
(bookshelf.py) use spot() and sample() from here.

We never pick a favorite (Acadia, Jan 1, 2027): each visit shows guests picked at random, so every guest gets an equal turn. The browser picks:
nothing is saved, sent or counted. With scripts off, the line points to the full list of guests.
Each hook finishes the sentence "Try <guest> on ...", and must be something that guest talks about in the episode.

A new guest joins every rotation by themselves once their episode has links. All it takes is in their own entry in guests_*.py:
  "hook"   the words after "Try <guest> on"
  "clip"   {"title": ..., "question": ..., "start": seconds, "stop": seconds, "heads_up": ""}
  "why"    on something they recommend or made: why they picked it (see shelf_data.py for "short", "look", "by" and "art")
  "into"   1 to 4, only if the guest fits another heading in INTO better than their quarter’s
The build ends with a TO DO list that names any guest who is missing something, and leaves them out of that rotation until then.
"""
import html, json
import clip_guide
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

# Families and Counselors: one guest under each heading. The number is the quarter a guest belongs to.
INTO = {1: "Likes health or biology", 2: "Cares about fairness or the law", 3: "Is curious about people, money or apps", 4: "Loves space or science"}

def hook(g): return g.get("hook") or HOOKS.get(g["slug"])

def clip(g):
    """The guest's short clip: in their own entry, or in clips.json for Year 1. None if there isn't one to play."""
    if "YouTube" not in g["episode"]["listen"]: return None
    year1 = g.get("year", 2026) == 2026
    return g.get("clip") or next((c for c in clip_guide.clips() if year1 and (c["q"], c["ep"]) == (g["q"], g["ep"])), None)

def into(gs, n): return [g for g in gs if g.get("into", g["q"]) == n]

def todo(new, upcoming):
    """What is missing for 2027 guests: new = those with a page, upcoming = every episode announced."""
    out = []
    have = {(g["q"], g["ep"]) for g in new}
    for x in upcoming:
        if x["listen"] and (x["q"], x["ep"]) not in have: out.append(f"{x['guest']}: the episode is out, but there is no guest page, so no page suggests them")
    for g in new:
        need = []
        if not hook(g): need.append('"hook"')
        if not (g.get("clip") or clip(g)): need.append('"clip"')
        picks = g["books_by"] + g["made_by"] + g["recommended"]
        if picks and not any("why" in b for b in picks): need.append('"why" on a book or podcast')
        if need: out.append(f"{g['name']}{' (OUT NOW)' if g['episode']['listen'] else ''}: add {', '.join(need)} to their entry")
    return out

def _phrase(g, minutes, guest_href):
    """<guest> on <hook> (N minutes)."""
    note = '<a href="year-1.html#family-note" aria-label="Family member, see note">*</a>' if g["family"] else ""
    m = minutes(g)
    length = f" ({m} minutes)" if m else ""
    return f'<a href="{guest_href(g)}">{e(g["name"])}</a>{note} on {e(hook(g), quote=False)}{length}.'

def spot(id, picks, fallback, tag="span"):
    """Shows one of the picks at random. The script sits right after its spot, so the guest is in place before the page is drawn."""
    data = json.dumps(picks, ensure_ascii=False).replace("</", "<\\/")
    return (f'<{tag} id="{id}">{fallback}</{tag}>'
            f'<script>(function(p){{document.getElementById("{id}").innerHTML=p[Math.floor(Math.random()*p.length)]}})({data})</script>')

def sample(id, groups, n):
    """Fills the list with n picks, each from a different guest. groups holds one list of picks per guest."""
    data = json.dumps(groups, ensure_ascii=False).replace("</", "<\\/")
    return (f'<script>(function(p,n){{var out="",r=function(a){{return Math.floor(Math.random()*a.length)}};'
            f'while(n--&&p.length){{var g=p.splice(r(p),1)[0];out+=g[r(g)]}}document.getElementById("{id}").innerHTML=out}})({data},{n})</script>')

def line(gs, minutes, guest_href):
    """The sentence after "Not sure where to start?", as HTML. minutes(g) is the episode length."""
    return spot("guest-pick", [f"Try {_phrase(g, minutes, guest_href)}" for g in gs if hook(g)],
                 f'Try <a href="year-1.html#guests">any of our {len(gs)} guests</a>.')

def by_interest(series, gs, minutes, guest_href, series_href, heads_up):
    """One pick per interest for the Families page. heads_up(g) is true when "Before you listen" has a note on that guest."""
    out = ""
    for q, likes in INTO.items():
        picks = [_phrase(g, minutes, guest_href) + (' <a href="#before">Read this before you listen</a>.' if heads_up(g) else "") for g in into(gs, q) if hook(g)]
        out += f'<div><h3>{e(likes)}</h3><p>{spot(f"guest-pick-{q}", picks, f"""Any guest in <a href="{series_href(q)}">{e(series[q]["title"])}</a>.""")}</p></div>'
    return out
