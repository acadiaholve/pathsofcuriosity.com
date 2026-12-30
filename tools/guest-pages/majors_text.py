"""Reads the short words on each page of the majors guide (majors/short/*.txt) and checks them.

Each major starts with @its-name. Then, one per line:
  a|, b| or p|   a task and why (done by AI, by both or by a person): three of these
  arg|           question|side one|why|side two|why|last word
  fit|           three things a student might like
  try|           title|what to do|link words|which link in "Try this for free" in majors/*.md (from 0)
  pick|, order|, num| or the name of a game in js/majors.js, then its question and answers
  say|           guest page name|quote, word for word|who they are
  near|          four majors to try next
  pay|           which rows of the careers table to show (the first four if left out)
Facts, sources and pay come from majors/*.md, so change both. The build stops if a number in the short words is not in the long ones.
"""
import html, json, pathlib, random, re, sys
HERE = pathlib.Path(__file__).resolve().parent / "majors"
ROOT = HERE.parents[2]

# Careers with a page in our career library
CAR={'Registered nurse':'registered-nurse','Physician assistant':'physician-assistant','Medical or health services manager':'hospital-manager','Epidemiologist':'epidemiologist','Respiratory therapist':'respiratory-therapist','Veterinarian':'veterinarian','Software developer':'software-developer','Computer and information research scientist':'computer-scientist','Information security analyst':'information-security-analyst','High school teacher':'high-school-teacher','College professor':'college-professor','Physicist':'physicist','Astronomer':'astronomer','Electrical engineer':'electrical-engineer','Bioengineer or biomedical engineer':'biomedical-engineer','Chemical engineer':'chemical-engineer','Loan officer':'bank-loan-officer','Economist':'economist','Lawyer':'lawyer','Writer or author':'writer','Clinical or counseling psychologist':'clinical-psychologist','School or career counselor':'school-counselor','News analyst, reporter or journalist':'journalist','Financial or investment analyst':'financial-analyst','Management analyst':'management-consultant','Project management specialist':'project-manager','Farmer, rancher or agricultural manager':'farmer','Computer and information systems manager':'chief-information-officer'}
# Year 1 episodes: short title, minutes
EP={'christopher-longhurst':('Can AI make doctors more human?',24),'julia-adler-milstein':('Can humans really supervise AI in medicine?',19),'gabriel-wardi':('How AI spots sepsis before it’s too late',32),'natalie-pageler':('Designing AI for kids’ health',31),'erin-holve':('Your medical privacy in the age of AI',33),'mayank-goel':('Can your earbuds check your health?',20),'nathan-wessler':('Your rights when AI is watching',38),'veena-dubal':('When your boss is an algorithm',39),'maura-grossman':('How courts use AI to find evidence',35),'ramesh-srinivasan':('Who really controls the internet?',44),'clarence-okoh':('How do you fight a machine’s decision?',38),'jennifer-leonard':('What will lawyers do if AI can argue?',41),'syon-bhanot':('Can a tiny nudge change millions of choices?',45),'aaron-klein':('Is AI deciding who gets a loan?',51),'alex-rosenblat':('When an app becomes your manager',33),'jathan-sadowski':('Who holds the power in a smart city?',52),'kentaro-toyama':('Can technology fix poverty?',25),'berkeley-dietvorst':('Why don’t we trust algorithms?',37),'daniel-whiteson':('Hunting new particles at CERN with AI',34),'artemis-spyrou':('Where does gold come from?',35),'michael-zevin':('What happens when black holes collide?',30),'brian-oshea':('How do you simulate the universe?',34),'noah-kurinsky':('Hunting for dark matter',27),'shohini-ghose':('Can quantum physics power the next computers?',44)}
NAMES={'syon-bhanot':'Dr. Syon Bhanot','aaron-klein':'Aaron Klein','nathan-wessler':'Nathan Wessler','clarence-okoh':'Clarence Okoh','jennifer-leonard':'Jennifer Leonard','brian-oshea':'Dr. Brian O’Shea'}
# Which episodes fit which major. Add new ones here.
HEAR=dict(l.split(':') for l in '''nursing:natalie-pageler gabriel-wardi
health-sciences:gabriel-wardi
public-health:erin-holve
health-care-administration:julia-adler-milstein christopher-longhurst
health-information-and-informatics:natalie-pageler julia-adler-milstein
respiratory-care:natalie-pageler gabriel-wardi
agribusiness:jathan-sadowski
computer-science:mayank-goel brian-oshea
mathematics:shohini-ghose
chemistry:artemis-spyrou
cybersecurity:nathan-wessler
information-science:kentaro-toyama ramesh-srinivasan
physics:noah-kurinsky daniel-whiteson artemis-spyrou
statistics:syon-bhanot
data-science-and-analytics:noah-kurinsky berkeley-dietvorst
software-engineering:brian-oshea
astronomy-and-astrophysics:michael-zevin brian-oshea
human-computer-interaction:kentaro-toyama mayank-goel
artificial-intelligence:shohini-ghose kentaro-toyama
mechanical-engineering:noah-kurinsky
electrical-engineering:noah-kurinsky shohini-ghose
computer-engineering:shohini-ghose
biomedical-engineering:mayank-goel gabriel-wardi
industrial-engineering:christopher-longhurst
urban-planning:jathan-sadowski
materials-science-and-engineering:noah-kurinsky
robotics-and-mechatronics:mayank-goel
business-administration:berkeley-dietvorst
finance:aaron-klein
marketing:berkeley-dietvorst syon-bhanot
human-resources:clarence-okoh veena-dubal
psychology:maura-grossman berkeley-dietvorst
criminal-justice-and-criminology:nathan-wessler clarence-okoh
political-science:ramesh-srinivasan nathan-wessler
economics:syon-bhanot aaron-klein
sociology:alex-rosenblat veena-dubal
social-work:kentaro-toyama
anthropology:alex-rosenblat ramesh-srinivasan
international-relations:ramesh-srinivasan kentaro-toyama
legal-studies:maura-grossman jennifer-leonard
public-policy-and-administration:erin-holve aaron-klein
cognitive-science:berkeley-dietvorst
forensic-science:maura-grossman
english-literature-and-writing:jennifer-leonard
history:jathan-sadowski
philosophy:jathan-sadowski kentaro-toyama
ethnic-and-gender-studies:clarence-okoh ramesh-srinivasan
communication-and-media-studies:ramesh-srinivasan
journalism:ramesh-srinivasan alex-rosenblat'''.split('\n'))
# 2027 episodes. Each says "Coming" until its links are in site_data.py and its guest page is built; then it turns into a link by itself.
SOON = {
    "maxwell-libbrecht": dict(name="Dr. Maxwell Libbrecht", title="Can AI read your DNA?", mins=34, majors="bioinformatics biology biochemistry-and-molecular-biology computer-science"),
    "elodie-mandel-briefer": dict(name="Dr. Elodie Mandel-Briefer", title="Can AI tell how animals feel?", mins=28, majors="animal-and-veterinary-science biology forestry-wildlife-and-natural-resources linguistics"),
    "kate-adamala": dict(name="Dr. Kate Adamala", title="Can we build life from scratch?", mins=33, majors="biochemistry-and-molecular-biology microbiology biology chemistry"),
}
def coming(slug):
    """The release date in words, or None once the episode is out."""
    from site_data import next_episodes
    import datetime
    e = next(x for x in next_episodes() if slug.replace("-", " ") in x["guest"].lower().replace("-", " "))
    if e["listen"] and (ROOT / "guests" / f"{slug}.html").exists(): return None
    d = datetime.date.fromisoformat(e["release"]); return f"{d:%B} {d.day}"

