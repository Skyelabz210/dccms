import re,html
from reportlab.lib.pagesizes import A5
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle as S
from reportlab.platypus import *
from PIL import Image as PI
INK=colors.HexColor('#1d2430'); ACC=colors.HexColor('#8c2f1b'); RULE=colors.HexColor('#cfc6b8'); SH=colors.HexColor('#f5f0e7')
b=S('b',fontName='Helvetica',fontSize=9.6,leading=13.6,textColor=INK,spaceAfter=6)
h1=S('h1',parent=b,fontName='Helvetica-Bold',fontSize=19,leading=23,spaceAfter=8)
h2=S('h2',parent=b,fontName='Helvetica-Bold',fontSize=13,leading=17,spaceBefore=12,spaceAfter=5,textColor=ACC,keepWithNext=1)
li=S('li',parent=b,leftIndent=11,bulletIndent=1,spaceAfter=3.5)
c=S('c',parent=b,fontSize=8,leading=10.6,spaceAfter=0); ch=S('ch',parent=c,fontName='Helvetica-Bold')
cap=S('cap',parent=b,fontSize=7.6,leading=10,textColor=colors.HexColor('#5b6472'),spaceAfter=9)
def inl(t):
    t=re.sub(r'([PMK]) ([+-]) 1(?!\d)','\\1\u00a0\\2\u00a01',t)
    t=html.escape(t,quote=False)
    t=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',t); t=re.sub(r'(?<!\*)\*([^*]+)\*(?!\*)',r'<i>\1</i>',t)
    return re.sub(r'`(.+?)`',r'<font face="Courier" size="8.6">\1</font>',t)
W=A5[0]-26*mm
def build(src,out,title):
    L=open(src).read().split('\n'); st=[]; i=0
    while i<len(L):
        x=L[i]
        if not x.strip(): i+=1; continue
        if x.startswith('# '): st.append(Paragraph(inl(x[2:]),h1)); st.append(HRFlowable(width='100%',color=ACC,thickness=1.2,spaceAfter=8))
        elif x.startswith('## '): st.append(Paragraph(inl(x[3:]),h2))
        elif x.startswith('!['):
            m=re.match(r'!\[(.*)\]\((.*)\)',x); w,h=PI.open(m[2]).size
            tw=W*0.8 if w<400 else W*0.72; th=tw*h/w
            if th>150*mm: th=150*mm; tw=th*w/h
            st.append(KeepTogether([Image(m[2],tw,th),Spacer(1,3),Paragraph(inl(m[1]),cap)]))
        elif x.startswith('|'):
            R=[]
            while i<len(L) and L[i].startswith('|'): R.append([v.strip() for v in L[i].strip().strip('|').split('|')]); i+=1
            R=[R[0]]+R[2:]; n=len(R[0])
            ln=[max(6,max(len(r[k]) for r in R)**0.62*2.2, max(len(w) for r in R for w in r[k].split() or [''])*1.25) for k in range(n)]
            cw=[W*v/sum(ln) for v in ln]
            t=Table([[Paragraph(inl(v),ch if j==0 else c) for v in r] for j,r in enumerate(R)],colWidths=cw,repeatRows=1)
            t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),SH),('LINEBELOW',(0,0),(-1,-1),0.5,RULE),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),4),('RIGHTPADDING',(0,0),(-1,-1),4),('TOPPADDING',(0,0),(-1,-1),3.5),('BOTTOMPADDING',(0,0),(-1,-1),4)]))
            st+= [Spacer(1,2),(KeepTogether([t]) if len(R)<=7 else t),Spacer(1,8)]; continue
        elif x.startswith('- '): st.append(Paragraph(inl(x[2:]),li,bulletText='\u2022'))
        elif re.match(r'\d+\. ',x): k,v=x.split('. ',1); st.append(Paragraph(inl(v),li,bulletText=k+'.'))
        else: st.append(Paragraph(inl(x),b))
        i+=1
    def foot(cv,d):
        cv.setFont('Helvetica',7.5); cv.setFillColor(colors.HexColor('#7a828e')); cv.drawString(13*mm,8*mm,title); cv.drawRightString(A5[0]-13*mm,8*mm,str(d.page))
    SimpleDocTemplate(out,pagesize=A5,leftMargin=13*mm,rightMargin=13*mm,topMargin=13*mm,bottomMargin=15*mm,title=title,author='Prepared for Anthony "Acid" Diaz').build(st,onFirstPage=foot,onLaterPages=foot)
build('PAPER.md','PAPER.pdf','Two Shells, Four Rounds: the Venus Correction on the Star Lift')
