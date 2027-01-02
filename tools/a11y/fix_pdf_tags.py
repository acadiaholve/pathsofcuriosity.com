"""Repair the hidden tags in our PDFs so screen readers get the same structure sighted readers see.

    python3 tools/a11y/fix_pdf_tags.py [file.pdf ...]     (default: every PDF in the repo; needs pikepdf and pymupdf)

Run it after rebuilding any PDF. It changes nothing on the printed page, and running it twice is harmless.

Chrome's PDF export leaves these gaps, and this closes them:
  - background boxes, borders and running footers are not marked as decoration
  - links have no description
  - bold and italic use tag names that are not in the PDF standard
  - list items are missing their body tag
  - blank table cells are dropped, which shifts the column headings
  - heading levels sometimes jump, for example from 1 to 3
  - the title is missing from the file's metadata
  - links to our own pages point at the computer that made the PDF (file:///... or http://localhost:...) instead of the website
"""
import re
import subprocess
import sys

import pikepdf
import pymupdf
from pikepdf import Array, Dictionary, Name, Operator, String

PAINT = {"f", "F", "f*", "S", "s", "B", "B*", "b", "b*"}
PATH = {"m", "l", "c", "v", "y", "h", "re"}
SINGLE = {"Do", "sh", "INLINE IMAGE"}


def kids(el):
    k = el.get("/K")
    if k is None:
        return []
    return list(k) if isinstance(k, Array) else [k]


def tag(el):
    return str(el.S)[1:] if isinstance(el, Dictionary) and "/S" in el else None


def walk(el):
    for k in kids(el):
        if tag(k):
            yield k
            yield from walk(k)


def new_el(pdf, name, parent, children=()):
    el = pdf.make_indirect(Dictionary(Type=Name.StructElem, S=Name("/" + name), P=parent))
    if children:
        el.K = Array(children)
        for c in children:
            if tag(c):
                c.P = el
    return el


def mark_decoration(pdf, page):
    """Wrap anything drawn outside the tags as an Artifact. Returns True if something changed."""
    out, depth, run, in_text, changed = [], 0, [], False, False
    begin = ([Name.Artifact], Operator("BMC"))
    end = ([], Operator("EMC"))
    for item in pikepdf.parse_content_stream(page):
        op = str(item.operator)
        if op in ("BDC", "BMC"):
            depth += 1
        elif op == "EMC":
            depth -= 1
        if op == "BT":
            in_text = True
        elif op == "ET":
            in_text = False
        if depth == 0 and op != "EMC":
            if op in PATH or op in ("W", "W*"):
                run.append(item)
                continue
            if op in PAINT and run:
                out += [begin, *run, item, end]
                run, changed = [], True
                continue
            if op in SINGLE or (in_text and op in ("Tj", "TJ", "'", '"')):
                out += [*run, begin, item, end]
                run, changed = [], True
                continue
        out += run
        run = []
        out.append(item)
    out += run
    if changed:
        page.Contents = pdf.make_stream(pikepdf.unparse_content_stream(out))
    return changed


def spans(cell):
    a = cell.get("/A", Array())
    return any(int(d.get(k, 1)) > 1 for d in (a if isinstance(a, Array) else [a]) if isinstance(d, Dictionary) for k in ("/ColSpan", "/RowSpan"))


def headings(cell):
    a = cell.get("/A", Array())
    return [str(h) for d in (a if isinstance(a, Array) else [a]) if isinstance(d, Dictionary) for h in d.get("/Headers", [])]


def left_edges(page):
    """Where each tagged piece of text on a page starts, as {tag number: x}."""
    at, stack, saved = {}, [], []
    ctm = tm = pikepdf.Matrix()
    for item in pikepdf.parse_content_stream(page):
        op, a = str(item.operator), item.operands
        if op == "q": saved.append(ctm)
        elif op == "Q": ctm = saved.pop()
        elif op == "cm": ctm = pikepdf.Matrix(*map(float, a)) @ ctm
        elif op == "BT": tm = pikepdf.Matrix()
        elif op == "Tm": tm = pikepdf.Matrix(*map(float, a))
        elif op in ("Td", "TD"): tm = pikepdf.Matrix(1, 0, 0, 1, float(a[0]), float(a[1])) @ tm
        elif op in ("BDC", "BMC"): stack.append(a[1].get("/MCID") if op == "BDC" and isinstance(a[1], Dictionary) else None)
        elif op == "EMC": stack.pop()
        elif op in ("Tj", "TJ") and stack and stack[-1] is not None:
            x = (tm @ ctm).e
            at[int(stack[-1])] = min(x, at.get(int(stack[-1]), x))
    return at


def left(cell, edges):
    found = []
    def look(el, page):
        page = el.get("/Pg", page)
        for k in kids(el):
            if isinstance(k, Dictionary):
                if "/MCID" in k:
                    found.append((k.get("/Pg", page), int(k.MCID)))
                elif "/S" in k:
                    look(k, page)
            elif isinstance(k, int):
                found.append((page, k))
    look(cell, None)
    xs = []
    for page, n in found:
        if page is not None:
            key = page.objgen
            if key not in edges:
                edges[key] = left_edges(pikepdf.Page(page))
            if n in edges[key]:
                xs.append(edges[key][n])
    return min(xs, default=None)


