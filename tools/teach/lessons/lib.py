"""Shared parts of the interview lessons: reading transcripts, checking quotes and laying out each handout.
A handout is a list of blocks. html_out.py turns blocks into a page for the PDF and word_out.py turns them into Word."""
import importlib, json, math, pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[2]
GP = REPO/"tools/guest-pages"
sys.path.insert(0, str(GP))
from standards import BANK
from lib_blocks import grid, light, q

SERIES = {1: "Mind, Body & Living Systems", 2: "Power, Law & Civic Life", 3: "Data, Behavior & Human Systems", 4: "Science & Discovery"}
GUESTS = {g["slug"]: g for q in (1, 2, 3, 4) for g in importlib.import_module(f"guests_q{q}").G}
LESSONS = [L for q in (1, 2, 3, 4) if (HERE/f"q{q}.py").exists() for L in importlib.import_module(f"q{q}").LESSONS]
for L in LESSONS:
    g = GUESTS[L["slug"]]; L["g"] = g; L["q"], L["ep"] = g["q"], g["ep"]; L["short"] = g["short"]; L["he"] = g["he"]
TIMES = json.loads((HERE/"times.json").read_text()) if (HERE/"times.json").exists() else {}
EPISODES = {(e["q"], e["ep"]): e for e in json.loads((GP/"episodes.json").read_text()) if isinstance(e["ep"], int)}

norm = lambda s: s.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')
words_of = lambda s: re.findall(r"[a-z0-9]+", norm(s).lower().replace("'", ""))
TURN = re.compile(r"^((?:Dr|Mr|Ms)\. [A-Z][\w'\u2019-]+|Acadia)(?: \[(\d+):(\d\d)\])?: ")

def turns(L):
    """[(speaker, start in seconds, [paragraphs])] for the interview itself."""
    f = GP/"transcripts"/f"q{L['q']}-{L['ep']:02d}-{L['slug']}.txt"
    out = []
    for line in f.read_text(encoding="utf-8").split("[Interview]")[1].split("[Outro]")[0].splitlines():
        line = line.strip()
        if not line: continue
        m = TURN.match(line)
        if m: out.append((m[1], int(m[2])*60+int(m[3]) if m[2] else None, [line[m.end():]]))
        else: out[-1][2].append(line)
    return out

def clip_text(L, first, last):
    """The turns between two phrases, cut at those phrases."""
    out = []; on = False
    for who, at, paras in turns(L):
        got = []
        for p in paras:
            n = norm(p); a, b = 0, len(p)
            if not on:
                if norm(first) not in n: continue
                on = True; a = n.index(norm(first))
            if norm(last) in n[a:]:
                b = n.index(norm(last), a)+len(last)
                while b < len(p) and p[b] in ".?!,\"\u201d": b += 1
                got.append(p[a:b]); out.append((who, got)); return out
            got.append(p[a:b])
        if got: out.append((who, got))
    sys.exit(f"{L['slug']}: clip not found: {first} ... {last}")

def check(L):
    t = norm(" ".join(p for _, _, ps in turns(L) for p in ps))
    for title, quote, *_ in L["talk"]:
        for part in quote.split("…"):
            for bit in re.split(r"\[[^\]]*\]", part):
                bit = norm(bit).strip()
                if bit and bit not in t: sys.exit(f"{L['slug']}: not word for word: {bit}")
    # anything else in quotation marks that is credited to the guest is listed so a person can check it
    loose = []
    def walk(x):
        if isinstance(x, str):
            for m in re.findall(r'"([^"]{12,})"', norm(x)):
                if m.rstrip(".,?!") not in t: loose.append(m)
        elif isinstance(x, (list, tuple)): [walk(y) for y in x]
        elif isinstance(x, dict): [walk(v) for k, v in x.items() if k not in ("g", "talk", "opener", "starters", "sources")]
    walk({k: v for k, v in L.items()})
    return loose

clock = lambda s: f"{s//60}:{s%60:02d}"
def video(L, start):
    import clip_guide
    urls = [x if isinstance(x, str) else x[0] for x in EPISODES[(L["q"], L["ep"])]["links"]]
    return clip_guide.video({"listen": {"YouTube": next(u for u in urls if "youtube" in u)}}, start)
site = lambda L, d, src="": f"https://pathsofcuriosity.com/{d}/{L['slug']}.html{src}"

# ---- blocks -------------------------------------------------------------------------------------------------

def top(L, label, sub=False):
    g = L["g"]; b = [("top", f"Teach This · {label}", f"Year 1 · Q{L['q']} · Episode {L['ep']} · {SERIES[L['q']]}", L["title"], L["sub"] if sub else "",
        f"With {g['name']}, {L.get('role') or g['role_short']}")]
    return b

def length(clip):
    n = max(1, round((clip[1]-clip[0])/60)); return f"{n} minute" + "s"*(n > 1)

