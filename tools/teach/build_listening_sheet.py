"""Build the one-page Listening Sheet (Word and PDF). Usage: python3 tools/teach/build_listening_sheet.py .
Needs python-docx, qrcode, pillow and LibreOffice."""
import sys,docx,subprocess,pathlib,qrcode
from docx.shared import Pt,Inches,RGBColor
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.enum.table import WD_ROW_HEIGHT_RULE
R=pathlib.Path(sys.argv[1] if len(sys.argv)>1 else '.').resolve()/'teach'; R.mkdir(exist_ok=True)
d=docx.Document(); s=d.sections[0]; s.page_width,s.page_height=Inches(8.5),Inches(11)
s.left_margin=s.right_margin=Inches(.75); s.top_margin=Inches(.5); s.bottom_margin=Inches(.45); s.footer_distance=Inches(.3)
st=d.styles['Normal']; st.font.name='Arial'; st.font.size=Pt(12); st.element.rPr.rFonts.set(qn('w:eastAsia'),'Arial'); st.paragraph_format.space_after=Pt(0)
for n,sz,b,a in (('Heading 1',25,0,1),('Heading 2',14,8,2)):
    h=d.styles[n]; h.font.name='Georgia'; h.font.size=Pt(sz); h.font.bold=True; h.font.color.rgb=RGBColor(8,30,106)
    for k in ('asciiTheme','hAnsiTheme','eastAsiaTheme','cstheme'): h.element.rPr.rFonts.attrib.pop(qn('w:'+k),None)
    h.element.rPr.rFonts.set(qn('w:hAnsi'),'Georgia'); h.paragraph_format.space_before=Pt(b); h.paragraph_format.space_after=Pt(a)
def para(parts,after=0,size=12):
    p=d.add_paragraph(); p.paragraph_format.space_after=Pt(after)
    for t,b in parts: r=p.add_run(t); r.bold=b; r.font.size=Pt(size)
    return p
def lines(n,h=.32):
    for _ in range(n):
        p=d.add_paragraph(); f=p.paragraph_format; f.line_spacing_rule=4; f.line_spacing=Inches(h)
        pb=OxmlElement('w:pBdr')
        for side in ('bottom','between'):
            b=OxmlElement('w:'+side); [b.set(qn('w:'+k),v) for k,v in dict(val='single',sz='4',space='0',color='777777').items()]; pb.append(b)
        p._p.get_or_add_pPr().append(pb)
d.add_heading('Listening Sheet',1)
para([('Works with any episode of Paths of Curiosity in an AI World',False)],7)
u='_'
para([('Name ',True),(u*30,False),('   Date ',True),(u*14,False)],9)
para([('Guest ',True),(u*30,False),('   Field ',True),(u*14,False)])
d.add_heading('Before you listen',2)
para([('What do you think this person does all day?',False)]); lines(1)
d.add_heading('While you listen',2)
para([('Three turns in their path, from school to today',False)])
for i in range(1,4):
    p=d.add_paragraph(f'{i}.'); f=p.paragraph_format; f.line_spacing_rule=4; f.line_spacing=Inches(.32)
    pb=OxmlElement('w:pBdr')
    for side in ('bottom','between'):
        b=OxmlElement('w:'+side); [b.set(qn('w:'+k),v) for k,v in dict(val='single',sz='4',space='0',color='777777').items()]; pb.append(b)
    p._p.get_or_add_pPr().append(pb)
p=para([('',False)],0,5)
t=d.add_table(2,2); t.style='Table Grid'
for c,x in zip(t.rows[0].cells,('What AI does in this job','What still takes a person')):
    c.text=''; r=c.paragraphs[0].add_run(x); r.bold=True
h=OxmlElement('w:tblHeader'); t.rows[0]._tr.get_or_add_trPr().append(h)
t.rows[1].height=Inches(1.25); t.rows[1].height_rule=WD_ROW_HEIGHT_RULE.EXACTLY
d.add_heading('After you listen',2)
for q,n in (('What surprised you?',2),('What would you ask this guest?',1),('Would you want this job, or part of it? Why or why not?',2),('One small thing you could try this week',1)):
    para([(q,False)]).paragraph_format.space_before=Pt(3); lines(n)
f=s.footer.paragraphs[0]; r=f.add_run('pathsofcuriosity.com/teach-this  ·  © 2026 Paths of Curiosity  ·  Created by Acadia & Alora Holve  ·  CC BY-NC-SA 4.0'); r.font.size=Pt(9)
# QR, top right
import io
q=qrcode.QRCode(border=1,box_size=10); q.add_data('https://pathsofcuriosity.com/?src=qr'); q.make(); q.make_image().save('/tmp/listening-qr.png')
run=d.paragraphs[0].add_run(); sh=run.add_picture('/tmp/listening-qr.png',width=Inches(.85)); inl=sh._inline
inl.docPr.set('descr','QR code to pathsofcuriosity.com')
from lxml import etree
W='http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing'
a=etree.fromstring(f'<wp:anchor xmlns:wp="{W}" distT="0" distB="0" distL="0" distR="0" simplePos="0" relativeHeight="2" behindDoc="0" locked="0" layoutInCell="1" allowOverlap="1"><wp:simplePos x="0" y="0"/><wp:positionH relativeFrom="margin"><wp:align>right</wp:align></wp:positionH><wp:positionV relativeFrom="margin"><wp:posOffset>-60000</wp:posOffset></wp:positionV></wp:anchor>')
ch=list(inl); ex=[c for c in ch if c.tag.endswith('extent')][0]; a.append(ex)
wr=etree.SubElement(a,f'{{{W}}}wrapNone')
for c in ch:
    if c is not ex: a.append(c)
inl.getparent().replace(inl,a)
c=d.core_properties; c.title='Listening Sheet: works with any episode'; c.author='Paths of Curiosity in an AI World'; c.language='en-US'
o=R/'Listening_Sheet.docx'; d.save(o)
subprocess.run(['soffice','--headless','--convert-to','pdf:writer_pdf_Export:{"UseTaggedPDF":{"type":"boolean","value":"true"},"PDFUACompliance":{"type":"boolean","value":"true"}}','--outdir',str(R),str(o)],check=True,capture_output=True)
