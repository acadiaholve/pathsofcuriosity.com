"""Line drawings for the covers on the Guest Bookshelf. Ours, never the publishers'.

Each function returns SVG shapes for a 100 x 80 box, drawn with thin lines in the cover's own ink.
shelf_data.py names one per book ("art"). A fill is always currentColor.
"""
import math, random

def _c(x, y, r, fill=False):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}"' + (' fill="currentColor" stroke="none"/>' if fill else "/>")
def _p(pts, close=False):
    return '<path d="M' + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + ("z" if close else "") + '"/>'
def _d(d, fill=False):
    return f'<path d="{d}"' + (' fill="currentColor" stroke="none"/>' if fill else "/>")
def _poly(cx, cy, r, n, turn=0):
    return _p([(cx + r * math.cos(math.tau * i / n + turn), cy + r * math.sin(math.tau * i / n + turn)) for i in range(n)], True)

def slice():        # the five percent of the universe we understand
    return _c(50, 40, 34) + _d("M50 40V6A34 34 0 0 1 60.5 7.7z", True)
def stars():
    r = random.Random(4)
    return "".join(_c(6 + 11 * i + r.uniform(-3, 3), 6 + 11.5 * j + r.uniform(-3, 3), r.choice([.8, .8, 1.2, 2.4]), True) for i in range(9) for j in range(7))
def ripples():
    return "".join(_c(x, 40, 6 * k) for x in (36, 64) for k in range(1, 6))
def spiral():
    return _p([(50 + t * .4 * math.cos(t * .3), 40 + t * .4 * math.sin(t * .3)) for t in range(0, 92)]) + _c(50, 40, 1.8, True)
def orbits():
    return "".join(_c(50, 40, r) for r in (8, 16, 24, 32)) + _c(50, 40, 2.6, True) + _c(66, 40, 2, True) + _c(33, 23, 2.4, True) + _c(59, 70.7, 1.8, True)
def strings():
    return "".join(_p([(x, 40 + (30 - 6 * k) * math.sin(math.pi * x / 100) * math.sin(math.pi * x * 3 / 100 + k * .28)) for x in range(0, 101, 2)]) for k in range(6))
def star_tiles():
    return "".join(_poly(x, y, 15.5, 4, t) for x in (19, 50, 81) for y in (24, 55) for t in (0, math.pi / 4))
def cone():
    return "".join(f'<ellipse cx="{8 + 12 * k}" cy="40" rx="{1 + .9 * k:.1f}" ry="{2 + 34 * (k / 7) ** .6:.1f}"/>' for k in range(8)) + _c(4, 40, 1.8, True)
def constellation():
    pts = [(8, 58), (26, 36), (44, 46), (60, 20), (80, 28), (92, 10)]
    return _p(pts) + _p([(44, 46), (58, 66), (84, 60)]) + "".join(_c(x, y, 2.4, True) for x, y in pts + [(58, 66), (84, 60)])
def scarce():
    full = {(1, 3), (4, 1), (7, 4)}
    return "".join(_c(9 + 10.2 * i, 10 + 12 * j, 2.8, (i, j) in full) for i in range(9) for j in range(6))
def tree():
    out = []
    def grow(x, y, w, n):
        if n == 0: return
        for s in (-1, 1):
            out.append(_d(f"M{x:.1f} {y:.1f}V{y - 8:.1f}H{x + s * w:.1f}V{y - 16:.1f}")); grow(x + s * w, y - 16, w / 2, n - 1)
    grow(50, 74, 24, 4)
    return "".join(out)
def stray():
    return "".join(_p([(4, y), (96, y)]) for y in (12, 22, 32, 52, 62)) + _d("M4 42H42C58 42 56 72 72 72S84 58 96 56")
def fall():
    return _p([(4, 58), (18, 46), (28, 50), (44, 24), (54, 30), (64, 10), (74, 44), (80, 40), (96, 72)]) + _p([(4, 74), (96, 74)]) + _c(64, 10, 2.6, True)
def route():
    return "".join(_p([(x, 4), (x, 76)]) for x in (14, 38, 62, 86)) + "".join(_p([(2, y), (98, y)]) for y in (16, 40, 64)) + '<path stroke-width="3" d="M14 64H38V40H62V16H86"/>' + _c(14, 64, 4, True) + _c(86, 16, 4, True)
def signal():
    return "".join(_d(f"M{50 - r * .77:.1f} {62 - r * .64:.1f}A{r} {r} 0 0 1 {50 + r * .77:.1f} {62 - r * .64:.1f}") for r in (14, 26, 38, 50)) + _c(50, 62, 3.4, True)
