"""
AI Investment Intelligence Report — PDF Generator
Big 4 Style | Dr Muhammad Farooq: AI in Healthcare Top Voice
"""
import io, sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph,
    Spacer, Table, TableStyle, Image, PageBreak
)
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT
from reportlab.platypus.flowables import Flowable

# ── PALETTE
INK       = colors.HexColor('#0a0a0f')
GOLD      = colors.HexColor('#c9a84c')
GOLD_DARK = colors.HexColor('#7a6330')
GOLD_PALE = colors.HexColor('#faf6e8')
TEAL      = colors.HexColor('#1a5c5a')
TEAL_LT   = colors.HexColor('#2d8c89')
TEAL_PALE = colors.HexColor('#e8f4f3')
PAPER     = colors.HexColor('#f5f2ec')
RULE      = colors.HexColor('#d4c9a8')
MUTED     = colors.HexColor('#6b6558')
WHITE     = colors.white
GRAY_LT   = colors.HexColor('#c0c0c0')

W, H      = A4
MARGIN    = 38
CONTENT_W = W - 2 * MARGIN

AUTHOR_NAME  = "Dr Muhammad Farooq"
AUTHOR_TITLE = "AI in Healthcare  |  Top Voice"

# ── CHART HELPERS
def fig_to_img(fig, wp, hp, dpi=150):
    buf = io.BytesIO()
    fig.savefig(buf, format='png', dpi=dpi, bbox_inches='tight', facecolor='white')
    buf.seek(0)
    img = Image(buf, width=wp, height=hp)
    plt.close(fig)
    return img

def _chart_base(ax, title):
    ax.set_title(title, fontsize=8, fontweight='bold', color='#0a0a0f', pad=6)
    for sp in ax.spines.values(): sp.set_visible(False)
    ax.tick_params(colors='#6b6558', labelsize=6.5)
    ax.set_axisbelow(True)

def chart_donut(wp, hp):
    fig, ax = plt.subplots(figsize=(wp/72, hp/72), facecolor='white')
    labels = ['AI Infrastructure','Generative AI','AI Chips','Other']
    sizes  = [78, 18, 3, 1]
    clrs   = ['#2d8c89','#c9a84c','#8a4a1a','#c0c0c0']
    wedges, _, auts = ax.pie(sizes, colors=clrs, autopct='%1.0f%%',
        startangle=90, pctdistance=0.74,
        wedgeprops=dict(width=0.52, edgecolor='white', linewidth=1.5))
    for at in auts: at.set_fontsize(6.5); at.set_color('white'); at.set_fontweight('bold')
    ax.legend(wedges, labels, loc='center left', bbox_to_anchor=(0.84, 0.5),
              fontsize=6, frameon=False)
    ax.set_title('Deal Sector Mix', fontsize=8, fontweight='bold', color='#0a0a0f', pad=6)
    fig.tight_layout(pad=0.4)
    return fig_to_img(fig, wp, hp)

def chart_volume(wp, hp):
    fig, ax = plt.subplots(figsize=(wp/72, hp/72), facecolor='white')
    yrs  = ['2022','2023','2024','2025','2026\nYTD']
    vals = [2.1, 5.8, 18.4, 34.2, 40.0]
    bclr = ['#c0c0c0','#c0c0c0','#c0c0c0','#2d8c89','#c9a84c']
    bars = ax.bar(yrs, vals, color=bclr, width=0.55, zorder=3)
    for b, v in zip(bars, vals):
        ax.text(b.get_x()+b.get_width()/2, v+0.4, f'${v}B',
                ha='center', va='bottom', fontsize=6, fontweight='bold', color='#0a0a0f')
    ax.set_ylim(0, 48); ax.set_ylabel('Capital ($B)', fontsize=6.5, color='#6b6558')
    ax.yaxis.grid(True, color='#eeebe3', zorder=0, linewidth=0.6)
    _chart_base(ax, 'UAE AI Investment Volume ($B)')
    fig.tight_layout(pad=0.4)
    return fig_to_img(fig, wp, hp)

def chart_type(wp, hp):
    fig, ax = plt.subplots(figsize=(wp/72, hp/72), facecolor='white')
    cats = ['Sovereign Fund','M&A / Consortium','Gov. Program','VC / Private']
    vals = [45, 35, 12, 8]
    bclr = ['#c9a84c','#2d8c89','#8a4a1a','#c0c0c0']
    bars = ax.barh(cats, vals, color=bclr, height=0.45, zorder=3)
    for b, v in zip(bars, vals):
        ax.text(v+0.5, b.get_y()+b.get_height()/2, f'{v}%',
                va='center', fontsize=6.5, fontweight='bold', color='#0a0a0f')
    ax.set_xlim(0, 54); ax.invert_yaxis()
    ax.xaxis.grid(True, color='#eeebe3', zorder=0, linewidth=0.6)
    ax.set_xlabel('% of Capital', fontsize=6.5, color='#6b6558')
    _chart_base(ax, 'Deal Type Breakdown')
    ax.yaxis.grid(False)
    fig.tight_layout(pad=0.4)
    return fig_to_img(fig, wp, hp)

