"""The four educator guides: Word file, PDF and low-ink PDF for each series.

The words are in q1.txt to q4.txt next to this file. "# " starts a section, "## " an episode or activity, "- " a bullet,
"_ " a guest's role, "Label: text" a line with a bold label. The last page lists the standards the series' lessons work
toward; it comes from tools/teach/lessons, so it always matches them. Teach This links to page 3 for the activities.
Run: python3 tools/teach/educator_guides/build.py [q ...]   (needs python-docx, qrcode, pillow and LibreOffice)
"""
import importlib, io, pathlib, re, subprocess, sys, tempfile
import docx, qrcode
from docx.enum.text import WD_BREAK
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Emu, Inches, Pt, RGBColor

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE.parent / "lessons"))
from standards import BANK
ROYAL, INK, GRAY = RGBColor(0x0F, 0x38, 0xA0), RGBColor(0x1A, 0x1A, 0x2E), RGBColor(0x59, 0x59, 0x59)
LABELS = ("Focus", "Opening Question", "Discussion Prompt", "Designed for", "Series format", "Cost", "Supports", "NGSS links", "Also supports", "Also available", "Find the podcast")
ALWAYS = [("sl1", ""), ("sl3", ""), ("whst1", ""), ("asca", "")]  # lib.py adds these to every lesson

def el(tag, **a):
    x = OxmlElement(tag)
    for k, v in a.items(): x.set(qn("w:" + k), str(v))
    return x

def standards(q):
    """[(set, code, summary, episodes)], in the order of the bank."""
    found = {}
    for ep, L in enumerate(importlib.import_module(f"q{q}").LESSONS, 1):
        for k, _ in ALWAYS[:3] + L["std"] + ALWAYS[3:]: found.setdefault(k, []).append(ep)
    return [(*BANK[k], "All" if len(found[k]) == 6 else ", ".join(map(str, found[k]))) for k in BANK if k in found]