def who(slug):
    name = NAMES.get(slug) or "Dr. " + " ".join(w.capitalize() for w in slug.split("-", 1)).replace("Adler-milstein", "Adler-Milstein")
    return {"erin-holve": "the hosts\u2019 aunt, ", "christopher-longhurst": "the hosts\u2019 uncle, "}.get(slug, "") + name

def hear(major, said=None):
    """-> [guest, name, title, minutes, date or None]"""
    l = HEAR.get(major, "").split()
    if said and said not in l: sys.exit(f"majors: {major} quotes {said} but doesn't list the episode")
    return [[x, who(x), *EP[x], None] for x in l] + [[k, v["name"], v["title"], v["mins"], coming(k)] for k, v in SOON.items() if major in v["majors"].split()]

LK = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")
cap=lambda x:x[0].upper()+x[1:]
def pay(sec,idx):
    rows=[[c.strip() for c in l.strip('| \n').split('|')] for l in next(v for k,v in sec.items() if k.startswith('Careers')).split('\n') if l.startswith('| [')or(l.startswith('| ') and '$' in l)]
    P=[];S=[]
    for n,i in enumerate(idx):
        if i>len(rows):continue
        c,p,o,sch=rows[i-1];m=LK.search(c);name=m[1] if m else c
        num=re.search(r'\$([\d,]+)',p);num=int(num[1].replace(',','')) if num else 0
        g=re.search(r'([\d.]+)% (growth|decline)',o)
        o2=(f"{g[1]}% {'more' if g[2]=='growth' else 'fewer'} jobs" if g else 'About as many jobs')+(' by 2035' if n==0 else '')
        if not g: assert re.search('[Ll]ittle|0%',o),(name,o)
        P.append([name,num,sch.rstrip('.')+'. '+o2+'.']+([CAR[name]] if name in CAR else []))
        if not num: P[-1][2]+=' '+re.sub(r'\[|\]\([^)]*\)','',p).rstrip('.')+'.' if 'hour' in p else ''
        if m:S.append(['Pay and outlook: '+name[0].lower()+name[1:],m[2]])
    return P,S