def chart_peers(wp, hp):
    fig, ax = plt.subplots(figsize=(wp/72, hp/72), facecolor='white')
    nats = ['UAE','KSA','Qatar','Kuwait','Egypt','Other']
    vals = [60, 29, 7, 2, 1, 1]
    bclr = ['#c9a84c','#2d8c89','#c0c0c0','#c0c0c0','#c0c0c0','#c0c0c0']
    bars = ax.bar(nats, vals, color=bclr, width=0.55, zorder=3)
    for b, v in zip(bars, vals):
        ax.text(b.get_x()+b.get_width()/2, v+0.3, f'{v}%',
                ha='center', va='bottom', fontsize=6, fontweight='bold', color='#0a0a0f')
    ax.set_ylim(0, 70); ax.set_ylabel('% of MENA AI Funding', fontsize=6.5, color='#6b6558')
    ax.yaxis.grid(True, color='#eeebe3', zorder=0, linewidth=0.6)
    _chart_base(ax, 'UAE vs Regional Peers — MENA 2025')
    fig.tight_layout(pad=0.4)
    return fig_to_img(fig, wp, hp)

# ── PAGE CALLBACKS
def on_cover(canv, doc):
    canv.saveState()
    # Full dark bg
    canv.setFillColor(INK); canv.rect(0,0,W,H,fill=1,stroke=0)
    # Grid
    canv.setStrokeColor(GOLD); canv.setLineWidth(0.25); canv.setStrokeAlpha(0.07)
    for x in range(0,int(W)+50,40): canv.line(x,0,x,H)
    for y in range(0,int(H)+50,40): canv.line(0,y,W,y)
    canv.setStrokeAlpha(1)
    # Right teal panel
    canv.setFillColor(TEAL); canv.setFillAlpha(0.18)
    p=canv.beginPath()
    p.moveTo(W*0.62,H);p.lineTo(W,H);p.lineTo(W,0);p.lineTo(W*0.76,0);p.close()
    canv.drawPath(p,fill=1,stroke=0); canv.setFillAlpha(1)
    # Circles
    canv.setFillColor(GOLD); canv.setFillAlpha(0.05)
    canv.circle(W-45,H*0.37,105,fill=1,stroke=0)
    canv.circle(W-10,H*0.60,68,fill=1,stroke=0); canv.setFillAlpha(1)
    # Gold left bar
    canv.setFillColor(GOLD); canv.rect(0,0,6,H,fill=1,stroke=0)
    # Top bar
    canv.setFillColor(colors.HexColor('#0f0f16')); canv.rect(6,H-50,W-6,50,fill=1,stroke=0)
    canv.setFillColor(GOLD); canv.setFont('Helvetica-Bold',8)
    canv.drawString(18,H-24,'AI INTELLIGENCE GROUP')
    canv.setFillColor(colors.HexColor('#6b6558')); canv.setFont('Helvetica',7)
    canv.drawRightString(W-14,H-24,'CONFIDENTIAL — FOR PROFESSIONAL USE')
    # Author branding on cover
    canv.setFillColor(GOLD); canv.setFont('Helvetica-Bold',8.5)
    canv.drawRightString(W-14,H-38,AUTHOR_NAME)
    canv.setFillColor(colors.HexColor('#9a9488')); canv.setFont('Helvetica',7)
    canv.drawRightString(W-14,H-48,AUTHOR_TITLE)
    # Eyebrow
    canv.setFillColor(TEAL_LT); canv.setFont('Helvetica',8)
    canv.drawString(18,H-96,'AI INVESTMENT INTELLIGENCE REPORT')
    # Title
    canv.setFillColor(WHITE); canv.setFont('Helvetica-Bold',50)
    canv.drawString(18,H-154,'United Arab')
    canv.setFillColor(GOLD); canv.setFont('Helvetica-Bold',60)
    canv.drawString(18,H-220,'Emirates')
    # Subtitle
    canv.setFillColor(colors.HexColor('#9a9488')); canv.setFont('Helvetica-Oblique',11)
    canv.drawString(18,H-246,'Artificial Intelligence Capital Flows & Strategic Briefing')
    # Rule
    canv.setStrokeColor(GOLD); canv.setStrokeAlpha(0.3); canv.setLineWidth(0.6)
    canv.line(18,H-260,W-18,H-260); canv.setStrokeAlpha(1)
    # Stats
    stats=[('Capital Tracked','$40B+'),('Major Deals','6'),('MGX Target AUM','$100B'),('AI Adoption Rank','#1')]
    sx=18
    for lbl,val in stats:
        canv.setFillColor(GOLD); canv.setFont('Helvetica-Bold',24); canv.drawString(sx,H-304,val)
        canv.setFillColor(colors.HexColor('#6b6558')); canv.setFont('Helvetica',6.5)
        canv.drawString(sx,H-316,lbl.upper()); sx+=128
    # Period box
    canv.setFillColor(TEAL); canv.setFillAlpha(0.45)
    canv.rect(18,H-368,192,28,fill=1,stroke=0); canv.setFillAlpha(1)
    canv.setFillColor(WHITE); canv.setFont('Helvetica-Bold',8)
    canv.drawString(28,H-350,'FEBRUARY 2026  ·  EDITION 01')
    # Bottom bar
    canv.setFillColor(colors.HexColor('#0f0f16')); canv.rect(6,0,W-6,44,fill=1,stroke=0)
    canv.setFillColor(WHITE); canv.setFont('Helvetica-Bold',11)
    canv.drawString(18,24,'\U0001f1e6\U0001f1ea  United Arab Emirates')
    canv.setFillColor(GOLD); canv.setFont('Helvetica-Bold',7)
    canv.drawString(18,10,f'{AUTHOR_NAME}  ·  {AUTHOR_TITLE}')
    canv.setFillColor(colors.HexColor('#6b6558')); canv.setFont('Helvetica',7)
    canv.drawRightString(W-14,16,'bloomberg · reuters · agbi · magnitt · the national · techcrunch')
    canv.restoreState()

