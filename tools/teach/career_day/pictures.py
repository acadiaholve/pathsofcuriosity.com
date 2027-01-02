"""Small pictures of the printed kit for career-day.html: img/career-day/*.webp. build.py runs this last.
By itself: python3 tools/teach/career_day/pictures.py .    (needs pymupdf and pillow)"""
import pathlib, sys
import pymupdf
from PIL import Image
KIT = {"poster": "Career_Day_Poster.pdf", "table-sign": "Table_Signs.pdf", "passport": "Student_Passport.pdf"}

def make(repo):
    out = repo / "img" / "career-day"; out.mkdir(parents=True, exist_ok=True)
    for name, pdf in KIT.items():
        page = pymupdf.open(repo / "teach" / "career-day" / pdf)[0]; pix = page.get_pixmap(dpi=150)
        im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples); im.thumbnail((720, 720)); im.save(out / f"{name}.webp", quality=82, method=6)
        print(name, im.size)

if __name__ == "__main__": make(pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve())
