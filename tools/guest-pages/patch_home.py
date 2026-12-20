"""Home page: show the current series plus an "Explore all series" grid instead of four accordions.
Usage: python3 -I patch_home.py /path/to/repo   (run once on a fresh index.html)
"""
import pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from site_data import SERIES, YEAR, CURRENT_Q, guests

p = pathlib.Path(sys.argv[1]) / "index.html"
s = p.read_text(encoding="utf-8")

def sub1(old, new):
    global s
    assert s.count(old) == 1, old[:80]
    s = s.replace(old, new)

# 1. Section header
sub1('''      <div class="section-label" style="color:var(--cobalt);">Year 1 · 2026</div>
      <h2>All <em>Four Quarters</em></h2>
      <p style="color:#5a6482; font-size:15px; margin-top:8px;">One mini-series per quarter, each a deep dive into a different domain where AI is reshaping careers.</p>''',
f'''      <div class="section-label" style="color:var(--cobalt);">Now airing · Q{CURRENT_Q} {YEAR}</div>
      <h2>{SERIES[CURRENT_Q]['title'].replace('&', '&amp;').rsplit(' ', 1)[0]} <em>{SERIES[CURRENT_Q]['title'].rsplit(' ', 1)[1]}</em></h2>
      <p style="color:#5a6482; font-size:15px; margin-top:8px;">{SERIES[CURRENT_Q]['sub']}. One mini-series per quarter, each a deep dive into a different domain where AI is reshaping careers. <a href="series/{YEAR}-q{CURRENT_Q}.html" style="color:var(--cobalt);">See the full series page</a>.</p>''')

# 2. Keep only the current quarter's episodes, always visible (the accordion click handlers were broken)
start = s.index('    <!-- Accordion -->')
end = s.index('    </div><!-- /accordion -->') + len('    </div><!-- /accordion -->')
acc = s[start:end]
qi = acc.index(f'id="acc-q{CURRENT_Q}-body"')
inner_start = acc.index('<div class="accordion-body-inner">', qi) + len('<div class="accordion-body-inner">')
# body inner ends before the three closing divs of body-inner, body, item
inner_end = acc.rindex('          </div>\n        </div>\n      </div>')
current = acc[inner_start:inner_end]

# 3. Guest page links on each current card
gs = {g["name"]: g for g in guests() if g["q"] == CURRENT_Q}
def add_link(m):
    block = m.group(0)
    name = re.search(r'ep-guest">([^<,]+)', block).group(1).strip()
    g = gs.get(name)
    if not g: return block
    return block.replace('<div class="ep-listen">', f'<a class="ep-guest-link" href="guests/{g["slug"]}.html">Guest page and books →</a>\n                <div class="ep-listen">', 1)
current = re.sub(r'<div class="episode-card">.*?<div class="ep-listen">', add_link, current, flags=re.S)

cards = "".join(f'''
      <a class="series-card" href="series/{YEAR}-q{q}.html">
        <span class="series-q">Q{q} · {YEAR}</span>
        <span class="series-title">{x['title'].replace('&', '&amp;')}</span>
        <span class="series-sub">{x['sub'].replace('&', '&amp;')}</span>
        <span class="series-status">{'Now airing' if q == CURRENT_Q else 'Complete · 7 episodes'}</span>
      </a>''' for q, x in SERIES.items())
explore = f'''    <div class="current-series">{current}</div>

    <div class="explore">
      <h3 class="explore-title">Explore all series</h3>
      <p class="explore-desc">Each series is its own page with all six guests, the recap and free resources. Want everything at once? See all episodes by year and topic.</p>
      <div class="series-grid">{cards}
        <div class="series-card series-next"><span class="series-q">Year 2 · 2027</span><span class="series-title">New series starts January 5</span><span class="series-sub">New episodes the first and third Tuesday of each month.</span></div>
      </div>
      <div class="explore-links">
        <a href="episodes.html" class="explore-btn">All episodes</a>
        <a href="bookshelf.html" class="explore-btn">Guest Bookshelf</a>
      </div>
    </div>'''
s = s[:start] + explore + s[end:]

# 4. Styles
sub1('  .roadmap-subscribe-row {', '''  .ep-guest-link { display: inline-flex; align-items: center; min-height: 44px; margin-top: 8px; color: var(--cobalt-light); font-weight: 600; font-size: 14px; text-decoration: none; }
  .ep-guest-link:hover { text-decoration: underline; }
  .explore { margin-top: 56px; }
  .explore-title { font-family: 'Playfair Display', Georgia, serif; font-size: 28px; color: #07090f; }
  .explore-desc { color: #5a6482; font-size: 15px; margin-top: 8px; max-width: 70ch; }
  .series-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(min(100%, 230px), 1fr)); gap: 16px; margin-top: 20px; }
  .series-card { display: flex; flex-direction: column; gap: 6px; padding: 22px; border-radius: 16px; background: var(--off-white); border: 1px solid rgba(91,135,245,0.3); text-decoration: none; color: var(--white); transition: border-color 0.2s; }
  a.series-card:hover, a.series-card:focus-visible { border-color: var(--gold); }
  .series-q { font-size: 13px; font-weight: 700; color: var(--gold); }
  .series-title { font-family: 'Playfair Display', Georgia, serif; font-size: 20px; line-height: 1.2; }
  .series-sub { font-size: 14px; color: #c6cfe6; }
  .series-status { font-size: 13px; color: #a8b4cc; margin-top: auto; padding-top: 8px; }
  .series-next { border-style: dashed; }
  .explore-links { display: flex; flex-wrap: wrap; gap: 12px; margin-top: 24px; }
  .explore-btn { display: inline-flex; align-items: center; min-height: 44px; padding: 0 22px; border-radius: 999px; border: 2px solid #081e6a; color: #081e6a; font-weight: 600; text-decoration: none; }
  .explore-btn:hover { background: #081e6a; color: #fff; }
  .roadmap-subscribe-row { margin-top: 32px !important; }
  .roadmap-subscribe-row {''')

# 5. Accordion is gone: drop its load-time opener
sub1("  // Open Q2 by default since it's now airing\n  window.addEventListener('load', function() { toggleAccordion('acc-q4'); });\n", "")

# 6. Nav and footer links
sub1('    <li><a href="#resources">Resources</a></li>', '    <li><a href="#resources">Resources</a></li>\n    <li><a href="bookshelf.html">Bookshelf</a></li>')
sub1('<a href="#about">About</a><a href="#episodes">Episodes</a>', '<a href="#about">About</a><a href="#episodes">Episodes</a><a href="episodes.html">All episodes</a><a href="bookshelf.html">Guest Bookshelf</a>')

# 7. Path Finder QR codes arrive with ?src=pathfinder
sub1("var ok = ['flyer', 'newsletter', 'social', 'qr', 'email', 'youtube', 'linkedin'];", "var ok = ['flyer', 'newsletter', 'social', 'qr', 'email', 'youtube', 'linkedin', 'pathfinder'];")

p.write_text(s, encoding="utf-8")
print("home patched")
