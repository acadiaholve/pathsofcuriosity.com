"""Build the one-page Student Reflection Page: teach/Student_Reflection_Page.pdf
Usage: python3 tools/teach/build_reflection_page.py /path/to/repo
Needs qrcode, pypdf, pdfplumber, and node with playwright.
One file does both jobs: students can type in it, or print it (white paper, thin lines, already low-ink).
Step 1 lays the page out in Chromium. Step 2 adds the form fields, named and tagged for screen readers.
Nothing is ever sent anywhere: the form has no submit button and no scripts."""
import html, json, pathlib, shutil, subprocess, sys
import pdfplumber, qrcode, qrcode.image.svg
from pypdf import PdfReader, PdfWriter
from pypdf.generic import (ArrayObject, BooleanObject, DecodedStreamObject, DictionaryObject, FloatObject,
                           NameObject as N, NumberObject, TextStringObject as T)
REPO = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
OUT = REPO / "teach" / "Student_Reflection_Page.pdf"
BUILD = REPO / "tools" / "teach" / "_build"; BUILD.mkdir(exist_ok=True)
e = html.escape

# key: (label on the page, what a screen reader says)
FIELDS = {
    "name": ("Name", "Name"),
    "date": ("Date", "Date"),
    "heard": ("What I listened to", "What I listened to: a guest or a whole series"),
    "before": ("Before, I thought…", "What surprised me. Before, I thought"),
    "now": ("Now I think…", "What surprised me. Now I think"),
    "job": ("The job", "A job I want to learn more about. The job"),
    "like": ("What I like about it", "A job I want to learn more about. What I like about it"),
    "unsure": ("What I still want to find out", "A job I want to learn more about. What I still want to find out"),
    "step": ("What I’ll do", "My next step. What I’ll do"),
    "when": ("By when", "My next step. By when"),
    "who": ("Who could help me", "My next step. Who could help me"),
}
MULTILINE = {"before", "now", "like", "unsure", "step"}

def field(key, cls=""):
    kind = "box" if key in MULTILINE else "line"
    return f'<div class="f {cls}"><p class="lab">{e(FIELDS[key][0])}</p><div class="{kind}" data-field="{key}"></div></div>'

def qr(url):
    s = qrcode.make(url, image_factory=qrcode.image.svg.SvgPathImage, box_size=10, border=1).to_string(encoding="unicode")
    return s[s.find("<svg"):].replace("<svg", '<svg role="img" aria-label="QR code to pathsofcuriosity.com/start-here.html"', 1)

CSS = """@page { size: letter; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body { width: 8.5in; height: 11in; }
body { font-family: 'DM Sans', Arial, sans-serif; color: #0a1228; font-size: 12pt; line-height: 1.35; padding: .5in .7in .42in; display: flex; flex-direction: column; }
header { display: flex; justify-content: space-between; gap: .3in; align-items: flex-start; }
.brand { font-size: 10pt; font-weight: 600; color: #081e6a; }
h1 { font-family: 'Playfair Display', Georgia, serif; font-size: 27pt; line-height: 1.15; color: #081e6a; margin: 2pt 0 4pt; }
h2 { font-family: 'Playfair Display', Georgia, serif; font-size: 16pt; line-height: 1.2; color: #0f38a0; }
section { margin-top: 11pt; border-top: 1pt solid #0f38a0; padding-top: 7pt; display: flex; flex-direction: column; flex: 1 1 0; }
.tip { margin-top: 1pt; }
.row { display: flex; gap: .25in; margin-top: 7pt; }
.f { flex: 1; display: flex; flex-direction: column; }
.lab { font-weight: 600; font-size: 12pt; }
.line { border-bottom: .75pt solid #4a5578; height: 21pt; }
.box { border: .75pt solid #4a5578; border-radius: 4pt; margin-top: 3pt; flex: 1; }
.inline { flex-direction: row; align-items: flex-end; gap: 6pt; } .inline .line { flex: 1; } .inline .lab { white-space: nowrap; }
.grow { flex: 1; }
.w2 { flex: 2.2; }
.qr { text-align: center; } .qr svg { width: .85in; height: .85in; display: block; }
footer { margin-top: 10pt; font-size: 9pt; line-height: 1.4; color: #333d5c; border-top: .5pt solid #4a5578; padding-top: 5pt; }
footer a { color: inherit; }
.keep { margin-top: 10pt; } .b { font-weight: 700; }
"""