def on_page(canv, doc):
    pn = doc.page
    canv.saveState()
    # Header
    canv.setFillColor(INK); canv.rect(0,H-26,W,26,fill=1,stroke=0)
    canv.setFillColor(GOLD); canv.rect(0,H-26,4,26,fill=1,stroke=0)
    canv.setFillColor(GOLD); canv.setFont('Helvetica-Bold',6.5)
    canv.drawString(11,H-15,'AI INVESTMENT INTELLIGENCE  \u00b7  UAE EDITION  \u00b7  FEBRUARY 2026')
    # ── Dr Muhammad Farooq branding ── top right every page
    canv.setFillColor(GOLD); canv.setFont('Helvetica-Bold',7)
    canv.drawRightString(W-9,H-11,AUTHOR_NAME)
    canv.setFillColor(colors.HexColor('#9a9488')); canv.setFont('Helvetica',5.8)
    canv.drawRightString(W-9,H-21,AUTHOR_TITLE)
    # Footer
    canv.setFillColor(INK); canv.rect(0,0,W,21,fill=1,stroke=0)
    canv.setFillColor(TEAL_LT); canv.rect(0,0,4,21,fill=1,stroke=0)
    canv.setFillColor(colors.HexColor('#6b6558')); canv.setFont('Helvetica',5.5)
    canv.drawString(11,7,'For informational purposes only. Not investment advice. Conduct independent due diligence before any investment decisions.')
    canv.setFillColor(GOLD); canv.setFont('Helvetica-Bold',7)
    canv.drawRightString(W-9,7,f'Page {pn}')
    # Faint side watermark
    canv.setFillColor(INK); canv.setFillAlpha(0.035); canv.setFont('Helvetica-Bold',8)
    canv.translate(W-12,H/2); canv.rotate(90)
    canv.drawCentredString(0,0,f'{AUTHOR_NAME}  ·  {AUTHOR_TITLE}')
    canv.restoreState()

# ── FLOWABLES
class SecHead(Flowable):
    def __init__(self,num,title,tag=''):
        super().__init__(); self.num=num; self.title=title; self.tag=tag
        self.width=CONTENT_W; self.height=33
    def draw(self):
        c=self.canv
        c.setStrokeColor(INK); c.setLineWidth(1.4); c.line(0,0,self.width,0)
        c.setStrokeColor(GOLD_DARK); c.setLineWidth(0.7); c.rect(0,10,24,15,fill=0,stroke=1)
        c.setFillColor(GOLD_DARK); c.setFont('Helvetica',6.5); c.drawCentredString(12,15,self.num)
        c.setFillColor(INK); c.setFont('Helvetica-Bold',14); c.drawString(32,12,self.title)
        if self.tag:
            c.setFillColor(MUTED); c.setFont('Helvetica',6.5)
            c.drawRightString(self.width,15,self.tag.upper())

