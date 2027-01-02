"""One short guest quote, with a link to that moment of the guest's video. Used by visitor_pages.py and other page files.

said("syon-bhanot", "words from the transcript", "[Dr. Syon Bhanot], behavioral economist")
The name in [brackets] links to the guest's page. The build stops if the quote isn't in the transcript word for word.
Give each page a different guest, and only add a quote that truly fits. Looks: .v-say in css/pages.css.
"""
import html, pathlib, sys
from quote_times import link
HERE = pathlib.Path(__file__).resolve().parent

def said(slug, quote, who, wrap=False, up=""):
    text = next((HERE / "transcripts").glob(f"q*-{slug}.txt")).read_text(encoding="utf-8")
    flat = lambda s: s.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')
    if flat(quote) not in flat(text): sys.exit(f"guest_quotes.py: not word for word in {slug}'s transcript: {quote}")
    href = f"{up}guests/{slug}.html"
    url, at = link(slug, quote)
    name = who[who.index("[") + 1:who.index("]")]
    box = (f'<div class="v-say"><blockquote><p>\u201c{"\u2026" if quote[0].islower() else ""}{html.escape(quote, quote=False).replace(chr(8220), chr(8216)).replace(chr(8221), chr(8217))}\u201d</p></blockquote>\n'
           f'  <p>{who.replace("[", f"""<a href="{href}">""").replace("]", "</a>")}. <a class="hear" href="{url}">Watch this moment<span class="sr-only"> with {name} on YouTube, at</span> ({at})</a></p></div>')
    return f'<div class="wrap">{box}</div>' if wrap else box