def plan_minutes(L):
    d = [b-a for a, b in TIMES[L["slug"]]["clips"]]
    m = [math.ceil((x+15)/60) for x in d]
    def plan(total, clips, work, write):
        later = sum(m[1:clips])+2 if clips > 1 else 0
        talk = total-4-(m[0]+2)-work-later-write-2
        while talk > 9 and work < 16: work += 1; talk -= 1
        while talk > 9 and write < 12: write += 1; talk -= 1
        while talk < 6 and work > L.get("work_min", 11): work -= 1; talk += 1
        if talk < 5: sys.exit(f"{L['slug']}: only {talk} minutes left to talk in the {total}-minute plan; shorten a clip")
        out, at = [], 0
        for x in (4, m[0]+2, work, later, talk, write, 2): out.append((at, at+x)); at += x
        assert at == total; return out
    return m, plan(50, len(d), 12, 9), plan(45, 2, 12, 8)

def teacher(L):
    s, he = L["short"], L["he"]; m, p50, p45 = plan_minutes(L); T = TIMES[L["slug"]]; ev = L["ev"]
    His = "his" if he == "he" else "her"
    b = top(L, "Lesson plan", True)
    b += [("links", [("Listen", site(L, "guests")), ("Read", site(L, "transcripts"))]),
          ("facts", [("Grades", "9 to 12"), ("Time", "One class, 50 or 45 minutes"), ("Fits", L["fits"]), ("Cost", "Free, no account")]),
          ("h2", "The big question"), ("p", L["big"]),
          ("h2", "By the end, students can"), ("ul", L["can"]),
          ("h2", "What you need"),
          ("ul", ["The student worksheet, one per student. It fits on two sheets printed on both sides, and the last page is an optional extra."] + L.get("need", []) +
                 ["A way to play the episode on YouTube, Spotify or Apple Podcasts, or copies of the clip transcript if you can't play audio.",
                  f"Optional: the {s} Path Finder card and career map, from pathsofcuriosity.com/teach-this."])]
    if L.get("warn"): b.append(("box", "**Before you play it.** " + L["warn"]))
    if L["g"].get("family"): b.append(("small", f"{L['g']['family'].replace('our', 'the hosts’')} We say so on our site and in this lesson."))
    rows = [["Clip", "Start", "Stop", "Starts with", "Stops after"]]
    for i, ((a, z), (first, last)) in enumerate(zip(T["clips"], L["clips"]), 1):
        rows.append([f"**{i}**", ("link", clock(a), video(L, a)), clock(z), "“" + tidy(first) + "”", "“" + tidy(last) + "”"])
    n = len(L["clips"])
    b += [("h2", f"The {['', 'one', 'two', 'three'][n]} clips"), light(rows, [8, 10, 10, 36, 36]),
          ("small", "Each start time opens the video at that spot. Times can differ by a few seconds between players, and the wording in the recording is a little looser than the transcript."),
          ("h2", "Lesson steps")]
    span = lambda x: f"{x[0]} to {x[1]}"
    do = [f"**Ask.** {L['opener']}",
          f"**Play clip 1.** Read the Part 1 questions together first. The clip is about {length(T['clips'][0])}. Students finish Part 1 when it ends.",
          f"**Work it out.** {L['work_how']}",
          f"**Play clips 2 and 3.** Students fill in Part 3. Pause for a minute after each clip so they can write. In the 45-minute plan, skip clip 3 and the last row of the table.",
          "**Talk.** Choose one or two questions from the discussion guide. Pairs talk first, then the whole class.",
          "**Write.** Students write the Part 4 paragraph on their own. Collect it as the exit ticket.",
          f"**Look ahead.** Read “How {he} got here” together. Students finish the last two lines in class or at home."]
    b += [light([["50 min", "45 min", "Do this"]] + [[f"**{span(x)}**", span(y), d] for x, y, d in zip(p50, p45, do)], [12, 12, 76])]
    from teach_this import MINUTES
    b += [("h2", "Make it fit your class"), ("ul", [
        f"**Only 20 minutes:** play clip 1, do Part 2, and end with discussion question {L['short_q']}.",
        f"**More support:** give students the clip transcript, fill in the first row or question together, and offer these starters: {L['starters']}",
        "**More challenge:** hand out the last page of the worksheet.",
        f"**Homework version:** assign the full episode ({MINUTES[(L['q'], L['ep'])]} minutes) with the Listening Sheet, then start class at Part 2.",
        "**Absent students or a substitute:** the clip transcript and worksheet work without any audio."]),
        ("h2", "How to score the paragraph"),
        light([["", "Got it (3)", "Almost (2)", "Not yet (1)"],
               ["**Claim**", L["claim"], "Has a view, but it is hard to pin down", "No clear view"],
               ["**Evidence**", f"Uses one detail from the interview and one {ev} from Part 2", "Uses only one of the two", "Uses neither"],
               ["**Other side**", "Names a fair reason someone might disagree and answers it", "Names a reason but does not answer it", "Leaves it out"]], [14, 34, 28, 24])]
    b += [("break",)] + top(L, "Discussion guide") + [("p", "Pick one or two. Each question comes with a line from the interview and the time it is said, so you can play it or read it out.")]
    for i, ((title, quote, ask, hear), at) in enumerate(zip(L["talk"], T["quotes"]), 1):
        b.append(("talk", i, title, "“" + tidy(quote).replace("“", "‘").replace("”", "’") + "”", f"{s}, about {clock(at)}", ask, hear))
    b += [("h2", "Facts to have ready"), ("ul", L["facts"]), ("small", "Sources: " + " · ".join(L["sources"])),
          ("h2", "If students ask"), ("ul", [f"**“{a}”** {c}" for a, c in L["ifask"]])]
    if L.get("note"): b.append(("box", L["note"]))
    b += [("break",)] + top(L, "Answer key") + [("h2", "Part 1"), ("ol", [a for _, _, a in L["p1"]]), ("h2", "Part 2")] + L["ans2"]
    b += [("h2", "Part 3"), ("ul", [f"**{r}{'' if r.endswith("?") else ":"}** {a}" for r, a in L["p3"]]),
          ("h2", "Part 4: one good answer (others can earn full points too)"), ("p", L["sample"]), ("h2", "Extra page")] + L["ansx"]
    b += [("h2", "Standards"), ("p", "Each code is matched to the part of the lesson where students do the work. The descriptions are short summaries in our words, so use the official documents for the full text.")]
    std = [("sl1", "Discussion"), ("sl3", "Part 3, discussion"), ("whst1", "Part 4")] + L["std"] + [("asca", "Part 4, next step")]
    b.append(light([["Standard", "In short", "Where"]] + [[f"**{BANK[k][0]}**  \n{BANK[k][1]}", BANK[k][2], w] for k, w in std], [38, 40, 22]))
    if any("(+)" in BANK[k][1] for k, _ in std): b.append(("small", "(+) marks math that Common Core sets for students taking advanced courses."))
    if any(k.startswith("ngss") for k, _ in std): b.append(("small", L.get("ngss_note", "We list NGSS practices only. The lesson doesn't fully teach any one NGSS performance expectation, so we don't claim one.")))
    return b