def page():
    return f'''<!DOCTYPE html><html lang="en-US"><head><meta charset="UTF-8"/><title>Student Reflection Page: Paths of Curiosity in an AI World</title>
<link rel="stylesheet" href="../../../fonts/fonts.css"/><style>{CSS}</style></head><body>
<header><div><p class="brand">Paths of Curiosity in an AI World</p><h1>Student Reflection Page</h1>
<p>Fill this in after one episode or a whole series. There are no wrong answers.</p></div><div class="qr">{qr("https://pathsofcuriosity.com/start-here.html?src=qr")}</div></header>
<div class="row">{field("name", "inline w2")}{field("date", "inline")}</div>
<div class="row">{field("heard", "inline")}</div>
<section style="flex-grow:1.2"><h2>What surprised me</h2><p class="tip">Pick one thing about a job, a person’s path or AI that changed your mind.</p>
<div class="row grow">{field("before")}{field("now")}</div></section>
<section style="flex-grow:1.25"><h2>A job I want to learn more about</h2>
<div class="row">{field("job", "inline")}</div>
<div class="row grow">{field("like")}{field("unsure")}</div></section>
<section style="flex-grow:1.25"><h2>My next step</h2><p class="tip">Keep it small: talk to someone, look up the training, or try a class or club.</p>
<div class="row grow">{field("step")}</div>
<div class="row">{field("when", "inline")}{field("who", "inline w2")}</div></section>
<p class="keep"><span class="b">This page is yours.</span> Save it, print it, or share it with a teacher or counselor if you want to. Nothing you type is sent to us.</p>
<footer><p>Career facts, quizzes and guests: <a href="https://pathsofcuriosity.com/start-here.html">pathsofcuriosity.com/start-here.html</a> · pathsofcuriosity@gmail.com</p>
<p>© 2026 Paths of Curiosity in an AI World · Created by Acadia &amp; Alora Holve · Free to share and adapt, CC BY-NC-SA 4.0</p></footer>
</body></html>'''

RENDER = """const { chromium } = require('playwright');
(async () => { const [src, out] = process.argv.slice(1); const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 816, height: 1056 } });
await p.goto('file://' + src); await p.emulateMedia({ media: 'print' }); await p.evaluate(() => document.fonts.ready);
await p.pdf({ path: out, preferCSSPageSize: true, printBackground: true, tagged: true });
console.log(JSON.stringify(await p.evaluate(() => [...document.querySelectorAll('[data-field]')].map(d => { const r = d.getBoundingClientRect(); return [d.dataset.field, r.left, r.top, r.right, r.bottom]; }))));
await b.close(); })();"""

