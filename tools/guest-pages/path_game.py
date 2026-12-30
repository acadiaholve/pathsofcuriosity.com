"""The "Where did they end up?" game on games.html: real turns from paths.py, then a guess at the job today.

Only the answer and three wrong guesses are written here. A new guest is left out until they have a line.
Wrong guesses should include the answer's own kind of work (another professor, another physicist),
fit the first clue or two, be as long as the answer, and never be a job the guest has had.
"""
from paths import P

# guest: (today's job in plain words, three wrong guesses)
GUESS = {
    "christopher-longhurst": ("Head of a children\u2019s hospital", ["Heart surgeon who builds robots", "Medical school dean", "Founder of a drug company"]),
    "julia-adler-milstein": ("Researcher at a medical school", ["Family doctor in a small town", "Wildlife biologist", "Head of a hospital chain"]),
    "gabriel-wardi": ("Emergency doctor", ["Designer of artificial limbs", "Ambulance company owner", "Engineer of heart monitors"]),
    "natalie-pageler": ("Head of technology at a hospital", ["Professor who designs rocket engines", "Adviser to a medical TV show", "Solar panel inventor"]),
    "erin-holve": ("Health data expert", ["Professor of marine biology", "Doctor who travels the world", "Marine biologist"]),
    "mayank-goel": ("Professor who builds health gadgets", ["Professor who studies climate change", "Engineer of self-driving cars", "Founder of a phone company"]),
    "nathan-wessler": ("Privacy lawyer", ["Lawyer for political campaigns", "Reporter who covers elections", "Campaign manager"]),
    "veena-dubal": ("Law professor", ["Professor of political history", "Owner of a taxi company", "Lawyer for movie stars"]),
    "maura-grossman": ("Computer science professor", ["Professor who teaches painting", "Art museum director", "Therapist for lawyers"]),
    "ramesh-srinivasan": ("Professor and author", ["Professor of music history", "Host of a morning radio show", "Engineer who designs factories"]),
    "clarence-okoh": ("Civil rights lawyer", ["Lawyer for the space program", "High school principal", "Member of Congress"]),
    "jennifer-leonard": ("Founder of her own company", ["Judge in Philadelphia", "Crime novelist", "College president"]),
    "syon-bhanot": ("Economics professor", ["Professor of African languages", "Head of an aid charity", "Reporter in East Africa"]),
    "aaron-klein": ("Researcher at a think tank", ["Economics professor", "Mayor of his home town", "High school principal"]),
    "alex-rosenblat": ("Research director at a newsroom", ["Professor of Canadian history", "History teacher", "City bus planner"]),
    "jathan-sadowski": ("Professor who questions technology", ["Professor who invents new plastics", "Mayor of a smart city", "App designer"]),
    "kentaro-toyama": ("Professor who studies communities", ["Professor who studies black holes", "Head of a robot company", "Movie effects artist"]),
    "berkeley-dietvorst": ("Marketing professor", ["Finance professor", "Bank president", "Professional poker player"]),
    "daniel-whiteson": ("Particle physicist", ["Physicist who builds lasers", "High school science teacher", "Solar energy engineer"]),
    "artemis-spyrou": ("Physicist who studies stars", ["Physicist who treats cancer patients", "High school physics teacher", "Science museum guide"]),
    "michael-zevin": ("Astronomer at a planetarium", ["Professor who digs up dinosaurs", "Fossil hunter in Montana", "High school band teacher"]),
    "brian-oshea": ("Physicist who studies galaxies", ["Physicist who designs power plants", "Engineer at a power plant", "Weather forecaster"]),
    "noah-kurinsky": ("Physicist who builds sensors", ["Physicist who studies earthquakes", "Rocket software engineer", "Person who repairs telescopes"]),
    "shohini-ghose": ("Physics professor", ["Astronomy professor", "Writer of crossword puzzles", "Math teacher in India"]),
}

def people(gs):
    clean = lambda s: s.replace("**", "")
    missing = {g["slug"] for g in gs} - set(GUESS)
    if missing: print(f"path_game.py: left out of the game until they have a line: {', '.join(sorted(missing))}")
    out = []
    for g in gs:
        if g["slug"] in missing: continue
        stops = P[g["slug"]]["stops"]; a, wrong = GUESS[g["slug"]]
        out.append(dict(name=g["name"], href=f'guests/{g["slug"]}.html', family=bool(g["family"]), a=a, x=wrong,
                        stops=[[clean(s[2]), clean(s[3])] for s in stops if s[0] != "today"], today=clean(stops[-1][2]), line=clean(stops[-1][3])))
    return out
