"""Work out when every clip and quote in the lessons is said, and save it to times.json.
Usage: python3 tools/teach/lessons/find_times.py CAPTIONS_FOLDER
The captions (one .srt per interview, named q1-01-....srt) carry the real times. The lessons quote the site transcript,
which is lightly edited, so this lines the two up word by word."""
import difflib, json, pathlib, re, sys
from lib import HERE, LESSONS, norm, turns, words_of

# Clip edges set by hand after a check against the podcast's word-by-word times (Dec 25, 2026), where the caption
# lines alone cut off a word: (guest, clip number, 0 start or 1 stop) -> second.
EDGES = {("christopher-longhurst", 3, 0): 1128, ("gabriel-wardi", 1, 1): 688, ("veena-dubal", 1, 1): 1414,
         ("syon-bhanot", 1, 1): 1321, ("kentaro-toyama", 3, 1): 929, ("brian-oshea", 2, 1): 541}

def srt_words(path):
    out = []
    for block in re.split(r"\n\s*\n", path.read_text(encoding="utf-8-sig")):
        m = re.search(r"(\d+):(\d+):(\d+)[,.](\d+) --> (\d+):(\d+):(\d+)[,.](\d+)\s*\n(.*)", block, re.S)
        if not m: continue
        g = [int(x) for x in m.groups()[:8]]
        a, b = g[0]*3600+g[1]*60+g[2]+g[3]/1000, g[4]*3600+g[5]*60+g[6]+g[7]/1000
        w = words_of(re.sub(r"^((Dr|Mr|Ms)\. [\w\u2019'-]+|[A-Z][a-z]+)( [A-Z][\w\u2019'-]+)?:", "", m[9]))
        out += [(x, a+(b-a)*i/len(w), a+(b-a)*(i+1)/len(w)) for i, x in enumerate(w)]
    return out

def main(folder):
    result = {}
    for L in LESSONS:
        cap = next(pathlib.Path(folder).glob(f"q{L['q']}-{L['ep']:02d}-*.srt"))
        spoken = srt_words(cap)
        text = []; 
        for who, at, paras in turns(L): text += [w for p in paras for w in words_of(p)]
        sm = difflib.SequenceMatcher(None, text, [s[0] for s in spoken], autojunk=False)
        at = {}
        for a, b, n in sm.get_matching_blocks():
            for i in range(n): at[a+i] = b+i
        flat = norm(" ".join(p for _, _, ps in turns(L) for p in ps))
        def find(phrase, after=0):
            c = flat.find(norm(phrase), after)
            if c < 0: sys.exit(f"{L['slug']}: not in the transcript: {phrase}")
            i = len(words_of(flat[:c])); return i, i+len(words_of(phrase))-1, c
        def near(i, step):
            for k in range(12):
                if i+step*k in at: return at[i+step*k], k
            sys.exit(f"{L['slug']}: no time near word {i}: {text[i-5:i+6]}")
        clips = []
        for first, last in L["clips"]:
            i, _, c = find(first); _, j, _ = find(last, c)
            s, off1 = near(i, 1); t, off2 = near(j, -1)
            if off1 > 3 or off2 > 3: print(L["slug"], "check clip edge", first, off1, last, off2)
            clips.append([int(spoken[s][1]), int(spoken[t][2])+1])
        for (slug, n, side), second in EDGES.items():
            if slug == L["slug"]: clips[n-1][side] = second
        quotes = [int(spoken[near(find(q[1].split("…")[0].strip().strip("[]"))[0], 1)[0]][1]) for q in L["talk"]]
        result[L["slug"]] = {"clips": clips, "quotes": quotes}
    (HERE/"times.json").write_text(json.dumps(result, indent=1)+"\n")
    print(f"{len(result)} lessons timed")
if __name__ == "__main__": main(sys.argv[1])