def fix_table(pdf, table, edges):
    rows = [e for e in walk(table) if tag(e) == "TR"]
    cells = [[c for c in kids(r) if tag(c) in ("TH", "TD")] for r in rows]
    if len(rows) < 2 or any(spans(c) for r in cells for c in r):
        return  # merged cells carry their own sizes; leave them alone
    width = max(map(len, cells))
    head = cells[0] if all(tag(c) == "TH" for c in cells[0]) else []
    # Each cell names its column heading. If a second cell names the first heading, the empty top-left corner was dropped.
    first = str(head[0].get("/ID", "")) if head else ""
    corner = bool(first) and any(first in headings(c) for r in cells[1:] for c in r[1:])
    if head and not corner and not any(first and first in headings(r[0]) for r in cells[1:] if r) and max(len(r) for r in cells[1:]) == 1:
        # Only row labels are left, so nothing names a heading. Compare where the label and the first heading start.
        a, b = left(cells[1][0], edges), left(head[0], edges)
        corner = a is not None and b is not None and b - a > 15
    if corner:
        width = max(width, len(head) + 1)
    column = {str(c.ID): n + corner for n, c in enumerate(head) if "/ID" in c}
    full = next((r for r in cells[1:] if len(r) == width), [])
    if len(head) < width and full:  # a complete row shows exactly which column each heading belongs to
        column.update({h: n for n, c in enumerate(full) if n or not corner for h in headings(c) if h in column})
    for i, (row, cs) in enumerate(zip(rows, cells)):
        if i == 0 and head:
            if width > len(cs):
                at = {column.get(str(c.get("/ID", "")), n + corner): c for n, c in enumerate(cs)}
                row.K = Array([at.get(n) or new_el(pdf, "TD", row) for n in range(width)])
            continue
        if corner and tag(cs[0]) == "TD":  # under an empty corner, the first cell names the row
            cs[0].S = Name.TH
            cs[0].A = Dictionary(O=Name.Table, Scope=Name.Row)
        if width == len(cs):
            continue
        # Other rows have lost blanks to fill in. Put each cell back under its own heading.
        places = [0] if len(cs) == 1 else [next((column[h] for h in headings(c) if h in column and (n or not corner)), 0 if n == 0 else None) for n, c in enumerate(cs)]
        if None in places or len(set(places)) != len(places):
            if i == 0 and width % len(cs) == 0:  # labels over equal groups of columns, like A, B and C over a number grid
                for c in cs:
                    c.S = Name.TH
                    c.A = Dictionary(O=Name.Table, Scope=Name.Column, ColSpan=width // len(cs))
                continue
            print(f"  check by eye: a table row has {len(cs)} of {width} cells")
            continue
        at = dict(zip(places, cs))
        row.K = Array([at.get(n) or new_el(pdf, "TD", row) for n in range(width)])


def web_link(uri):
    """Chrome turns a link like ../guests/x.html into file:///.../pathsofcuriosity.com/guests/x.html. Return the website address."""
    made_here = re.match(r"https?://(?:localhost|127\.0\.0\.1)(?::\d+)?/(.*)", uri)  # printed from a test server on that computer
    if made_here:
        return "https://pathsofcuriosity.com/" + re.sub(r"^index\.html(?=$|[?#])", "", made_here[1])
    if not uri.startswith("file:"):
        return uri
    inside = uri.split("/pathsofcuriosity.com/", 1)
    if len(inside) == 1:
        raise SystemExit(f"This link points to a file outside the site folder, so it needs fixing by hand: {uri}")
    return "https://pathsofcuriosity.com/" + re.sub(r"^index\.html(?=$|[?#])", "", inside[1])


def fix(path):
    pdf = pikepdf.open(path, allow_overwriting_input=True)
    root = pdf.Root.StructTreeRoot
    roles = root.get("/RoleMap", Dictionary())
    for k, v in (("/Strong", Name.Span), ("/Em", Name.Span)):
        if k not in roles:
            roles[k] = v
    root.RoleMap = roles

    prev, edges = 0, {}
    for el in list(walk(root)):
        t = tag(el)
        m = re.fullmatch(r"H([1-6])", t)
        if m:
            level = min(int(m[1]), prev + 1)
            if level != int(m[1]):
                el.S = Name(f"/H{level}")
            prev = level
        elif t == "LI":
            ks = kids(el)
            loose = [k for k in ks if tag(k) not in ("Lbl", "LBody")]
            if loose:
                body = new_el(pdf, "LBody", el, loose)
                el.K = Array([k for k in ks if tag(k) in ("Lbl", "LBody")] + [body])
        elif t == "Table":
            fix_table(pdf, el, edges)

    text = pymupdf.open(path)
    for i, page in enumerate(pdf.pages):
        mark_decoration(pdf, page)
        for a in page.get("/Annots", []):
            if "/URI" in a.get("/A", Dictionary()):
                a.A.URI = String(web_link(str(a.A.URI)))
            if a.get("/Subtype") != "/Link" or str(a.get("/Contents", "")).strip():
                continue
            x0, y0, x1, y1 = map(float, a.Rect)
            h = text[i].rect.height
            words = " ".join(text[i].get_textbox(pymupdf.Rect(x0, h - y1, x1, h - y0)).split())
            uri = str(a.get("/A", Dictionary()).get("/URI", ""))
            a.Contents = String(words or uri or "Link within this document")

    title = str(pdf.docinfo.get("/Title", ""))
    with pdf.open_metadata(set_pikepdf_as_editor=False) as meta:
        if title and not meta.get("dc:title"):
            meta["dc:title"] = title
    pdf.save(path, deterministic_id=True)


if __name__ == "__main__":
    files = sys.argv[1:] or [f for f in subprocess.run(["git", "ls-files", "-z", "*.pdf"], capture_output=True, text=True, check=True).stdout.split("\0") if f]
    for f in files:
        fix(f)
    print(f"{len(files)} PDFs checked")
