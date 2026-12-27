"""Look up each guest's episode audio in the podcast feed and save it to audio.json.

Usage: python3 tools/guest-pages/fetch_audio.py
Run it after an episode comes out, or after its audio or title changes on Buzzsprout, then run build_site.py.
A guest whose episode isn't in the feed yet gets no play button.
"""
import json, pathlib, sys, urllib.request
import xml.etree.ElementTree as ET
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from site_data import guests, next_guests

FEED = "https://feeds.buzzsprout.com/2563986.rss"
LENGTH = "{http://www.itunes.com/dtds/podcast-1.0.dtd}duration"

def straight(text): return text.replace("\u2019", "'")

def seconds(text):
    n = 0
    for part in text.split(":"): n = n * 60 + int(part)
    return n

if __name__ == "__main__":
    with urllib.request.urlopen(FEED, timeout=60) as r: items = ET.fromstring(r.read()).findall("./channel/item")
    found = {}
    for g in guests() + next_guests():
        hits = [i for i in items if straight(g["name"]) in straight(i.findtext("title"))]
        if len(hits) != 1:
            print(f"{g['name']}: {len(hits)} episodes in the feed, so no play button"); continue
        # Use the feed's own address unchanged: Buzzsprout counts plays through it
        found[g["slug"]] = {"src": hits[0].find("enclosure").get("url"), "seconds": seconds(hits[0].findtext(LENGTH))}
    (HERE / "audio.json").write_text(json.dumps(found, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(len(found), "episodes saved to audio.json")
