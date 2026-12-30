"""Blocks to a Word file with real headings, lists and table headers, so it reads well with a screen reader and is easy to edit."""
import io, re
import docx
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_TAB_ALIGNMENT
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor
from html_out import FOOT, qr
from lib import smart
NAVY, ROYAL = RGBColor(8, 30, 106), RGBColor(15, 56, 160)
WIDTH = 7.0
def el(tag, **a):
    x = OxmlElement(tag)
    for k, v in a.items(): x.set(qn("w:"+k), str(v))
    return x
def link(p, text, url, size=None):
    h = OxmlElement("w:hyperlink"); h.set(qn("r:id"), p.part.relate_to(url, RT.HYPERLINK, is_external=True))
    r = p.add_run(text); r.font.color.rgb = ROYAL; r.font.underline = True
    if size: r.font.size = Pt(size)
    h.append(r._r); p._p.append(h)
def rich(p, s, size=None, italic=False):
    for part in re.split(r"(\*\*.+?\*\*|\*.+?\*|  \n)", smart(s)):
        if not part: continue
        if part == "  \n": p.add_run().add_break(); continue
        b = part.startswith("**"); i = not b and part.startswith("*") and part.endswith("*") and len(part) > 2
        r = p.add_run(part.strip("*") if b or i else part); r.bold = b or None; r.italic = (i or italic) or None
        if size: r.font.size = Pt(size)
    return p
def border(p, side="bottom", color="4A5578", sz=5, space=1):
    pb = p._p.get_or_add_pPr().find(qn("w:pBdr"))
    if pb is None: pb = OxmlElement("w:pBdr"); p._p.get_or_add_pPr().insert_element_before(pb, "w:shd", "w:tabs", "w:suppressAutoHyphens", "w:spacing", "w:ind", "w:jc", "w:rPr")
    for s in ([side] if isinstance(side, str) else side): pb.append(el("w:"+s, val="single", sz=sz, space=space, color=color))
def fmt(p, before=0, after=3, keep=False):
    f = p.paragraph_format; f.space_before, f.space_after = Pt(before), Pt(after); f.keep_with_next = keep or None; return p