class TopStoryBlock(Flowable):
    def __init__(self,headline,amount,players,valuation,date,signal):
        super().__init__()
        self.headline=headline; self.amount=amount; self.players=players
        self.valuation=valuation; self.date=date; self.signal=signal
        self.width=CONTENT_W; self.height=170
    def draw(self):
        c=self.canv; h=self.height; w=self.width
        c.setFillColor(INK); c.rect(0,0,w,h,fill=1,stroke=0)
        c.setFillColor(GOLD); c.rect(0,0,5,h,fill=1,stroke=0)
        c.setFillColor(TEAL_LT); c.rect(w-5,0,5,h,fill=1,stroke=0)
        c.setFillColor(GOLD); c.setFont('Helvetica-Bold',6.5)
        c.drawRightString(w-12,h-13,'\u2605 TOP STORY')
        c.setFillColor(TEAL_LT); c.setFont('Helvetica',6.5)
        c.drawString(13,h-17,'LEAD TRANSACTION  \u00b7  GENERATIVE AI')
        c.setFillColor(WHITE); c.setFont('Helvetica-Bold',12)
        words=self.headline.split(); line=''; lines=[]
        for wd in words:
            t=(line+' '+wd).strip()
            if c.stringWidth(t,'Helvetica-Bold',12)<w-32: line=t
            else: lines.append(line); line=wd
        lines.append(line)
        y=h-36
        for ln in lines[:3]: c.drawString(13,y,ln); y-=15
        meta=[('Deal Size',self.amount),('Investor',self.players),
              ('Post-Money Val',self.valuation),('Date',self.date)]
        mx=13
        cw=(w-26)/4
        for key,val in meta:
            c.setFillColor(colors.HexColor('#6b6558')); c.setFont('Helvetica',5.5)
            c.drawString(mx,90,key.upper())
            c.setFillColor(GOLD if key=='Deal Size' else WHITE)
            c.setFont('Helvetica-Bold',8 if key=='Deal Size' else 7)
            c.drawString(mx,79,val); mx+=cw
        c.setFillColor(colors.HexColor('#161620')); c.rect(13,11,w-26,54,fill=1,stroke=0)
        c.setStrokeColor(TEAL_LT); c.setLineWidth(1.4); c.line(13,11,13,65)
        c.setFillColor(colors.HexColor('#9a9488')); c.setFont('Helvetica',7)
        words=self.signal.split(); line=''; slines=[]
        for wd in words:
            t=(line+' '+wd).strip()
            if c.stringWidth(t,'Helvetica',7)<w-50: line=t
            else: slines.append(line); line=wd
        slines.append(line)
        sy=58
        for sl in slines[:4]: c.drawString(21,sy,sl); sy-=10

class DealCard(Flowable):
    def __init__(self,num,amount,investor,target,sector,sec_clr,date,signal,cw):
        super().__init__()
        self.num=num; self.amount=amount; self.investor=investor
        self.target=target; self.sector=sector; self.sec_clr=sec_clr
        self.date=date; self.signal=signal; self.width=cw; self.height=130
    def draw(self):
        c=self.canv; h=self.height; w=self.width
        c.setFillColor(WHITE); c.setStrokeColor(RULE); c.setLineWidth(0.5)
        c.rect(0,0,w,h,fill=1,stroke=1)
        c.setFillColor(self.sec_clr); c.rect(0,h-4,w,4,fill=1,stroke=0)
        c.setFillColor(MUTED); c.setFont('Helvetica',5.5)
        c.drawString(8,h-15,f'DEAL {self.num}'); c.drawRightString(w-8,h-15,self.date)
        if self.amount=='Undisclosed':
            c.setFillColor(MUTED); c.setFont('Helvetica-Oblique',10)
        else:
            c.setFillColor(TEAL); c.setFont('Helvetica-Bold',20)
        c.drawString(8,h-39,self.amount)
        c.setFillColor(INK); c.setFont('Helvetica-Bold',7)
        fw=c.stringWidth(self.investor,'Helvetica-Bold',7)
        c.drawString(8,h-52,self.investor)
        c.setFillColor(GOLD_DARK); c.drawString(8+fw+3,h-52,'\u2192')
        c.setFillColor(MUTED); c.setFont('Helvetica',7); c.drawString(8+fw+13,h-52,self.target)
        bw=c.stringWidth(self.sector,'Helvetica',6)+14
        c.setFillColor(self.sec_clr); c.setFillAlpha(0.13)
        c.rect(8,h-70,bw,12,fill=1,stroke=0); c.setFillAlpha(1)
        c.setFillColor(self.sec_clr); c.setFont('Helvetica',6); c.drawString(15,h-62,self.sector)
        c.setStrokeColor(RULE); c.setLineWidth(0.4); c.line(8,h-76,w-8,h-76)
        c.setFillColor(MUTED); c.setFont('Helvetica',6.5)
        words=self.signal.split(); line=''; slines=[]
        for wd in words:
            t=(line+' '+wd).strip()
            if c.stringWidth(t,'Helvetica',6.5)<w-20: line=t
            else: slines.append(line); line=wd
        slines.append(line)
        sy=h-88
        for sl in slines[:4]: c.drawString(8,sy,sl); sy-=10
        c.setFillColor(GOLD); c.setFillAlpha(0.14)
        c.rect(0,0,w,3,fill=1,stroke=0); c.setFillAlpha(1)