def add_fields(flat, rects, out=OUT, title="Student Reflection Page: Paths of Curiosity in an AI World", size=12):
    """Put a text field on every line and box, and a Form tag right after its label."""
    with pdfplumber.open(flat) as pdf:
        assert len(pdf.pages) == 1, "must stay one page"
        text = {}
        for c in pdf.pages[0].chars:
            if c.get("mcid") is not None: text[c["mcid"]] = text.get(c["mcid"], "") + c["text"]
    w = PdfWriter(clone_from=str(flat)); pg = w.pages[0]; root = w._root_object
    tree = root["/StructTreeRoot"]
    labels = {}
    def kids(el):
        k = el.get("/K")
        k = k.get_object() if k is not None else []
        return list(k) if isinstance(k, ArrayObject) else [k]
    def words(el):
        out = ""
        for k in kids(el):
            k = k.get_object()
            if isinstance(k, int): out += text.get(int(k), "")
            elif "/MCID" in k: out += text.get(int(k["/MCID"]), "")
            elif "/S" in k: out += words(k)
        return out
    def walk(el):
        for k in kids(el):
            k = k.get_object()
            if isinstance(k, DictionaryObject) and "/S" in k:
                if k["/S"] == "/P": labels.setdefault(" ".join(words(k).split()), k)
                walk(k)
    walk(tree)
    font = w._add_object(DictionaryObject({N("/Type"): N("/Font"), N("/Subtype"): N("/Type1"), N("/BaseFont"): N("/Helvetica"), N("/Encoding"): N("/WinAnsiEncoding")}))
    fonts = DictionaryObject({N("/Helv"): font}); da = T(f"/Helv {size} Tf 0.04 0.07 0.16 rg")
    parents = tree["/ParentTree"].get_object(); nums = parents["/Nums"].get_object() if "/Nums" in parents else None
    assert nums is not None, "expected a flat parent tree"
    nxt = max(int(nums[i]) for i in range(0, len(nums), 2)) + 1
    refs, annots = ArrayObject(), pg.get("/Annots", ArrayObject()).get_object()
    for key, l, t, r, b in rects:
        label, spoken = FIELDS[key]; multi = key in MULTILINE; pad = 3 if multi else 0
        x0, x1, y0, y1 = l * .75 + pad, r * .75 - pad, 792 - b * .75 + pad / 2 + (0 if multi else 1), 792 - t * .75 - pad / 2
        if multi: y0 = y1 - (int((y1 - y0 - 4) / 13.9) * 13.9 + 4)  # whole lines of 12pt type, so none is cut in half
        ap = DecodedStreamObject(); ap.set_data(b"/Tx BMC EMC")
        ap.update({N("/Type"): N("/XObject"), N("/Subtype"): N("/Form"), N("/BBox"): ArrayObject(map(FloatObject, (0, 0, round(x1 - x0, 2), round(y1 - y0, 2)))),
                   N("/Resources"): DictionaryObject({N("/Font"): fonts})})
        a = DictionaryObject({N("/Type"): N("/Annot"), N("/Subtype"): N("/Widget"), N("/FT"): N("/Tx"), N("/T"): T(key), N("/TU"): T(spoken),
            N("/Rect"): ArrayObject(FloatObject(round(v, 2)) for v in (x0, y0, x1, y1)), N("/F"): NumberObject(4),
            # bit 13 multiline; bit 24 stops typing when the box is full, so nothing is hidden when it prints
            N("/Ff"): NumberObject((1 << 23) | ((1 << 12) if multi else 0)), N("/DA"): da, N("/V"): T(""), N("/DV"): T(""), N("/MK"): DictionaryObject(),
            N("/P"): pg.indirect_reference, N("/StructParent"): NumberObject(nxt), N("/AP"): DictionaryObject({N("/N"): w._add_object(ap)})})
        ref = w._add_object(a); refs.append(ref); annots.append(ref)
        lab = labels[label]; parent = lab["/P"].get_object()
        form = w._add_object(DictionaryObject({N("/Type"): N("/StructElem"), N("/S"): N("/Form"), N("/P"): lab.raw_get("/P"), N("/Alt"): T(spoken), N("/Pg"): pg.indirect_reference,
            N("/K"): DictionaryObject({N("/Type"): N("/OBJR"), N("/Obj"): ref, N("/Pg"): pg.indirect_reference})}))
        k = parent["/K"].get_object()
        if not isinstance(k, ArrayObject): k = ArrayObject([parent.raw_get("/K")])
        at = next(i for i, x in enumerate(k) if x.get_object() is lab)
        k.insert(at + 1, form); parent[N("/K")] = k
        nums.extend([NumberObject(nxt), form]); nxt += 1
    tree[N("/ParentTreeNextKey")] = NumberObject(nxt)
    pg[N("/Annots")] = annots; pg[N("/Tabs")] = N("/S")
    root[N("/AcroForm")] = w._add_object(DictionaryObject({N("/Fields"): refs, N("/DA"): da, N("/DR"): DictionaryObject({N("/Font"): fonts})}))
    root[N("/Lang")] = T("en-US"); root[N("/ViewerPreferences")] = DictionaryObject({N("/DisplayDocTitle"): BooleanObject(True)})
    w.add_metadata({"/Title": title, "/Author": "Paths of Curiosity in an AI World"})
    w.pdf_header = "%PDF-1.7"; w.write(str(out))

if __name__ == "__main__":
    src, flat = BUILD / "reflection_page.html", BUILD / "reflection_page.pdf"
    src.write_text(page(), encoding="utf-8")
    r = subprocess.run(["node", "-e", RENDER, str(src), str(flat)], check=True, capture_output=True, text=True)
    add_fields(flat, json.loads(r.stdout)); shutil.rmtree(BUILD); print("made", OUT)