class Guide:
    def __init__(s, q, low):
        s.q, s.low = q, low
        s.d = d = docx.Document(); sec = d.sections[0]
        sec.page_width, sec.page_height = Inches(8.5), Inches(11)
        sec.left_margin = sec.right_margin = sec.top_margin = Inches(.75); sec.bottom_margin = Inches(.7)
        sec.header_distance, sec.footer_distance = Inches(.4), Inches(.4)
        n = d.styles["Normal"]; n.font.name = "Arial"; n.font.size = Pt(10); n.element.rPr.rFonts.set(qn("w:eastAsia"), "Arial")
        n.paragraph_format.space_after = Pt(3); n.paragraph_format.line_spacing = 1.0
        for name, size, color in (("Title", 26, ROYAL), ("Heading 1", 20, INK), ("Heading 2", 10.5, ROYAL if low else RGBColor(255, 255, 255)), ("Heading 3", 10.5, ROYAL)):
            h = d.styles[name]; h.font.name = "Arial"; h.font.size = Pt(size); h.font.bold = True; h.font.italic = False; h.font.color.rgb = color
            f = h.element.rPr.rFonts
            for k in ("asciiTheme", "hAnsiTheme", "eastAsiaTheme", "cstheme"): f.attrib.pop(qn("w:" + k), None)
            for k in ("hAnsi", "eastAsia", "cs"): f.set(qn("w:" + k), "Arial")
            h.paragraph_format.space_before = h.paragraph_format.space_after = Pt(0)
            pb = h.element.pPr.find(qn("w:pBdr"))
            if pb is not None: h.element.pPr.remove(pb)
        # Level 2 for screen readers, but looks like Heading 3 because it sits in a pale box, not on a blue bar
        h = d.styles.add_style("Heading 2 Box", 1); h.base_style = d.styles["Heading 2"]; h.next_paragraph_style = d.styles["Normal"]; h.font.color.rgb = ROYAL
        d.styles["List Bullet"].paragraph_format.space_after = Pt(2.5)

    def para(s, where, before=0, after=3, style=None, keep=False):
        p = where.add_paragraph(style=style); f = p.paragraph_format; f.space_before, f.space_after = Pt(before), Pt(after)
        f.keep_together = True
        if keep: f.keep_with_next = True
        return p

    def line(s, p, text, size=None, color=None, bold=None, italic=None):
        """Text with [name](address) links."""
        for part in re.split(r"(\[[^\]]+\]\([^)]+\))", text):
            m = re.match(r"\[([^\]]+)\]\(([^)]+)\)", part)
            if not part: continue
            r = p.add_run(m[1] if m else part); r.bold, r.italic = bold, italic
            if size: r.font.size = Pt(size)
            if m:
                r.font.color.rgb = ROYAL; r.font.underline = True
                h = OxmlElement("w:hyperlink"); h.set(qn("r:id"), p.part.relate_to(m[2], RT.HYPERLINK, is_external=True)); h.append(r._r); p._p.append(h)
            elif color is not None: r.font.color.rgb = color
        return p

    def rule(s, p, side, color, sz, space):
        pb = el("w:pBdr"); pb.append(el("w:" + side, val="single", sz=sz, space=space, color=color))
        p._p.get_or_add_pPr().insert_element_before(pb, "w:shd", "w:tabs", "w:suppressAutoHyphens", "w:spacing", "w:ind", "w:jc", "w:rPr")

    def bar(s, text, where=None, new_page=False, before=9):
        p = s.para(where or s.d, 0 if new_page else before, 5, "Heading 2", True)
        p.paragraph_format.page_break_before = new_page
        if s.low: s.rule(p, "bottom", "0F38A0", 8, 2)
        else:
            s.rule(p, "top", "0F38A0", 12, 1)
            p._p.pPr.find(qn("w:pBdr")).append(el("w:bottom", val="single", sz=12, space=1, color="0F38A0"))
            p._p.pPr.insert_element_before(el("w:shd", val="clear", color="auto", fill="0F38A0"), "w:tabs", "w:suppressAutoHyphens", "w:spacing", "w:ind", "w:jc", "w:rPr")
        p.add_run(("" if s.low else " ") + text)

    def box(s, fill, pad=(80, 150)):
        """A one-cell table for a shaded card that never splits across pages."""
        t = s.d.add_table(1, 1); t.autofit = False; t.columns[0].width = Inches(7); c = t.cell(0, 0); c.width = Inches(7)
        pr = c._tc.get_or_add_tcPr()
        if s.low:
            b = el("w:tcBorders")
            for x in ("top", "left", "bottom", "right"): b.append(el("w:" + x, val="single", sz=4, color="8A94B8"))
            pr.append(b)
        else: pr.append(el("w:shd", val="clear", color="auto", fill=fill))
        m = el("w:tcMar")
        for side, w in zip(("top", "left", "bottom", "right"), (pad[0], pad[1]) * 2): m.append(el("w:" + side, w=w, type="dxa"))
        pr.append(m); t.rows[0]._tr.get_or_add_trPr().append(el("w:cantSplit"))
        c.paragraphs[0]._p.getparent().remove(c.paragraphs[0]._p)
        return c

    def gap(s, pt=5):
        p = s.para(s.d, 0, 0); p.paragraph_format.line_spacing = Pt(pt); p.paragraph_format.keep_together = None

    def text(s, where, ln, size=None, after=3):
        m = re.match(r"(%s): (.*)" % "|".join(LABELS), ln)
        if ln.startswith("- "): return s.line(s.para(where, 0, 2.5, "List Bullet"), ln[2:], size)
        if ln.startswith("_ "): return s.line(s.para(where, 0, 2, keep=True), ln[2:], 9, GRAY, italic=True)
        p = s.para(where, 0, after)
        if m: s.line(p, m[1] + ": ", size, ROYAL, True); s.line(p, m[2], size)
        else: s.line(p, ln, size)

    def head_foot(s, short):
        sec = s.d.sections[0]; p = sec.header.paragraphs[0]; s.rule(p, "bottom", "BFCBEA", 4, 4)
        s.line(p, "PATHS OF CURIOSITY IN AN AI WORLD", 8.5, ROYAL, True); s.line(p, f"     |     Educator Guide: {short}", 8.5, GRAY)
        p = sec.footer.paragraphs[0]; s.rule(p, "top", "BFCBEA", 4, 4); s.line(p, "pathsofcuriosity.com     |     CC BY-NC-SA 4.0     |     Page ", 8, GRAY)
        for t in ("begin", None, "end"):
            r = p.add_run(); r.font.size = Pt(8); r.font.color.rgb = GRAY
            if t: r._r.append(el("w:fldChar", fldCharType=t))
            else: i = el("w:instrText"); i.set(qn("xml:space"), "preserve"); i.text = "PAGE"; r._r.append(i)

    def qr(s, where):
        code = qrcode.QRCode(border=2, box_size=10); code.add_data("https://pathsofcuriosity.com/teach-this.html"); code.make(fit=True)
        f = io.BytesIO(); code.make_image().save(f); f.seek(0)
        p = s.para(where, 4, 2, keep=True); shape = p.add_run().add_picture(f, width=Inches(1.15))
        shape._inline.docPr.set("descr", "QR code for pathsofcuriosity.com/teach-this")
        s.line(s.para(where, 0, 0), "Scan for the lessons, activity kits, slides and every episode, all free", 9, GRAY)

    def standards_page(s):
        s.bar("STANDARDS IN THE LESSONS", new_page=True)
        s.line(s.para(s.d, 0, 5), f"Every interview has a free lesson plan with a student worksheet at [pathsofcuriosity.com/lessons](https://pathsofcuriosity.com/lessons.html#q{s.q}). These are the standards the six Quarter {s.q} lessons work toward. Each lesson shows where its own standards come up.")
        rows = standards(s.q); W = (2.25, 4.0, .75)
        t = s.d.add_table(1, 3); t.autofit = False
        for col, w in zip(t.columns, W): col.width = Inches(w)
        b = el("w:tblBorders"); [b.append(el("w:" + x, val="single", sz=4, color="BFCBEA")) for x in ("top", "bottom", "insideH")]; t._tbl.tblPr.append(b)
        def cell(c, w, txt, **k):
            c.width = Inches(w); p = c.paragraphs[0]; p.paragraph_format.space_before = p.paragraph_format.space_after = Pt(s.row); s.line(p, txt, 8.5, **k)
        for c, w, h in zip(t.rows[0].cells, W, ("Standard", "What students do", "Episodes")):
            cell(c, w, h, bold=True, color=ROYAL)
        t.rows[0]._tr.get_or_add_trPr().append(el("w:tblHeader"))
        last = None
        for name, code, short, eps in rows:
            r = t.add_row(); r._tr.get_or_add_trPr().append(el("w:cantSplit"))
            if name != last:
                c = r.cells[0].merge(r.cells[2]); cell(c, 7, name, bold=True, color=INK); c.paragraphs[0].paragraph_format.keep_with_next = True
                if not s.low: c._tc.get_or_add_tcPr().append(el("w:shd", val="clear", color="auto", fill="EEF2FC"))
                r = t.add_row(); r._tr.get_or_add_trPr().append(el("w:cantSplit")); last = name
            for c, w, x in zip(r.cells, W, (code, short, eps)): cell(c, w, x)
        notes = []
        if any("(+)" in r[1] for r in rows): notes.append("(+) marks math that Common Core sets for students taking advanced courses.")
        if any(r[0].startswith("NGSS") for r in rows): notes.append("NGSS practices are listed on their own because no single lesson fully teaches an NGSS performance expectation.")
        notes.append("Summaries are in our own words. Check the wording your state or school uses.")
        s.line(s.para(s.d, 5, 0), " ".join(notes), 8.5, GRAY)

    def build(s, row, tight):
        s.row = row; src = (HERE / f"q{s.q}.txt").read_text(encoding="utf-8")
        top, *secs = re.split(r"^# ", src, flags=re.M)
        title = re.search(r"title: (.*)", top)[1]; short = title.split(":")[0]; s.head_foot(short)
        s.d.core_properties.title = f"Educator Guide, Quarter {s.q} 2026: {short}"; s.d.core_properties.author = "Paths of Curiosity in an AI World"
        s.d.core_properties.language = "en-US"; s.d.core_properties.comments = ""
        s.para(s.d, 4, 0, "Title").add_run("EDUCATOR GUIDE"); s.para(s.d, 0, 2, "Heading 1").add_run(title)
        p = s.para(s.d, 0, 8); s.rule(p, "bottom", "0F38A0", 8, 5); s.line(p, re.search(r"line: (.*)", top)[1], 10, GRAY, italic=True)
        for sec in secs:
            name, *lines = [x for x in sec.strip().splitlines() if x.strip()]
            if name == "ABOUT THIS GUIDE" or name == "ABOUT THE PODCAST":
                if name == "ABOUT THE PODCAST": s.gap(6)
                c = s.box("F7F7F7"); s.line(s.para(c, 0, 4, "Heading 2 Box", True), name)
                for ln in lines: s.text(c, ln, 9.5)
                if name == "ABOUT THE PODCAST": s.qr(c); s.gap(5)
                continue
            s.bar(name, new_page=name.startswith(("EPISODE", "CLASSROOM")))
            if any(x.startswith("## ") for x in lines):
                c = None; size = (9 if s.q == 4 else 9.5) if name.startswith("EPISODE") else 10
                for ln in lines:
                    if ln.startswith("## "):
                        if c is not None: s.gap(tight)
                        c = s.box("EEF2FC", (int(tight * 14), 150)); p = s.para(c, 0, 1.5, "Heading 3", True)
                        a, b = re.match(r"(.*?)((?: · \d+ min)?)$", ln[3:]).groups(); s.line(p, a); s.line(p, b, 9.5, INK, False)
                    else: s.text(c, ln, size, 2)
                continue
            for ln in lines: s.text(s.d, ln, 9.5 if ln.startswith(("Supports", "NGSS", "Also")) else None)
        s.line(s.para(s.d, 4, 2), "Free to share and adapt for non-commercial educational use with credit, under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Questions or classroom stories? Write to pathsofcuriosity@gmail.com.", 8.5, GRAY, italic=True)
        s.line(s.para(s.d, 0, 0), "© 2026 Paths of Curiosity in an AI World · Created by Acadia & Alora Holve", 8.5, GRAY)
        s.standards_page()

def pdf(path, out):
    opts = 'pdf:writer_pdf_Export:{"UseTaggedPDF":{"type":"boolean","value":"true"},"ExportBookmarks":{"type":"boolean","value":"true"}}'
    subprocess.run(["soffice", f"-env:UserInstallation=file://{out}/profile", "--headless", "--convert-to", opts, "--outdir", str(out), str(path)], check=True, capture_output=True)
    return (out / (path.stem + ".pdf")).read_bytes()

def main(q):
    out = pathlib.Path(tempfile.mkdtemp()); folder = ROOT / f"Q{q} Resources"; name = f"Q{q}_Educator_Guide"
    for low in (False, True):
        g = Guide(q, low); g.build(2.5 if (n := len(standards(q))) < 25 else 1.4 if n < 35 else .3, 4 if q == 4 else 6); f = out / f"{name}{'_low-ink' if low else ''}.docx"; g.d.save(f)
        data = pdf(f, out); (folder / f"{f.stem}.pdf").write_bytes(data)
        if not low: (folder / f.name).write_bytes(f.read_bytes())
    print("Q%s: %d standards" % (q, len(standards(q))))

if __name__ == "__main__":
    for q in map(int, sys.argv[1:] or (1, 2, 3, 4)): main(q)