def tidy(s): return s.strip()

def student(L):
    s, he = L["short"], L["he"]; T = TIMES[L["slug"]]["clips"]
    span = lambda c: f"from {clock(c[0])} to {clock(c[1])}"
    b = top(L, "Student worksheet") + [("fields", [("Name", 52), ("Date", 24), ("Class", 24)]),
        ("box", "**Words you'll hear.** " + " ".join(f"**{w}:** {d}" for w, d in L["words"])),
        ("h2", "Part 1. Listen: " + L["p1t"]), ("small", f"Clip 1, {span(T[0])}")]
    b += [q(f"{i}. {t}", n) for i, (t, n, _) in enumerate(L["p1"], 1)]
    b += [("h2", "Part 2. Work it out: " + L["p2t"])] + L["p2"]
    b += [("h2", "Part 3. Listen: " + L["p3t"]), ("small", "Clip 2, " + span(T[1]) + (", and clip 3, " + span(T[2]) if len(T) > 2 else "")),
          grid([[L["p3head"][0], L["p3head"][1]]] + [[f"**{r}**", ""] for r, _ in L["p3"]], [36, 64], h=54),
          ("break",), ("h2", "Part 4. Make your case"), ("p", L["p4"] + " Write one paragraph."),
          ("ul", [L["p4say"], f"Use one thing {s} says.", f"Use one {L['ev']} from Part 2.", "Give a reason someone might disagree, and answer it."]), ("lines", 12),
          ("h2", f"How {he} got here"), ("p", L["path"]), q(f"Which part of {'his' if he == 'he' else 'her'} path would you like to try, or not? Why?", 1),
          q("One thing I could do this month to learn more about a job I'm curious about:", 1),
          ("break",), ("h2", "Extra page. " + L["xt"]), ("p", "This page is optional. " + L.get("xintro", ""))] + L["x"]
    return b

def transcript(L):
    b = top(L, "Clip transcript") + [("links", [("Listen", site(L, "guests")), ("Full transcript", site(L, "transcripts"))]),
        ("p", "These are the parts of the interview used in the lesson, from the transcript on pathsofcuriosity.com. It is lightly edited, so the recording is a little different.")]
    if L.get("warn"): b.append(("box", "**Before you read.** " + L.get("warn_read", L["warn"])))
    for i, ((first, last), (a, z)) in enumerate(zip(L["clips"], TIMES[L["slug"]]["clips"]), 1):
        b += [("h2", f"Clip {i}"), ("small", f"{clock(a)} to {clock(z)}")]
        for who, ps in clip_text(L, first, last):
            b.append(("who", "Acadia Holve" if who == "Acadia" else who)); b += [("p", p.replace("*", "")) for p in ps]
    if L.get("fixnote"): b.append(("box", L["fixnote"]))
    return b

DOCS = {"teacher-pack": ("Teacher pack", teacher), "student-worksheet": ("Student worksheet", student), "clip-transcript": ("Clip transcript", transcript)}

def smart(s):
    """Curly quotes and apostrophes."""
    s = re.sub(r'(^|[\s(\[\u2014/\u2018])"', "\\1\u201c", s); s = s.replace('"', "\u201d")
    s = re.sub(r"(^|[\s(\[\u201c/])'(?=\w)", "\\1\u2018", s); return s.replace("'", "\u2019")