class KPIGrid(Flowable):
    def __init__(self,kpis,cols=3):
        super().__init__(); self.kpis=kpis; self.cols=cols
        self.cw=CONTENT_W/cols; self.rows=(len(kpis)+cols-1)//cols
        self.width=CONTENT_W; self.height=self.rows*56
    def draw(self):
        c=self.canv
        for i,(lbl,val,hi) in enumerate(self.kpis):
            row=i//self.cols; col=i%self.cols
            x=col*self.cw; y=self.height-(row+1)*56
            c.setFillColor(INK if hi else WHITE); c.setStrokeColor(RULE); c.setLineWidth(0.5)
            c.rect(x,y,self.cw,54,fill=1,stroke=1)
            c.setFillColor(GOLD if hi else TEAL); c.setFont('Helvetica-Bold',22)
            c.drawString(x+10,y+28,val)
            c.setFillColor(colors.HexColor('#9a9488') if hi else MUTED)
            c.setFont('Helvetica',6); c.drawString(x+10,y+12,lbl.upper())

class PeerRow(Flowable):
    def __init__(self,flag,country,pct,bc,active=False):
        super().__init__()
        self.flag=flag; self.country=country; self.pct=pct
        self.bc=bc; self.active=active; self.width=CONTENT_W; self.height=26
    def draw(self):
        c=self.canv
        if self.active:
            c.setFillColor(GOLD_PALE); c.rect(0,0,self.width,self.height,fill=1,stroke=0)
        c.setFillColor(INK); c.setFont('Helvetica-Bold' if self.active else 'Helvetica',8)
        c.drawString(8,9,f'{self.flag}  {self.country}')
        tx=140; tw=self.width-220
        c.setFillColor(RULE); c.rect(tx,10,tw,6,fill=1,stroke=0)
        c.setFillColor(self.bc); c.rect(tx,10,tw*(self.pct/100),6,fill=1,stroke=0)
        c.setFillColor(GOLD_DARK if self.active else MUTED)
        c.setFont('Helvetica-Bold' if self.active else 'Helvetica',8)
        c.drawRightString(self.width-8,9,f'{self.pct}%')
        c.setStrokeColor(RULE); c.setLineWidth(0.4); c.line(0,0,self.width,0)

class InsightCard(Flowable):
    def __init__(self,eyebrow,title,body,dark=True,tag=None):
        super().__init__()
        self.eyebrow=eyebrow; self.title=title; self.body=body
        self.dark=dark; self.tag=tag
        self.width=(CONTENT_W-10)/2; self.height=180
    def draw(self):
        c=self.canv; h=self.height; w=self.width
        c.setFillColor(INK if self.dark else WHITE)
        c.setStrokeColor(colors.HexColor('#1a1a22') if self.dark else RULE)
        c.setLineWidth(0.6); c.rect(0,0,w,h,fill=1,stroke=1)
        c.setFillColor(TEAL_LT if self.dark else GOLD); c.rect(0,0,4,h,fill=1,stroke=0)
        c.setFillColor(TEAL_LT if self.dark else GOLD_DARK)
        c.setFont('Helvetica',6.5); c.drawString(12,h-15,self.eyebrow.upper())
        c.setFillColor(WHITE if self.dark else INK); c.setFont('Helvetica-Bold',9.5)
        words=self.title.split(); line=''; lines=[]
        for wd in words:
            t=(line+' '+wd).strip()
            if c.stringWidth(t,'Helvetica-Bold',9.5)<w-22: line=t
            else: lines.append(line); line=wd
        lines.append(line)
        ty=h-28
        for ln in lines[:3]: c.drawString(12,ty,ln); ty-=13
        c.setFillColor(colors.HexColor('#9a9488') if self.dark else MUTED)
        c.setFont('Helvetica',6.5)
        words=self.body.split(); line=''; blines=[]
        for wd in words:
            t=(line+' '+wd).strip()
            if c.stringWidth(t,'Helvetica',6.5)<w-22: line=t
            else: blines.append(line); line=wd
        blines.append(line)
        by=ty-7
        for bl in blines:
            if by>22: c.drawString(12,by,bl); by-=9
        if self.tag:
            c.setFillColor(GOLD); tw=c.stringWidth(self.tag,'Helvetica-Bold',6)+10
            c.rect(12,8,tw,12,fill=1,stroke=0)
            c.setFillColor(INK); c.setFont('Helvetica-Bold',6); c.drawString(17,13,self.tag)

def S(name,**kw):
    d=dict(fontName='Helvetica',fontSize=8,leading=12,textColor=INK,spaceAfter=4)
    d.update(kw); return ParagraphStyle(name,**d)

