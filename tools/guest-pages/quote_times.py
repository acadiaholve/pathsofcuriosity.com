"""When each guest quote is said, so every quote on the site can link to that moment of the guest's video.

link(slug, words) gives (YouTube address at that second, ready for href, "M:SS"). Used by guest_quotes.py, careers.py and majors.py.
quote_times.json holds, for each answer in a transcript (by its start time), how many seconds in each part of it is said.
If an answer isn't listed yet, or its start time has changed, the link opens where the answer starts.

NEW GUEST, or a replaced recording: python3 tools/guest-pages/quote_times.py CAPTIONS_FOLDER [MORE_FOLDERS]
Captions are .srt files with the guest's last name in the file name. Times count from the start of each answer, so captions
made before a small cut elsewhere in the episode still work.
On January 2, 2027 a computer listened at every link; 33 times that were off were set by hand in quote_times.json.
"""
import difflib, functools, json, pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE / "quote_times.json"
TURN = re.compile(r"^((?:Dr|Mr|Ms)\. [A-Z][\w'\u2019-]+|Acadia|Alora)(?: \[(\d+):(\d\d)\])?: ")
norm = lambda s: s.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')
words_of = lambda s: re.findall(r"[a-z0-9]+", norm(s).lower().replace("'", ""))

def turns(slug):
    """[(speaker, start in seconds, text)]"""
    out = []
    for line in next((HERE / "transcripts").glob(f"q?-??-{slug}.txt")).read_text(encoding="utf-8").splitlines():
        m = TURN.match(line.strip())
        if m: out.append([m[1], int(m[2]) * 60 + int(m[3]) if m[2] else None, line.strip()[m.end():]])
        elif out and not re.match(r"\[\w+\]$", line.strip()): out[-1][2] += " " + line.strip()
    return out

@functools.lru_cache(None)
def _data(): return json.loads(DATA.read_text()) if DATA.exists() else {}

@functools.lru_cache(None)
def _youtube():
    from site_data import episodes, next_episodes, guests
    eps = {(x["q"], x["ep"]): x for x in episodes()}
    return {g["slug"]: re.search(r"(?:v=|youtu\.be/)([\w-]+)", eps[(g["q"], g["ep"])]["listen"]["YouTube"])[1] for g in guests() if (g["q"], g["ep"]) in eps}

def second(slug, quote):
    """The second a quote starts, or stops the build if the guest didn't say exactly these words."""
    q = norm(quote)
    for who, at, text in turns(slug):
        if q in norm(text):
            if who in ("Acadia", "Alora"): sys.exit(f"quote_times.py: {who}, not the guest, said: {quote[:60]}")
            if at is None: continue
            n = len(words_of(norm(text)[:norm(text).index(q)]))
            return _sec(slug, at, n)
    sys.exit(f"quote_times.py: not word for word in {slug}'s transcript: {quote[:80]}")

def _sec(slug, at, n):
    part = [s for w, s in _data().get(slug, {}).get(str(at), []) if w <= n]
    return at + (part[-1] - 1 if part and part[-1] else 0)  # a second early, so the first word isn't cut off. A minus number: the answer starts before its time in the transcript

def near(slug, quote):
    """The same for a lightly edited quote (guest pages): found by its longest run of matching words. None if there isn't one."""
    q = words_of(quote); best = (0,)
    for who, at, text in turns(slug):
        if at is None or who in ("Acadia", "Alora"): continue
        w = words_of(text); m = difflib.SequenceMatcher(None, q, w, autojunk=False).find_longest_match(0, len(q), 0, len(w))
        best = max(best, (m.size, at, max(m.b - m.a, 0)))
    return _sec(slug, best[1], best[2]) if best[0] >= min(5, len(q)) else None

def link(slug, quote, edited=False):
    s = near(slug, quote) if edited else second(slug, quote)
    if s is None or slug not in _youtube(): return None
    return f"https://www.youtube.com/watch?v={_youtube()[slug]}&amp;t={s}s", f"{s // 60}:{s % 60:02d}"

def srt_words(path):
    out = []
    for block in re.split(r"\n\s*\n", path.read_text(encoding="utf-8-sig")):
        m = re.search(r"(\d+):(\d+):(\d+)[,.](\d+) --> (\d+):(\d+):(\d+)[,.](\d+)\s*\n(.*)", block, re.S)
        if not m: continue
        g = [int(x) for x in m.groups()[:8]]; a, b = g[0]*3600+g[1]*60+g[2]+g[3]/1000, g[4]*3600+g[5]*60+g[6]+g[7]/1000
        w = words_of(m[9]); out += [(x, a + (b - a) * i / len(w)) for i, x in enumerate(w)]
    return out

def main(folders):
    data = dict(_data())
    for f in sorted((HERE / "transcripts").glob("q?-??-*.txt")):
        slug = f.stem[6:]; last = slug.split("-", 1)[1]
        # the last folder given wins, so put corrected captions last
        caps = [c for d in folders for c in sorted(pathlib.Path(d).rglob("*.srt")) if last in c.name.lower().replace("_", "-")]
        if not caps: print("no captions for", slug); continue
        spoken = srt_words(caps[-1]); text = []; marks = []
        for who, at, t in turns(slug):
            base = len(text); ws = words_of(t); text += ws
            if at is None or who in ("Acadia", "Alora"): continue
            ends = [0]
            for s in re.finditer(r"[.?!,:;][\"\u201d]? ", t): ends.append(len(words_of(t[:s.end()])))
            marks.append((at, base, sorted({x for x in ends if x < len(ws)})))
        near = {}
        for a, b, n in difflib.SequenceMatcher(None, text, [s[0] for s in spoken], autojunk=False).get_matching_blocks():
            for i in range(n): near[a + i] = spoken[b + i][1]
        got = {}
        for at, base, ends in marks:
            zero = near.get(base) or next((near[base + k] for k in range(1, 8) if base + k in near), None)
            if zero is None: continue
            rows = [[w, int(near[base + w] - zero)] for w in ends if base + w in near]
            got[str(at)] = [r for i, r in enumerate(rows) if not i or r[1] - rows[i-1][1] >= 0]
        data[slug] = got
        print(slug, caps[-1].name, sum(map(len, got.values())), "times")
    DATA.write_text("{\n" + ",\n".join(f'"{k}": ' + json.dumps(v, separators=(",", ":")) for k, v in sorted(data.items())) + "\n}\n")

if __name__ == "__main__": main(sys.argv[1:])