def gear():
    pts = []
    for i in range(12):
        for a, r in ((-.17, 26), (-.11, 33), (.11, 33), (.17, 26)):
            t = math.tau * i / 12 + a; pts.append((50 + r * math.cos(t), 40 + r * math.sin(t)))
    return _p(pts, True) + _c(50, 40, 17) + _c(50, 40, 4)
def odd_one():
    return "".join(f'<rect x="{10 + 17 * i}" y="{8 + 17 * j}" width="12" height="12"' + (f' transform="rotate(28 {16 + 17 * i} {14 + 17 * j})" fill="currentColor"/>' if (i, j) == (3, 2) else "/>") for i in range(5) for j in range(4))
def net():
    f = lambda x, y: y + 16 * math.exp(-((x - 50) ** 2) / 420) * (1 - abs(y - 32) / 60)
    return "".join(_p([(x, f(x, y)) for x in range(4, 97, 4)]) for y in (8, 20, 32, 44, 56)) + "".join(_p([(x, f(x, y)) for y in (8, 20, 32, 44, 56)]) for x in range(4, 97, 12))
def pointer():
    return "".join(_c(42, 30, r) for r in (9, 18, 27)) + _d("M42 30L46.500 58L53 50.500L61 63L66 60L58.500 47.500L68 45.500z", True)
def globe():
    return _c(50, 40, 33) + "".join(f'<ellipse cx="50" cy="40" rx="{r}" ry="33"/>' for r in (11, 23)) + _d("M50 7V73M17 40H83M21.500 23.500H78.500M21.500 56.500H78.500")
def broken_link():
    return "".join(_c(x, y, 5) for x, y in ((14, 40), (38, 16), (38, 64), (66, 40), (88, 18), (88, 62))) + _d("M17.500 36.500L34.500 19.500M17.500 43.500L34.500 60.500M69.700 36.700L84.300 21.500M69.700 43.500L84.300 58.500") + '<path stroke-dasharray="2 4" d="M43 20L61 37M43 60L61 43"/>'
def ridges():
    return "".join(_p([(x, 18 + 13 * k - (13 - k) * math.sin(x / (13 + 2 * k) + k * 1.7) * .8) for x in range(0, 101, 3)]) for k in range(5))
def bars():
    r = random.Random(9); x, out = 4, ""
    while x < 94:
        w = r.choice([1, 1, 2, 3.5]); out += f'<rect x="{x:.1f}" y="6" width="{w}" height="{68 - max(0, x - 40) * .9:.1f}" fill="currentColor" stroke="none"/>'; x += w + r.choice([2, 3, 4])
    return out
def sunrise():
    return _d("M24 58A26 26 0 0 1 76 58") + _p([(4, 58), (96, 58)]) + _p([(16, 66), (84, 66)]) + _p([(30, 74), (70, 74)]) + "".join(_p([(50 + 33 * math.cos(a), 58 - 33 * math.sin(a)), (50 + 44 * math.cos(a), 58 - 44 * math.sin(a))]) for a in [math.pi * k / 10 for k in range(1, 10)])
def fault():
    return "".join(_p([(4, y), (45 + y * .12, y - 5)]) + _p([(51 + y * .12, y + 6), (96, y + 1)]) for y in (14, 25, 36, 47, 58, 69)) + _p([(47, 2), (57, 78)])
def overlap():
    return _c(37, 40, 25) + _c(63, 40, 25) + "".join(_p([(50 - w, y), (50 + w, y)]) for y in range(21, 61, 4) if (w := math.sqrt(max(0, 625 - (y - 40) ** 2)) - 13) > 0)
def diverge():
    return "".join(_d(f"M4 {62 - k}C40 {60 - k} 56 {56 - 4 * k} 96 {60 - 13 * k}") for k in range(5)) + _p([(4, 74), (96, 74)])
def blocks():
    return "".join(_d(f"M{50} {y}L{80} {y + 11}L50 {y + 22}L20 {y + 11}z") for y in (6, 24, 42)) + _d("M20 53V60L50 71L80 60V53")

def wave(seed):
    """A podcast: one line of sound."""
    r = random.Random(seed); n = 25
    return "".join(_p([(4 + 92 * i / (n - 1), 20 - h), (4 + 92 * i / (n - 1), 20 + h)]) for i in range(n) for h in [2 + 15 * r.random() * math.sin(math.pi * (i + .7) / (n + .4))])