# ── BUILD
def build_report(outpath):
    cover_frame = Frame(0,0,W,H,leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0,id='cover')
    inner_frame = Frame(MARGIN,27,CONTENT_W,H-27-30,leftPadding=0,rightPadding=0,topPadding=8,bottomPadding=8,id='inner')

    doc = BaseDocTemplate(outpath, pagesize=A4,
        leftMargin=0,rightMargin=0,topMargin=0,bottomMargin=0,
        title='UAE AI Investment Intelligence — February 2026',
        author=AUTHOR_NAME, subject='AI Investment Research')
    doc.addPageTemplates([
        PageTemplate(id='Cover',frames=[cover_frame],onPage=on_cover),
        PageTemplate(id='Inner',frames=[inner_frame],onPage=on_page),
    ])

    story=[]

    # COVER — blank, drawn by callback
    class BlankCover(Flowable):
        def __init__(self): super().__init__(); self.width=W; self.height=H
        def draw(self): pass
    story.append(BlankCover())
    story.append(PageBreak())

    # ════════ PAGE 2: TOP STORY + DEALS ════════
    story.append(SecHead('01','Top Story','February 2026 · Lead Transaction'))
    story.append(Spacer(1,8))
    story.append(TopStoryBlock(
        headline  = "MGX Joins as Co-Lead in Anthropic's $30B Series G — Signaling Abu Dhabi's Frontier AI Ambition",
        amount    = '$30B', players='MGX (Abu Dhabi)',
        valuation = '$380B', date='Feb 13, 2026',
        signal    = '\U0001f9e0 Strategic Signal: MGX co-leading the world\'s #2 AI lab\'s largest-ever round marks a historic inflection. Abu Dhabi is no longer a passive LP — it is a governing co-principal at the global AI frontier. This positions the UAE alongside Silicon Valley as a primary node in the global AI capital network.',
    ))
    story.append(Spacer(1,16))
    story.append(SecHead('02','Deal Tracker','6 Deals Identified · February 2026'))
    story.append(Spacer(1,8))

    DEALS=[
        ('01','$30B',  'MGX',             'Anthropic Series G',       'Generative AI',    TEAL,                              'Feb 2026','MGX co-leads with GIC & Coco. Abu Dhabi becomes governing co-principal at world\'s #2 AI lab.'),
        ('02','$500B', 'Stargate Project', 'G42 / OpenAI UAE Campus',  'AI Infrastructure',colors.HexColor('#8a4a1a'),        'Ongoing', '1GW AI compute cluster in Abu Dhabi — largest single AI infrastructure commitment outside the US.'),
        ('03','$40B',  'MGX+BlackRock+GIP','Aligned Data Centres',     'AI Infrastructure',TEAL,                              'H1 2026', 'One of the largest private equity digital infrastructure transactions on record globally.'),
        ('04','Undisclosed','MGX',         'Mistral AI (France)',       'Generative AI',    GOLD_DARK,                         'Feb 2026','Part of UAE–France AI corridor; G42 also formed strategic alliance deepening sovereign AI diplomacy.'),
        ('05','$1.6B', 'ADIA',            'Vantage Data Centers',     'AI Infrastructure',TEAL,                              '2025',    'Abu Dhabi Investment Authority deploys into hyperscale data centre capacity — pure compute demand bet.'),
        ('06','$100B', 'MGX+MSFT+BlackRock','Global AI Infra Fund',   'AI Infrastructure',colors.HexColor('#8a4a1a'),        '2024-26', '$30B initial PE, $100B potential. UAE co-anchors the world\'s largest AI infrastructure fund.'),
    ]
    CW3=(CONTENT_W-8)/3
    for i in range(0,len(DEALS),3):
        row=DEALS[i:i+3]
        class Blank(Flowable):
            def __init__(s,cw): super().__init__(); s.width=cw; s.height=130
            def draw(s): pass
        cells=[DealCard(*d,CW3) for d in row]
        while len(cells)<3: cells.append(Blank(CW3))
        t=Table([[cells[0],cells[1],cells[2]]],colWidths=[CW3,CW3,CW3],rowHeights=[130])
        t.setStyle(TableStyle([('LEFTPADDING',(0,0),(-1,-1),4),('RIGHTPADDING',(0,0),(-1,-1),4),
                               ('TOPPADDING',(0,0),(-1,-1),0),('BOTTOMPADDING',(0,0),(-1,-1),0)]))
        story.append(t); story.append(Spacer(1,8))

    story.append(PageBreak())

    # ════════ PAGE 3: CHARTS + POLICY ════════
    story.append(SecHead('03','Capital Analysis','Charts · February 2026'))
    story.append(Spacer(1,8))
    CHP=(CONTENT_W-10)/2; CHH=145
    def chart_box(img):
        t=Table([[img]],colWidths=[CHP],rowHeights=[CHH])
        t.setStyle(TableStyle([('BOX',(0,0),(-1,-1),0.5,RULE),('BACKGROUND',(0,0),(-1,-1),WHITE),
                               ('LEFTPADDING',(0,0),(-1,-1),6),('RIGHTPADDING',(0,0),(-1,-1),6),
                               ('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),4)]))
        return t
    def chart_row(c1,c2):
        t=Table([[chart_box(c1),Spacer(10,1),chart_box(c2)]],colWidths=[CHP,10,CHP],rowHeights=[CHH])
        t.setStyle(TableStyle([('LEFTPADDING',(0,0),(-1,-1),0),('RIGHTPADDING',(0,0),(-1,-1),0),
                               ('TOPPADDING',(0,0),(-1,-1),0),('BOTTOMPADDING',(0,0),(-1,-1),0)]))
        return t
    story.append(chart_row(chart_donut(CHP,CHH), chart_volume(CHP,CHH)))
    story.append(Spacer(1,10))
    story.append(chart_row(chart_type(CHP,CHH), chart_peers(CHP,CHH)))
    story.append(Spacer(1,16))

    story.append(SecHead('04','Government & Policy Moves','UAE AI Strategy 2031'))
    story.append(Spacer(1,8))
    ph=Table([[Paragraph('<b>🏛  UAE National AI Strategy 2031</b><br/>'
                         '<font size="7" color="#6b6558">Target: AI contribution of 14% of GDP by 2030 · Executed via ADIO, AIATC &amp; sovereign investment vehicles</font>',
                         S('ph',leading=13))]],colWidths=[CONTENT_W])
    ph.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),TEAL_PALE),
                            ('BOX',(0,0),(-1,-1),0.6,TEAL_LT),
                            ('LEFTPADDING',(0,0),(-1,-1),12),('RIGHTPADDING',(0,0),(-1,-1),12),
                            ('TOPPADDING',(0,0),(-1,-1),8),('BOTTOMPADDING',(0,0),(-1,-1),8)]))
    story.append(ph); story.append(Spacer(1,8))

    policies=[
        ('Stargate UAE — 1GW OpenAI Campus',
         'G42 building largest AI compute cluster outside the US in Abu Dhabi, partnering with OpenAI, Oracle, Cisco, NVIDIA & SoftBank. US granted UAE access to hundreds of thousands of advanced NVIDIA chips in May 2025.'),
        ('UAE–France AI Corridor',
         '2025 intergovernmental agreement with France formalizes a bilateral AI cooperation corridor. G42 is Exclusive AI Champion Partner at VivaTech 2025 & 2026. MGX made a landmark AI investment in France.'),
        ('AIATC & MGX Mandate',
         'The AI & Advanced Technology Council (AIATC), chaired by Sheikh Tahnoun bin Zayed, directs MGX strategy. Target: $100B AUM deploying up to $10B/year into global AI infrastructure, models, and chips.'),
        ('UAE: #1 Globally for AI Adoption',
         '64% of UAE working-age population used a generative AI product by end-2025 (Microsoft data) — ranking the UAE #1 worldwide. Makes the UAE the world\'s most valuable AI go-to-market proving ground.'),
    ]
    for title,desc in policies:
        row=Table([[
            Paragraph('\u25cf', S('dot',fontSize=10,textColor=TEAL,leading=13)),
            Paragraph(f'<b>{title}</b><br/><font color="#6b6558" size="7">{desc}</font>',
                      S('pd',leading=12,spaceAfter=0))
        ]],colWidths=[14,CONTENT_W-14])
        row.setStyle(TableStyle([('LEFTPADDING',(0,0),(-1,-1),4),('RIGHTPADDING',(0,0),(-1,-1),4),
                                 ('TOPPADDING',(0,0),(-1,-1),3),('BOTTOMPADDING',(0,0),(-1,-1),3),
                                 ('VALIGN',(0,0),(-1,-1),'TOP')]))
        story.append(row); story.append(Spacer(1,5))

    story.append(PageBreak())

    # ════════ PAGE 4: NUMBERS + INSIGHT ════════
    story.append(SecHead('05','By the Numbers & Global Context','Benchmarking'))
    story.append(Spacer(1,8))

    kpis=[('Capital Identified','$40B+',True),('Deals Tracked','6',False),
          ('Largest Deal','$30B',False),('Most Active Investor','MGX',False),
          ('AI Infra Share','78%',False),('MENA AI VC Share','60%',True)]
    story.append(KPIGrid(kpis,3)); story.append(Spacer(1,14))

    # Peer table
    pt=Table([[
        Paragraph('<b>Country</b>',S('h',fontSize=7,textColor=colors.HexColor('#9a9488'),fontName='Helvetica-Bold')),
        Paragraph('<b>AI Investment Share · MENA 2025</b>',S('h',fontSize=7,textColor=colors.HexColor('#9a9488'),fontName='Helvetica-Bold')),
        Paragraph('<b>Share</b>',S('h',fontSize=7,textColor=colors.HexColor('#9a9488'),fontName='Helvetica-Bold',alignment=TA_RIGHT)),
    ]],colWidths=[120,CONTENT_W-210,90])
    pt.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),INK),
                            ('LEFTPADDING',(0,0),(-1,-1),8),('RIGHTPADDING',(0,0),(-1,-1),8),
                            ('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7)]))
    story.append(pt)
    peers=[('\U0001f1e6\U0001f1ea','UAE',60,GOLD,True),
           ('\U0001f1f8\U0001f1e6','Saudi Arabia',29,TEAL_LT,False),
           ('\U0001f1f6\U0001f1e6','Qatar',7,GRAY_LT,False),
           ('\U0001f1f0\U0001f1fc','Kuwait',2,GRAY_LT,False),
           ('\U0001f30d','Other MENA',2,GRAY_LT,False)]
    for args in peers: story.append(PeerRow(*args))

    bench=Table([[Paragraph(
        '<b>GLOBAL BENCHMARK — </b>UAE accounts for ~5–8% of global sovereign AI capital deployment — extraordinary for a nation of 10M people. US leads at ~45% of global AI VC. UAE punches ~20x above its GDP weight in AI investment.',
        S('b',fontSize=7,leading=11))]],colWidths=[CONTENT_W])
    bench.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),GOLD_PALE),
                               ('BOX',(0,0),(-1,-1),0.6,RULE),
                               ('LEFTPADDING',(0,0),(-1,-1),10),('RIGHTPADDING',(0,0),(-1,-1),10),
                               ('TOPPADDING',(0,0),(-1,-1),8),('BOTTOMPADDING',(0,0),(-1,-1),8)]))
    story.append(Spacer(1,6)); story.append(bench); story.append(Spacer(1,16))

    story.append(SecHead('06','Intelligence Insight & 12-Month Prediction','Analyst Assessment'))
    story.append(Spacer(1,8))

    ic1=InsightCard(
        eyebrow='\U0001f9e9 Country Intelligence Insight',
        title='UAE Runs an Outbound Sovereign AI Strategy — Not a Startup Ecosystem Play',
        body='Unlike the US (VC-led) or China (state champions), the UAE\'s AI posture is uniquely outbound and infrastructure-anchored. MGX, Mubadala, ADIA, and G42 are not building domestic startups — they are buying strategic stakes in the world\'s most powerful AI systems while building the physical compute layer every AI company depends on. The UAE is building leverage through infrastructure ownership. This is sovereign AI strategy as geopolitical insurance.',
        dark=True)
    ic2=InsightCard(
        eyebrow='\U0001f52e 12-Month Prediction',
        title='MGX Will Overtake SoftBank Vision Fund as World\'s Most Consequential Non-US AI Investor by Q4 2026',
        body='With stakes in OpenAI, Anthropic, xAI, and Mistral — plus co-anchor positions in the $100B Global AI Infra Fund and Stargate — MGX has more meaningful exposure to frontier AI than any fund outside the US. SoftBank\'s Vision Fund is larger by AUM but scattered. As MGX races toward $100B AUM deploying $10B/year, it will set terms for the next generation of AI mega-rounds.',
        dark=False, tag='DEBATABLE · HIGH CONFIDENCE')

    iw=(CONTENT_W-10)/2; ic1.width=iw; ic2.width=iw
    it=Table([[ic1,Spacer(10,1),ic2]],colWidths=[iw,10,iw],rowHeights=[180])
    it.setStyle(TableStyle([('LEFTPADDING',(0,0),(-1,-1),0),('RIGHTPADDING',(0,0),(-1,-1),0),
                            ('TOPPADDING',(0,0),(-1,-1),0),('BOTTOMPADDING',(0,0),(-1,-1),0)]))
    story.append(it); story.append(Spacer(1,16))

    # Sources
    from reportlab.platypus import HRFlowable
    story.append(HRFlowable(width=CONTENT_W,thickness=1.2,color=INK,spaceAfter=8))
    src=Table([[
        Paragraph('<b>Sources</b><br/>Bloomberg, Reuters, FT, CNBC, The National, AGBI, Mubadala, WAM, TechCrunch, Crunchbase, CSIS',S('s',fontSize=6.5,leading=10)),
        Paragraph('<b>Methodology</b><br/>Data via live web search across global and MENA financial press. Published deal values used. Undisclosed deals noted.',S('s',fontSize=6.5,leading=10)),
        Paragraph('<b>Disclaimer</b><br/>Informational only. Not investment advice. Data as of Feb 20, 2026. Conduct independent due diligence before any investment decisions.',S('s',fontSize=6.5,leading=10)),
    ]],colWidths=[CONTENT_W/3]*3)
    src.setStyle(TableStyle([('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4),
                             ('LEFTPADDING',(0,0),(-1,-1),4),('RIGHTPADDING',(0,0),(-1,-1),4),
                             ('LINEABOVE',(0,1),(-1,1),0.4,RULE)]))
    story.append(src)

    doc.build(story)
    print(f'PDF saved → {outpath}')

if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '/mnt/user-data/outputs/UAE_AI_Investment_Report_Feb2026.pdf'
    build_report(out)
