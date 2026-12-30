"""Blocks to a printable HTML page. The PDF is made from it by render.js. White paper and thin rules, so it is already low-ink."""
import base64, html, io, re
import qrcode
from lib import REPO, smart
FOOT = "© 2026 Paths of Curiosity in an AI World · Created by Acadia & Alora Holve · Free to share and adapt with credit, not for sale (CC BY-NC-SA 4.0)"
CSS = """@page{size:letter;margin:.62in .75in .8in;@bottom-left{content:"%s";font:8pt/1.35 'DM Sans',Arial;color:#333d5c;width:88%%;text-align:left}@bottom-right{width:12%%;text-align:right;content:"Page " counter(page);font:8pt 'DM Sans',Arial;color:#333d5c}}
*{box-sizing:border-box;margin:0;padding:0}body{font:11pt/1.42 'DM Sans',Arial,sans-serif;color:#0a1228;--ln:21pt}
.kick{display:flex;justify-content:space-between;gap:12pt;font-size:9pt;font-weight:600;color:#0f38a0}.top{border-bottom:1pt solid #0f38a0;padding-bottom:7pt;margin-bottom:9pt;position:relative}
h1{font:700 24pt/1.15 'Playfair Display',Georgia,serif;color:#081e6a;margin:5pt 0 2pt}.sub{font-size:12pt}.with{font-size:10pt}.top.has .t{padding-right:.95in}.qr{position:absolute;right:0;top:20pt;width:.78in;height:.78in}
h2{font:700 14pt/1.2 'Playfair Display',Georgia,serif;color:#081e6a;margin:11pt 0 3pt;break-after:avoid}h3{font:700 12pt/1.25 'Playfair Display',Georgia,serif;color:#081e6a;margin:9pt 0 1pt;break-after:avoid}
p{margin:0 0 4pt;orphans:2;widows:2}.small{font-size:9.5pt;color:#1f2947}.links{font-size:10pt;margin-bottom:7pt}a{color:#0f38a0}ul,ol{padding-left:16pt;margin-bottom:4pt}li{margin-bottom:2.5pt;padding-left:2pt}
.facts{display:grid;grid-template-columns:.7fr 1.35fr 2.2fr 1.1fr;gap:10pt;border-bottom:1pt solid #0f38a0;padding-bottom:7pt}.facts dt{font-size:9pt;font-weight:700;color:#0f38a0}.facts dd{font-size:10.5pt;line-height:1.3}
.box{border:1pt solid #0f38a0;border-radius:4pt;padding:6pt 9pt;margin:8pt 0;break-inside:avoid}
table{border-collapse:collapse;width:100%%;margin:3pt 0 7pt;table-layout:fixed}td,th{text-align:left;vertical-align:top;padding:3.5pt 6pt;font-size:10.5pt;line-height:1.35;font-weight:400}tr{break-inside:avoid}thead{display:table-header-group}th.c{font-weight:700;color:#0f38a0}
.light td,.light th{border-bottom:.6pt solid #7d8bb5}.light thead th{border-bottom:1pt solid #0f38a0}.grid td,.grid th{border:.75pt solid #333d5c}.grid td,.grid tbody th{padding-top:4.5pt;padding-bottom:4.5pt}
.q{break-inside:avoid;margin-top:3pt}.ln{height:var(--ln);border-bottom:.6pt solid #4a5578}.q .ln:last-child,.lines .ln:last-child{margin-bottom:5pt}.lines{break-inside:auto}
.fields{display:flex;gap:10pt;margin:2pt 0 6pt}.fields p{border-bottom:.75pt solid #333d5c;font-weight:700;font-size:10.5pt;padding:5pt 0 2pt;margin:0}
.talk{break-inside:avoid;margin-bottom:2pt}.talk .n{display:inline-block;width:15pt}.talk>div{padding-left:15pt}.talk p{margin-bottom:2.5pt}.quote{font-style:italic}.quote span{font-style:normal;font-size:9.5pt}.hear{font-size:10pt}
.teacher-pack{font-size:10.5pt;line-height:1.38}.teacher-pack td,.teacher-pack th{font-size:10pt;padding:3pt 6pt}.teacher-pack h2{margin-top:9pt}
.brk{break-before:page}.who{font-weight:700;color:#0f38a0;margin-top:7pt;break-after:avoid}.transcript p:not(.who){margin-bottom:6pt}
""" % FOOT.replace("&", "&")
e = html.escape
def md(s):
    s = e(smart(s), quote=False); s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s); s = re.sub(r"\*(.+?)\*", r"<em>\1</em>", s)
    s = re.sub(r"(?<![\w/@])((?:pathsofcuriosity\.com|doi\.org|arxiv\.org|cdc\.gov|[a-z.]+\.(?:gov(?:\.uk)?|edu))(?:/[\w./#?=&;-]*[\w/])?)", lambda m: f'<a href="https://{m[1]}">{m[1]}</a>', s)
    return s.replace("  \n", "<br/>")
