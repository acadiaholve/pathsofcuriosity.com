"""The "Where did they end up?" game on games.html: real turns from paths.py, then a guess at the job today.

Only the answer and three wrong guesses are written here. A new guest needs a line, or the build stops.
Wrong guesses should fit the first clue or two, be as long as the answer, and never be a job the guest has had.
"""
import re, sys
from paths import P

# guest: (today's job in plain words, three wrong guesses)
GUESS = {
    "christopher-longhurst": ("Head of a children\u2019s hospital", ["Heart surgeon who builds robots", "Medical school dean", "Founder of a drug company"]),
    "julia-adler-milstein": ("Researcher at a medical school", ["Family doctor in a small town", "Wildlife biologist", "Head of a hospital chain"]),
    "gabriel-wardi": ("Emergency doctor", ["Designer of artificial limbs", "Ambulance company owner", "Engineer of heart monitors"]),
    "natalie-pageler": ("Head of technology at a hospital", ["Engineer who designs rockets", "Adviser to a medical TV show", "Solar panel inventor"]),
    "erin-holve": ("Health data expert", ["Hospital architect", "Doctor who travels the world", "Marine biologist"]),
    "mayank-goel": ("Professor who builds health gadgets", ["Video game designer", "Engineer of self-driving cars", "Founder of a phone company"]),
    "nathan-wessler": ("Privacy lawyer", ["Mayor of a big city", "Reporter who covers elections", "Campaign manager"]),
    "veena-dubal": ("Law professor", ["Immigration judge", "Owner of a taxi company", "Lawyer for movie stars"]),
    "maura-grossman": ("Computer science professor", ["Family court judge", "Art museum director", "Therapist for lawyers"]),
    "ramesh-srinivasan": ("Professor and author", ["Record label owner", "Host of a morning radio show", "Engineer who designs factories"]),
    "clarence-okoh": ("Civil rights lawyer", ["Astronaut in training", "High school principal", "Member of Congress"]),
    "jennifer-leonard": ("Founder of her own company", ["Judge in Philadelphia", "Crime novelist", "College president"]),
    "syon-bhanot": ("Economics professor", ["Ambassador to Kenya", "Head of an aid charity", "Reporter in East Africa"]),
    "aaron-klein": ("Researcher at a think tank", ["U.S. senator", "Mayor of his home town", "High school principal"]),
    "alex-rosenblat": ("Research director at a newsroom", ["Owner of a taxi company", "History teacher", "City bus planner"]),
    "jathan-sadowski": ("Professor who questions technology", ["Chemist who invents new paints", "Mayor of a smart city", "App designer"]),
    "kentaro-toyama": ("Professor who studies communities", ["Nuclear physicist", "Head of a robot company", "Movie effects artist"]),
    "berkeley-dietvorst": ("Marketing professor", ["Trader on Wall Street", "Bank president", "Professional poker player"]),
    "daniel-whiteson": ("Particle physicist", ["Eye surgeon who uses lasers", "High school science teacher", "Solar energy engineer"]),
    "artemis-spyrou": ("Physicist who studies stars", ["Hospital X-ray specialist", "High school physics teacher", "Science museum guide"]),
    "michael-zevin": ("Astronomer at a planetarium", ["Composer of film music", "Fossil hunter in Montana", "High school band teacher"]),
    "brian-oshea": ("Physicist who studies galaxies", ["Computer chip designer", "Engineer at a power plant", "Weather forecaster"]),
    "noah-kurinsky": ("Physicist who builds sensors", ["Teacher of French", "Rocket software engineer", "Person who repairs telescopes"]),
    "shohini-ghose": ("Physics professor", ["Police detective", "Writer of crossword puzzles", "Math teacher in India"]),
}

def people(gs):
    clean = lambda s: s.replace("**", "")
    missing = {g["slug"] for g in gs} - set(GUESS)
    if missing: sys.exit(f"path_game.py: add a line for {', '.join(sorted(missing))}")
    out = []
    for g in gs:
        stops = P[g["slug"]]["stops"]; a, wrong = GUESS[g["slug"]]
        out.append(dict(name=g["name"], href=f'guests/{g["slug"]}.html', family=bool(g["family"]), a=a, x=wrong,
                        stops=[[clean(s[2]), clean(s[3])] for s in stops if s[0] != "today"], today=clean(stops[-1][2]), line=clean(stops[-1][3])))
    return out