def sources(sec):
    S=[];seen=set()
    for k,v in sec.items():
        if not k.startswith(('How AI','Where exp','What still')):continue
        for l in v.split('\n'):
            ld=re.match(r'- \*\*(.+?)\*\*',l);ld=re.sub(r'\[|\]\([^)]*\)','',ld[1]).rstrip('.,:') if ld else ''
            body=re.sub(r'^- \*\*.+?\*\*','',l)
            for a,u in LK.findall(body):
                if u in seen or 'pathsofcuriosity.com' in u: continue
                seen.add(u);lab=(ld+(' ' if ld.endswith('?') else ': ')+a) if ld else cap(a)
                if 'onetonline' in u or 'mynextmove' in u: lab='What they do: '+a
                S.append([lab,u]+(['Not yet reviewed by other scientists when we read it.'] if re.search('not been reviewed',l) else []))
    return S
# The schooling words in the careers tables, as a sentence a student can read without a key.
_B, _M, _D, _P, _A = "a bachelor\u2019s degree (about 4 years)", "a master\u2019s degree (about 6 years in all)", "a doctorate (often 7 or more years in all)", "a doctorate or professional degree (often 7 or more years in all)", "an associate degree (about 2 years)"
SCHOOL = {
    "Bachelor\u2019s": f"Usually needs {_B}.", "Master\u2019s": f"Usually needs {_M}.", "Doctorate": f"Usually needs {_D}.", "Doctorate or professional degree": f"Usually needs {_P}.", "Associate degree": f"Usually needs {_A}.",
    "Associate degree or certificate": f"Usually needs {_A} or a certificate.", "Associate or bachelor\u2019s, and usually a license": "Usually needs an associate or bachelor\u2019s degree (2 to 4 years) and a license.",
    "Bachelor\u2019s and a license": f"Usually needs {_B} and a license.", "Bachelor\u2019s and a state license": f"Usually needs {_B} and a state license.", "Bachelor\u2019s or associate degree, and a license": "Usually needs an associate or bachelor\u2019s degree (2 to 4 years) and a license.",
    "Two- or four-year degree and a license": "Usually needs a two- or four-year degree and a license.", "Bachelor\u2019s or higher, and usually a license": f"Usually needs at least {_B}, and often a license.",
    "Bachelor\u2019s or master\u2019s, and a license": "Usually needs a bachelor\u2019s or master\u2019s degree (4 to 6 years) and a license.", "Bachelor\u2019s plus experience": f"Usually needs {_B} and work experience.",
    "Bachelor\u2019s, and some states need a license": f"Usually needs {_B}. Some states also need a license.", "Bachelor\u2019s, flight training and licenses": f"Usually needs {_B}, flight training and licenses.",
    "Certificate after high school": "Usually needs a certificate after high school.", "Certificate": "Usually needs a certificate after high school.", "Doctorate and a license": f"Usually needs {_D} and a license.", "Doctorate and license": f"Usually needs {_D} and a license.",
    "Flight training": "Needs flight training.", "High school diploma": "Usually needs a high school diploma.", "High school diploma or more, plus experience": "Usually needs a high school diploma or more, plus work experience.",
    "Master\u2019s and a license": f"Usually needs {_M} and a license.", "Master\u2019s and usually a license": f"Usually needs {_M}, and often a license.", "Master\u2019s plus experience": f"Usually needs {_M} and work experience.",
    "Master\u2019s; public schools need a state credential": f"Usually needs {_M}. Public schools also need a state license.", "Usually a master\u2019s; mental health counselors need a license": f"Usually needs {_M}. Mental health counselors also need a license.",
    "No set schooling": "No set schooling.", "Police experience": "Usually needs police experience.", "Professional degree and a license": "Usually needs a professional degree (often 7 or more years in all) and a license.",
    "Some college": "Usually needs some college, but not a degree.", "Special federal training": "Needs special federal training.", "Varies, from a diploma to a bachelor\u2019s": "Schooling varies, from a high school diploma to a bachelor\u2019s degree.",
}
def plain(note):
    """"Bachelor's. 21% more jobs." -> [the schooling, the change in jobs, anything else], in whole sentences"""
    m = re.match(r"(.+?)\. (?:([\d.]+)% (more|fewer) jobs|About as many jobs)(?: by 2035)?\.(?: (.+))?$", note)
    if not m or m[1] not in SCHOOL: sys.exit(f"majors: add schooling words to SCHOOL in majors_text.py for: {note}")
    n = float(m[2] or 0)
    if m[3] == "more": jobs = f"The number of jobs is expected to grow {m[2]}% by 2035, {'much faster than' if n >= 7 else 'faster than' if n >= 5 else 'about' if n >= 3 else 'slower than'} average."
    elif m[3]: jobs = f"The number of jobs is expected to shrink {m[2]}% by 2035."
    else: jobs = "The number of jobs is expected to stay about the same through 2035."
    return [SCHOOL[m[1]], jobs, m[4] or ""]