def qr(url):
    q = qrcode.QRCode(border=0, box_size=8); q.add_data(url); q.make(); f = io.BytesIO(); q.make_image().save(f, "PNG"); return f.getvalue()
def cell(c): return f'<a href="{e(c[2])}">{e(c[1])}</a>' if isinstance(c, tuple) else (md(c) or '<span aria-hidden="true">&nbsp;</span>')
def table(rows, o):
    w = o["widths"] or [100/len(rows[0])]*len(rows[0]); cols = "".join(f'<col style="width:{x}%"/>' for x in w)
    h = f' style="height:{o["h"]}pt"' if o["h"] else ""
    head = ""; body = rows
    if o["head"]: head = "<thead><tr>" + "".join(f'<th class="c" scope="col">{cell(c)}</th>' if c else "<td></td>" for c in rows[0]) + "</tr></thead>"; body = rows[1:]
    tr = ""
    for r in body:
        first = f'<th scope="row">{cell(r[0])}</th>' if isinstance(r[0], str) and r[0].startswith("**") else f"<td>{cell(r[0])}</td>"
        tr += f"<tr{h}>{first}" + "".join(f"<td>{cell(c)}</td>" for c in r[1:]) + "</tr>"
    return f'<table class="{o["kind"]}"><colgroup>{cols}</colgroup>{head}<tbody>{tr}</tbody></table>'
def lines(n): return '<div class="ln"></div>'*n
def target(L):
    """Where the QR code goes and what a screen reader says for it. The course sets its own ("qr" in the entry)."""
    return L.get("qr") or ("https://pathsofcuriosity.com/guests/"+L["slug"]+".html?src=qr", f"QR code to {L['g']['name']}\u2019s page on pathsofcuriosity.com")
def doc_title(L, title): return smart(f"{L['title']} · {title} · {L['g']['name']}" if "g" in L else f"{L['title']} · {title} · Paths of Curiosity in an AI World")
def page(L, doc, title, blocks):
    out = []; first = True; brk = ""
    for b in blocks:
        k = b[0]; x = ""
        if k == "break": brk = " brk"; continue
        if k == "top":
            tag = "h1" if first else "h2"; style = "" if first else ' style="font-size:24pt;margin:5pt 0 2pt"'
            code = f'<img class="qr" alt="{e(target(L)[1])}" src="data:image/png;base64,{base64.b64encode(qr(target(L)[0])).decode()}"/>' if first else ""
            x = f'<div class="top{" has" if first else ""}{brk}"><p class="kick"><span>{md(b[1])}</span><span>{md(b[2])}</span></p><div class="t"><{tag}{style}>{md(b[3])}</{tag}>' + (f'<p class="sub">{md(b[4])}</p>' if b[4] else "") + f'<p class="with">{md(b[5])}</p></div>{code}</div>'
            first = False; brk = ""
        elif k in ("h2", "h3"): x = f'<{k} class="{brk.strip()}">{md(b[1])}</{k}>'; brk = ""
        elif k == "p": x = f"<p>{md(b[1])}</p>"
        elif k == "small": x = f'<p class="small">{md(b[1])}</p>'
        elif k == "who": x = f'<p class="who">{md(b[1])}</p>'
        elif k == "links": x = '<p class="links">' + " · ".join(f'{a}: <a href="{u}">{u.replace("https://", "")}</a>' for a, u in b[1]) + "</p>"
        elif k == "facts": x = '<dl class="facts">' + "".join(f"<div><dt>{a}</dt><dd>{md(c)}</dd></div>" for a, c in b[1]) + "</dl>"
        elif k in ("ul", "ol"): x = f"<{k}>" + "".join(f"<li>{md(i)}</li>" for i in b[1]) + f"</{k}>"
        elif k == "box": x = f'<div class="box"><p style="margin:0">{md(b[1])}</p></div>'
        elif k == "table": x = table(b[1], b[2])
        elif k == "lines": x = f'<div class="lines">{lines(b[1])}</div>'
        elif k == "q": x = f'<div class="q"><p>{md(b[1])}</p>{lines(b[2])}</div>'
        elif k == "fields": x = '<div class="fields">' + "".join(f'<p style="width:{w}%">{a}</p>' for a, w in b[1]) + "</div>"
        elif k == "talk":
            _, i, t, quote, at, ask, hear = b
            x = f'<div class="talk"><h3><span class="n">{i}</span>{md(t)}</h3><div><p class="quote">{md(quote)} <span>{md(at)}</span></p><p><strong>Ask:</strong> {md(ask)}</p><p class="hear"><strong>Listen for:</strong> {md(hear)}</p></div></div>'
        else: raise SystemExit("unknown block " + k)
        out.append(x)
    return f'<!DOCTYPE html><html lang="en-US"><head><meta charset="UTF-8"/><title>{e(doc_title(L, title))}</title><meta name="author" content="Paths of Curiosity in an AI World"/><link rel="stylesheet" href="{(REPO/"fonts/fonts.css").as_uri()}"/><style>{CSS}</style></head><body class="{doc}"><main>{"".join(out)}</main></body></html>'