def save(L, doc, title, blocks, path):
    d = docx.Document(); s = d.sections[0]; s.page_width, s.page_height = Inches(8.5), Inches(11)
    s.left_margin = s.right_margin = Inches(.75); s.top_margin = Inches(.6); s.bottom_margin = Inches(.7); s.footer_distance = Inches(.35)
    n = d.styles["Normal"]; n.font.name = "Arial"; n.font.size = Pt(10.5); n.element.rPr.rFonts.set(qn("w:eastAsia"), "Arial"); n.paragraph_format.line_spacing = 1.08; n.paragraph_format.space_after = Pt(3)
    for name, size, before, after in (("Heading 1", 22, 2, 1), ("Heading 2", 13.5, 9, 2), ("Heading 3", 11.5, 7, 1)):
        h = d.styles[name]; h.font.name = "Georgia"; h.font.size = Pt(size); h.font.bold = True; h.font.color.rgb = NAVY
        for k in ("asciiTheme", "hAnsiTheme", "eastAsiaTheme", "cstheme"): h.element.rPr.rFonts.attrib.pop(qn("w:"+k), None)
        h.element.rPr.rFonts.set(qn("w:hAnsi"), "Georgia"); h.paragraph_format.space_before = Pt(before); h.paragraph_format.space_after = Pt(after); h.paragraph_format.keep_with_next = True
    for name in ("List Bullet", "List Number"): d.styles[name].paragraph_format.space_after = Pt(2)
    f = s.footer.paragraphs[0]; f.paragraph_format.tab_stops.add_tab_stop(Inches(WIDTH), WD_TAB_ALIGNMENT.RIGHT)
    r = f.add_run(FOOT.replace(" · Free", "\nFree") + "\tPage "); r.font.size = Pt(8); r = f.add_run(); r.font.size = Pt(8)
    for t, x in (("begin", None), (None, "PAGE"), ("end", None)):
        if t: r._r.append(el("w:fldChar", fldCharType=t))
        else: i = OxmlElement("w:instrText"); i.set(qn("xml:space"), "preserve"); i.text = x; r._r.append(i)
    first = True; brk = False; ln = 20
    def lines(k):
        for i in range(k):
            p = fmt(d.add_paragraph(), 0, 0, i < k-1); p.paragraph_format.line_spacing = Pt(ln); border(p, ("bottom", "between"))
        fmt(p, 0, 4)
    num = 0
    for b, nxt in zip(blocks, [x[0] for x in blocks[1:]] + [None]):
        k = b[0]
        if k == "break": brk = True; continue
        p = None
        if k == "top":
            p = fmt(d.add_paragraph(), 0, 0, True); p.paragraph_format.tab_stops.add_tab_stop(Inches(WIDTH), WD_TAB_ALIGNMENT.RIGHT)
            r = p.add_run(smart(b[1])+"\t"+smart(b[2])); r.font.size = Pt(9); r.bold = True; r.font.color.rgb = ROYAL
            h = d.add_heading(smart(b[3]), 1)
            if b[4]: fmt(rich(d.add_paragraph(), b[4], 11.5), 0, 1, True)
            w = fmt(rich(d.add_paragraph(), b[5], 10), 0, 6); border(w, color="0F38A0", sz=8, space=5)
            if first:
                run = p.add_run(); pic = run.add_picture(io.BytesIO(qr("https://pathsofcuriosity.com/guests/"+L["slug"]+".html?src=qr")), width=Inches(.72)); anchor(pic._inline, f"QR code to {L['g']['name']}\u2019s page on pathsofcuriosity.com")
                h.paragraph_format.right_indent = Inches(.85)
            first = False
        elif k in ("h2", "h3"): p = d.add_heading(smart(b[1]), int(k[1]))
        elif k == "p": p = rich(d.add_paragraph(), b[1])
        elif k == "small": p = rich(d.add_paragraph(), b[1], 9.5)
        elif k == "who": p = fmt(d.add_paragraph(), 6, 1, True); r = p.add_run(b[1]); r.bold = True; r.font.color.rgb = ROYAL
        elif k == "links":
            p = d.add_paragraph()
            for i, (a, u) in enumerate(b[1]):
                r = p.add_run((" · " if i else "")+a+": "); r.font.size = Pt(9); link(p, u.replace("https://", ""), u, 9)
        elif k == "facts": tbl(d, [[f"**{a}**" for a, _ in b[1]], [c for _, c in b[1]]], dict(kind="light", widths=[13, 25, 42, 20], h=0, head=True))
        elif k == "ul":
            for i in b[1]: rich(d.add_paragraph(style="List Bullet"), i)
        elif k == "ol":
            for i, t in enumerate(b[1], 1): p2 = rich(d.add_paragraph(), f"{i}. {t}"); p2.paragraph_format.left_indent = Inches(.22); p2.paragraph_format.first_line_indent = Inches(-.22)
        elif k == "box": p = fmt(rich(d.add_paragraph(), b[1]), 7, 7); border(p, ("top", "left", "bottom", "right"), "0F38A0", 6, 5); p.paragraph_format.left_indent = p.paragraph_format.right_indent = Inches(.08)
        elif k == "table": tbl(d, b[1], b[2])
        elif k == "lines": lines(b[1])
        elif k == "q":
            p = fmt(rich(d.add_paragraph(), b[1]), 2, 0, b[2] > 0)
            if b[2]: lines(b[2])
        elif k == "fields":
            p = fmt(d.add_paragraph(), 3, 6); r = p.add_run("Name "+"_"*36+"  Date "+"_"*12+"  Class "+"_"*12); r.bold = True
        elif k == "talk":
            _, i, t, quote, at, ask, hear = b
            p = d.add_heading("", 2); p.add_run(smart(f"{i}. {t}")).font.size = Pt(11.5); p.paragraph_format.space_before = Pt(7); p.paragraph_format.space_after = Pt(1)
            x = fmt(rich(d.add_paragraph(), quote, italic=True), 0, 2, True); r = x.add_run("  "+smart(at)); r.font.size = Pt(9)
            fmt(rich(d.add_paragraph(), "**Ask:** "+ask), 0, 2, True); fmt(rich(d.add_paragraph(), "**Listen for:** "+hear, 10), 0, 3)
        if p is not None and nxt == "table": p.paragraph_format.keep_with_next = True
        if brk and p is not None: p.paragraph_format.page_break_before = True; brk = False
    c = d.core_properties; c.title = smart(f"{L['title']} · {title} · {L['g']['name']}"); c.author = "Paths of Curiosity in an AI World"; c.language = "en-US"; c.comments = "Free to share and adapt with credit, not for sale (CC BY-NC-SA 4.0). pathsofcuriosity.com"
    d.save(path)