def load(majors):
    """majors: slug -> {name, sec, raw} from majors.py. -> slug -> everything on the page"""
    M = json.loads((HERE / "first.json").read_text(encoding="utf-8")); bad = []
    tr = " ".join(f.read_text(encoding="utf-8") for f in sorted((ROOT / "transcripts").glob("*.html")))
    norm = lambda t: re.sub(r"[^a-z0-9]+", "", html.unescape(re.sub(r"<[^>]+>", "", t)).lower())
    tr = norm(tr)
    for f in sorted((HERE / "short").glob("*.txt")):
        for b in re.split(r"^@", f.read_text(encoding="utf-8"), flags=re.M)[1:]:
            g, b = b.split("\n", 1); g = g.strip(); sec = majors[g]["sec"]; raw = LK.sub(r"\1", majors[g]["raw"]); m = dict(q=[]); p = [1, 2, 3, 4]
            for l in b.strip().split("\n"):
                k, *x = l.split("|")
                if k in ("a", "b", "p"): m["q"].append([x[0], k, x[1]])
                elif k == "arg": m["arg"] = [x[0], x[1:3], x[3:5], x[5]]
                elif k in ("fit", "near"): m[k] = x
                elif k == "pay": p = list(map(int, x))
                elif k == "say": m["say"] = [x[1], x[0], who(x[0]).split(", ")[-1], x[2]]
                elif k == "try":
                    m["tt"], m["tp"] = x[:2]
                    if len(x) > 2: a, u = LK.findall(sec["Try this for free"])[int(x[3])]; m["link"] = [x[2], u]; more = [[cap(a), u]]
                    else: more = []
                elif k == "pick": m["toy"] = "pick"; m["td"] = [x[0], [[o.lstrip("*").split("=", 1)[0], int(o[0] == "*"), o.split("=", 1)[1]] for o in x[1:]]]
                else: m["toy"] = k; m["td"] = x
            if len(m["q"]) != 3 or not all(k in m for k in ("arg", "fit", "near", "tt", "toy")) or len(m["near"]) != 4: sys.exit(f"majors: something is missing for {g} in {f.name}")
            m["pay"], ps = pay(sec, p); s = sources(sec); m["src"] = s + [x for x in more if x[1] not in [y[1] for y in s]] + ps
            # The same order every time, but not always the person last
            z = random.Random(g); z.shuffle(m["q"])
            if m["toy"] == "pick" and any(o[1] for o in m["td"][1]): z.shuffle(m["td"][1])
            words = " ".join([q[0] + " " + q[2] for q in m["q"]] + [m["arg"][0], *m["arg"][1], *m["arg"][2], m["arg"][3]])
            for n in set(re.findall(r"\d[\d,.]*\d|\d", words)) - OK.get(g, set()):
                if not re.search(r"(?<![\d,.])" + re.escape(n) + r"(?![\d]|,\d|\.\d)", raw): bad.append(f"{g}: {n} is not in the long text")
            M[g] = m
    for g, m in M.items():
        for r in m["pay"]: r[2] = plain(r[2])
        if "say" in m and norm(m["say"][0]) not in tr: bad.append(f"{g}: the quote is not in the transcripts")
        m["hear"] = hear(g, m["say"][1] if "say" in m else None)
        if set(m["near"]) - set(majors) or g in m["near"]: bad.append(f"{g}: check the near line")
    if set(majors) - set(M): bad.append(f"no short words for {set(majors) - set(M)}")
    if bad: sys.exit("majors: " + "\n        ".join(bad))
    return M
OK = {"architecture-and-landscape-architecture": {"1850"}}  # part of a made-up task, not a fact
