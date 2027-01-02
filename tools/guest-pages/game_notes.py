"""How to play each game, and what it has to do with the work. The words are in game_notes.txt."""
import functools, pathlib, sys

@functools.lru_cache(None)
def _all():
    out = {}
    for n, l in enumerate((pathlib.Path(__file__).resolve().parent / "game_notes.txt").read_text(encoding="utf-8").splitlines(), 1):
        if not l.strip() or l.startswith("#"): continue
        x = l.split("|")
        if len(x) != 4 or (x[0], x[1]) in out: sys.exit(f"game_notes.txt, line {n}: needs kind|page|how|point, once for each page")
        out[x[0], x[1]] = {"how": "" if x[2] == "-" else x[2], "why": x[3]}
    return out

def note(kind, slug):
    """{"how", "why"} for a job ("job") or a major ("major")"""
    if (kind, slug) not in _all(): sys.exit(f"game_notes.txt: the game for {slug} needs a line: how to play, and the point")
    return _all()[kind, slug]