def tbl(d, rows, o):
    w = o["widths"] or [100/len(rows[0])]*len(rows[0]); tot = sum(w)
    t = d.add_table(len(rows), len(rows[0])); t.alignment = WD_TABLE_ALIGNMENT.CENTER; t.autofit = False
    grid = o["kind"] == "grid"; pr = t._tbl.tblPr; bd = OxmlElement("w:tblBorders")
    for side in ("top", "left", "bottom", "right", "insideH", "insideV") if grid else ("bottom", "insideH"): bd.append(el("w:"+side, val="single", sz=6 if grid else 4, space=0, color="333D5C" if grid else "7D8BB5"))
    pr.append(bd)
    look = pr.find(qn("w:tblLook"))
    if look is not None: pr.remove(look); pr.append(look)
    for j, x in enumerate(w): t.columns[j].width = Inches(WIDTH*x/tot)
    for i, row in enumerate(rows):
        trp = t.rows[i]._tr.get_or_add_trPr(); trp.append(el("w:cantSplit"))
        if o["h"] and i: t.rows[i].height = Pt(o["h"])
        if i == 0 and o["head"]: trp.append(el("w:tblHeader"))
        for j, c in enumerate(row):
            ce = t.cell(i, j); ce.width = Inches(WIDTH*w[j]/tot); p = fmt(ce.paragraphs[0], 2, 2)
            if isinstance(c, tuple): link(p, c[1], c[2], 10)
            elif i == 0 and o["head"]:
                r = p.add_run(smart(c).replace("*", "")); r.bold = True; r.font.size = Pt(10); r.font.color.rgb = ROYAL
            else: rich(p, c, 10)
            if grid and len(rows) <= 9 and i < len(rows)-1: p.paragraph_format.keep_with_next = True   # short tables stay on one page
    fmt(d.add_paragraph(), 0, 0).paragraph_format.line_spacing = Pt(5)

def anchor(inline, alt):
    from lxml import etree
    W = "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
    inline.docPr.set("descr", alt)
    a = etree.fromstring(f'<wp:anchor xmlns:wp="{W}" distT="0" distB="0" distL="0" distR="0" simplePos="0" relativeHeight="2" behindDoc="0" locked="0" layoutInCell="1" allowOverlap="1"><wp:simplePos x="0" y="0"/><wp:positionH relativeFrom="margin"><wp:align>right</wp:align></wp:positionH><wp:positionV relativeFrom="margin"><wp:posOffset>200000</wp:posOffset></wp:positionV></wp:anchor>')
    ch = list(inline); ex = [c for c in ch if c.tag.endswith("extent")][0]; a.append(ex); etree.SubElement(a, f"{{{W}}}wrapNone")
    for c in ch:
        if c is not ex: a.append(c)
    inline.getparent().replace(inline, a)
