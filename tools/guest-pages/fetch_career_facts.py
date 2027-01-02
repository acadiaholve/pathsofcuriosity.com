"""Refresh pay, schooling and outlook for the career library.

Usage: python3 tools/guest-pages/fetch_career_facts.py     (then run build_site.py)
Reads each job's page on My Next Move and O*NET OnLine (U.S. Department of Labor, CC BY 4.0) and
writes career_facts.json. The Labor Department posts new pay figures about once a year, so once a year is enough.
It stops without saving if a page no longer has the facts we show.
"""
import datetime, html, json, pathlib, re, subprocess, sys, time
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from careers import CAREERS
from map_jobs import CODES

def text(url):
    page = subprocess.run(["curl", "-sSf", "-m", "60", "--retry", "3", url], capture_output=True, text=True, check=True).stdout
    time.sleep(0.5)
    page = re.sub(r"(?s)<(script|style).*?</\1>", "", page)
    return re.sub(r"\s*\n\s*", "\n", html.unescape(re.sub(r"<[^>]+>", "\n", page)))

def find(pattern, page):
    m = re.search(pattern, page, re.S)
    return m[1].strip().replace("\n", " ") if m else ""

def facts(code):
    mnm = text(f"https://www.mynextmove.org/profile/summary/{code}")
    onet = text(f"https://www.onetonline.org/link/summary/{code}")
    pay = find(r"\nSalary:\n(.*?)\nCheck out", mnm).split(" ")
    f = {
        "title": find(r"^\s*(.*?) at My Next Move", mnm),
        "school": find(r"\nEducation: \(rated[^\n]*\n(.*?)\s*usually needed\nGet started", mnm),
        "pay": pay[0], "low": pay[1] if len(pay) > 2 else "", "high": pay[2] if len(pay) > 2 else "",
        "pay_year": find(r"\nMedian wages\n\((\d{4})\)", onet),
        "growth": re.sub(r"^\([\d-]+\) ", "", find(r"\nProjected growth\n(.*?)\nProjected job", onet)),
        "openings": re.sub(r"^\([\d-]+\) ", "", find(r"\nProjected job openings\n(.*?)\n(?:State|Top)", onet)),
        "years": find(r"\nProjected growth\n\(([\d-]+)\)", onet),
    }
    missing = [k for k in ("title", "pay", "low", "high", "pay_year", "growth", "openings", "years") if not f[k]]
    if missing: sys.exit(f"{code}: could not find {', '.join(missing)}. Nothing was saved.")
    return f

if __name__ == "__main__":
    out = {"checked": datetime.date.today().isoformat(), "jobs": {}}
    for code in sorted({c["onet"] for c in CAREERS if c["onet"]} | CODES):
        out["jobs"][code] = facts(code)
        print(code, out["jobs"][code]["title"], out["jobs"][code]["pay"])
    (HERE / "career_facts.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
