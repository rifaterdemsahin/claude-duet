#!/usr/bin/env python3
"""Original 1920x1080 graphics for the draft render: Rifat, unique examples, data sources, 4-bot value chart."""
from PIL import Image, ImageDraw, ImageFont
import os, subprocess, tempfile, html
W,H=1920,1080
CHROME='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
def paste_chip(im, box, radius, fill, border, col, label, fsize=26):
    x0,y0,x1,y1=int(box[0]),int(box[1]),int(box[2]),int(box[3])
    w,h=x1-x0,y1-y0
    fc=f'rgb({fill[0]},{fill[1]},{fill[2]})'; bc=f'rgb({border[0]},{border[1]},{border[2]})'; tc=f'rgb({col[0]},{col[1]},{col[2]})'
    pg=os.path.join(tempfile.mkdtemp(),'chip.html'); png=pg+'.png'
    open(pg,'w').write(f'''<!doctype html><meta charset="utf-8"><style>*{{box-sizing:border-box;margin:0}}html,body{{width:{w}px;height:{h}px;background:transparent;overflow:hidden;font-family:-apple-system,BlinkMacSystemFont,"Helvetica Neue",Arial,sans-serif}}</style><body><div style="width:{w}px;height:{h}px;border-radius:{radius}px;background:{fc};border:2px solid {bc};display:flex;align-items:center;justify-content:center;gap:10px;font-size:{fsize}px;font-weight:800;color:{tc}">{html.escape(label)}</div></body>''')
    subprocess.run([CHROME,'--headless=new','--disable-gpu',f'--screenshot={png}',f'--window-size={w},{h}','--hide-scrollbars','--default-background-color=00000000',f'file://{pg}'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,check=True)
    chip=Image.open(png).convert('RGBA'); im.paste(chip,(x0,y0),chip)
OUT=os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),'public','video','renders','initial','clean')
os.makedirs(OUT,exist_ok=True)
FB='/System/Library/Fonts/Supplemental/Arial Bold.ttf'; F='/System/Library/Fonts/Helvetica.ttc'
def font(s,b=False): return ImageFont.truetype(FB if b else F,s)
def grad(top,bot):
    _grad[0]=(top,bot); COMPS.clear()
    im=Image.new('RGB',(W,H),top); d=ImageDraw.Draw(im)
    for y in range(H):
        t=y/(H-1); d.line([(0,y),(W,y)],fill=tuple(int(top[i]+(bot[i]-top[i])*t) for i in range(3)))
    return im,ImageDraw.Draw(im)
_grad=[None]; COMPS=[]
def comp(box,fill=None,pad=8):
    '''A component that builds in when it is spoken: the plate paints it out.'''
    COMPS.append(((box[0]-pad,box[1]-pad,box[2]+pad,box[3]+pad),fill))
def save_plate(im,sid):
    '''<sid>-plate.png: the same slide with every component painted out (background only).'''
    pl=im.copy(); dd=ImageDraw.Draw(pl); top,bot=_grad[0]
    for (x0,y0,x1,y1),fill in COMPS:
        if fill: dd.rectangle((x0,y0,x1,y1),fill=fill); continue
        for y in range(max(0,int(y0)),min(H,int(y1)+1)):
            t=y/(H-1); dd.line([(x0,y),(x1,y)],fill=tuple(int(top[i]+(bot[i]-top[i])*t) for i in range(3)))
    pl.save(f'{OUT}/{sid}-plate.png'); COMPS.clear()
# Regions in *frame* coordinates (0-1 of the 1920x1080 render) for spec/animation/plan.json.
# Layouts B/C/F show the slide full-frame (identity); layout A puts it in the right proof panel.
REG={}
A_S,A_X,A_Y=760/1080,532-(1920*760/1080-1316)/2,251   # layout A: object-fit cover of 1920x1080 into 1316x760 at (532,251)
def fr(sx,sy,layout):
    return ((sx*A_S+A_X)/W,(sy*A_S+A_Y)/H) if layout=='A' else (sx/W,sy/H)
def reg(scene,name,box,layout='C'):
    x0,y0=fr(box[0],box[1],layout); x1,y1=fr(box[2],box[3],layout)
    REG.setdefault(scene,{})[name]=[round(x0,3),round(y0,3),round(x1-x0,3),round(y1-y0,3)]
def link(scene,name,p1,p2,layout='C'):
    '''A connector that draws in with its component (build "link"), never a line to nowhere on the slide.'''
    a=fr(*p1,layout); b=fr(*p2,layout)
    REG.setdefault('_links',{}).setdefault(scene,{})[name]=[round(a[0],4),round(a[1],4),round(b[0],4),round(b[1],4)]
def rr(d,b,r,fill,outline=None,w=1): d.rounded_rectangle(b,radius=r,fill=fill,outline=outline,width=w)
def ct(d,b,t,f,c):
    bb=d.textbbox((0,0),t,font=f); d.text((b[0]+(b[2]-b[0]-(bb[2]-bb[0]))/2, b[1]+(b[3]-b[1]-(bb[3]-bb[1]))/2-bb[1]),t,font=f,fill=c)
NAVY=(11,16,32);PANEL=(18,25,42);INK=(232,238,248);MUT=(143,163,196);AMB=(245,158,11);CY=(56,189,248);GR=(52,211,153);PU=(167,139,250);RED=(248,113,113)

# S1 original UI: Rifat + Delivery Pilot unique example
im,d=grad((15,23,44),(7,11,22))
rr(d,(120,110,1800,950),28,(14,21,39),(38,52,80),2)
d.text((170,150),'Claude Duet',font=font(30,True),fill=INK); d.text((170,192),'Delivery Pilot workspace',font=font(20),fill=MUT)
for i,(t1,t2) in enumerate([('Found: a Skool member waiting for an invite','Rifat · Pro'),('Draft reply ready · repo context used','Delivery Pilot repo'),('Inbox triage: 3 reply today · 12 can wait','today')]):
    y=300+i*190
    rr(d,(170,y,1740,y+150),18,(22,31,52),(42,56,86),2); comp((170,y,1740,y+150),fill=(14,21,39),pad=6)
    d.text((200,y+24),t1,font=font(26,True),fill=INK)
    d.text((200,y+70),t2,font=font(18),fill=MUT)
    if i==0:
        d.ellipse((1600,y+40,1690,y+130),fill=CY); ct(d,(1600,y+40,1690,y+130),'R',font(42,True),(11,16,32))
    else:
        d.ellipse((1622,y+55,1668,y+101),fill=AMB if i==1 else GR)
for i,k in enumerate(['row1','row2','row3']): reg('s1',k,(170,300+i*190,1740,450+i*190),'F')
reg('s1','card',(120,110,1800,950),'F'); reg('s1','avatar',(1600,340,1690,430),'F'); reg('s1','header',(150,140,1760,230),'F')
im.save(f'{OUT}/S1.png'); save_plate(im,'S1')

# S3 proactive tokens (layout A): Claude Duet hub, four channels, its own computer in the cloud.
# No connector lines on the slide: each one draws in with its node (plan.json builds "link").
im,d=grad((13,20,40),(8,13,26))
d.text((120,120),'A different world is coming',font=font(44,True),fill=INK)
d.text((120,180),'tokens are being used proactively',font=font(30,True),fill=AMB)
cx,cy=960,640
hub=(cx-210,cy-115,cx+210,cy+115)
rr(d,hub,28,(30,42,68),AMB,4)
d.ellipse((cx-150,cy-62,cx-70,cy+18),outline=AMB,width=8); d.ellipse((cx-112,cy-62,cx-32,cy+18),outline=CY,width=8)  # two voices, one duet
d.text((cx-10,cy-70),'Claude',font=font(44,True),fill=INK); d.text((cx-10,cy-20),'Duet',font=font(44,True),fill=AMB)
ct(d,(hub[0],cy+40,hub[2],cy+100),'runs on your tokens · proactively',font(22,True),MUT)
comp(hub); reg('s3','tokens',hub,'A')
items=[('💬 Channels',CY,'channels'),('📋 Tasks',GR,'tasks'),('✉️ Invites',PU,'invites'),('📥 Triage',RED,'triage')]
pos=[(300,440),(300,840),(1620,440),(1620,840)]
for (label,col,key),(x,y) in zip(items,pos):
    b=(x-160,y-60,x+160,y+60)
    paste_chip(im,b,18,(23,32,54),col,col,label,26); comp(b); reg('s3',key,b,'A')
    left=x<cx
    link('s3',key,(x+(160 if left else -160),y),(hub[0] if left else hub[2],cy+(-60 if y<cy else 60)),'A')
# its own computer in the cloud: a cloud with a monitor inside, top centre, linked down to the hub
ccx,ccy=960,300
for bx in [(ccx-190,ccy-40,ccx-50,ccy+90),(ccx-110,ccy-110,ccx+70,ccy+60),(ccx+10,ccy-70,ccx+170,ccy+90),(ccx-170,ccy+10,ccx+190,ccy+100)]:
    d.ellipse(bx,fill=(28,40,66),outline=None)
for bx in [(ccx-190,ccy-40,ccx-50,ccy+90),(ccx-110,ccy-110,ccx+70,ccy+60),(ccx+10,ccy-70,ccx+170,ccy+90)]:
    d.arc(bx,start=180,end=360,fill=CY,width=4)
d.line([(ccx-170,ccy+100),(ccx+170,ccy+100)],fill=CY,width=4)
rr(d,(ccx-78,ccy-28,ccx+78,ccy+62),10,(11,16,32),INK,4)            # monitor
d.rectangle((ccx-64,ccy-14,ccx+64,ccy+48),fill=(20,46,70))
for i,w in enumerate([80,104,64]): d.line([(ccx-52,ccy-2+i*18),(ccx-52+w,ccy-2+i*18)],fill=GR if i==2 else CY,width=5)
d.rectangle((ccx-10,ccy+62,ccx+10,ccy+80),fill=INK); d.line([(ccx-36,ccy+82),(ccx+36,ccy+82)],fill=INK,width=5)
ct(d,(ccx-200,ccy+112,ccx+200,ccy+150),'its own computer in the cloud',font(22,True),CY)
cloud=(ccx-205,ccy-115,ccx+205,ccy+152)
comp(cloud); reg('s3','cloud',cloud,'A')
link('s3','cloud',(ccx,cloud[3]+4),(cx,hub[1]),'A')
reg('s3','diagram',(110,180,1810,930),'A')
im.save(f'{OUT}/S3.png'); save_plate(im,'S3')

# S2 thesis: expectation bars + build/fix/adapt ring (content sits below the layout-C headline)
ART=os.path.join(os.path.dirname(OUT),'art')
def art(name,size):
    p=os.path.join(ART,name)
    return Image.open(p).convert('RGB').resize(size,Image.LANCZOS) if os.path.exists(p) else Image.new('RGB',size,(22,31,52))
im,d=grad((13,20,40),(8,12,24))
# (no small 'expectations' caption: the headline already says EXPECTATIONS ↑, and it collided with the curve label)
cols=[(30,64,100),(32,90,130),(30,120,110),AMB]
for i,h in enumerate([200,290,390,500]):
    x=170+i*170; rr(d,(x,980-h,x+120,980),14,cols[i]); reg('s2',f'bar{i+1}',(x,980-h,x+120,980)); comp((x,980-h,x+120,980))
reg('s2','bars',(150,420,820,990))
cx,cy,r=1400,690,240
# no painted ring: the animated flywheel (4 numbered pills) is the only loop, so no label is drawn twice
reg('s2','ring',(cx-r-20,cy-r-20,cx+r+20,cy+r+20)); reg('s2','fixLabel',(cx+r+26,cy-24,cx+r+90,cy+20)); reg('s2','adaptLabel',(cx-60,952,cx+60,998))
reg('s2','title',(64,176,1228,388)); reg('s2','ringAll',(cx-r-30,372,cx+r+110,1008))
im.save(f'{OUT}/S2.png'); save_plate(im,'S2')

# S4 what changed: world map (fal.ai art) + launch availability overlay (UK/EEA/CH dimmed) + cards
im,d=grad((14,20,38),(8,12,24))
m=art('S4-map.jpg',(1000,562)); im.paste(m,(80,440)); d=ImageDraw.Draw(im)
# Dim UK / EEA / Switzerland region in Europe (x ~510..625, y ~510..635) and highlight NA / LatAm / APAC
d.rounded_rectangle((500,505,625,635),radius=14,fill=(10,15,28),outline=RED,width=3)
ct(d,(500,505,625,635),'UK/EEA/CH\nexcluded',font(18,True),RED)
for rx0,ry0,rx1,ry1,lbl in [(140,515,355,660,'Americas ✓'),(720,565,990,820,'APAC ✓')]:
    d.rounded_rectangle((rx0,ry0,rx1,ry1),radius=14,outline=GR,width=3)
    d.text((rx0+12,ry0+10),lbl,font=font(20,True),fill=GR)
d.rounded_rectangle((80,440,1080,1002),radius=24,outline=(42,56,86),width=3)
reg('s4','map',(80,440,1080,1002)); comp((80,440,1080,1002))
cards=[('150+ countries','live across the map',CY,'countries'),('Waitlist possible','access can still queue',AMB,'waitlist'),('Billing country','can decide access',GR,'billing')]
for i,(t1,t2,col,key) in enumerate(cards):
    y=440+i*192
    rr(d,(1140,y,1840,y+170),22,(22,31,52),col,3)
    d.ellipse((1172,y+55,1232,y+115),fill=col)
    d.text((1260,y+40),t1,font=font(38,True),fill=INK); d.text((1260,y+98),t2,font=font(24),fill=MUT)
    reg('s4',key,(1140,y,1840,y+170)); comp((1140,y,1840,y+170))
reg('s4','panel',(1130,430,1850,1012)); reg('s4','title',(64,176,1228,388))
reg('s4','line1',(92,203,1110,285)); reg('s4','line2',(92,281,1130,365))
im.save(f'{OUT}/S4.png'); save_plate(im,'S4')

# S5 data sources (layout B: the scene's own on-screen bar covers the top, the face circle sits bottom-left)
im,d=grad((10,15,30),(16,24,44))
cx,cy=960,640
rr(d,(cx-220,cy-90,cx+220,cy+90),24,(30,41,66),AMB,3); ct(d,(cx-220,cy-90,cx+220,cy+90),'Claude Duet',font(34,True),AMB)
reg('s5','duet',(cx-220,cy-90,cx+220,cy+90))
chips=[('📧 Email',CY,'email'),('📅 Calendar',CY,'calendar'),('📁 Drive',CY,'drive'),('💬 Slack',CY,'slack'),('🐙 GitHub repo',GR,'github'),('🎓 Skool repo',GR,'skool'),('🧠 Second brain',PU,'brain')]
pos=[(330,350),(700,300),(1150,300),(1540,350),(560,900),(980,960),(1420,900)]
for (label,col,key),(x,y) in zip(chips,pos):
    b=(x-150,y-50,x+150,y+50)
    paste_chip(im,b,16,(24,33,54),col,col,label,23)
    link('s5',key,(x, y+(50 if y<cy else -50)),(cx+max(-200,min(200,(x-cx)*0.35)), cy+(-90 if y<cy else 90)))
    reg('s5',key,(x-150,y-50,x+150,y+50)); comp((x-150,y-50,x+150,y+50))
reg('s5','sources',(170,240,1700,410)); reg('s5','chips',(72,150,1000,212)); reg('s5','heading',(72,150,1000,212)); reg('s5','avatar',(52,830,250,1028))
im.save(f'{OUT}/S5.png'); save_plate(im,'S5')

# S6 repo/invites/triage
im,d=grad((14,22,42),(8,13,26))
cards=[('Skool repo → data','README + members + posts indexed',CY),('Invites → drafted','3 waiting · ask before sending',AMB),('Inbox → triaged','reply today · can wait · ignore',GR)]
for i,(t1,t2,col) in enumerate(cards):
    x=140+i*600
    rr(d,(x,330,x+520,760),26,(23,32,54),col,3); comp((x,330,x+520,760))
    d.text((x+34,380),t1,font=font(30,True),fill=col); d.text((x+34,440),t2,font=font(20),fill=MUT)
    for j in range(4): rr(d,(x+34,520+j*46,x+486,556+j*46),10,(32,44,70))
im.save(f'{OUT}/S6.png'); save_plate(im,'S6')

# S7 three agents (script order) + value check, below the one-line headline
im,d=grad((12,18,36),(8,12,24))
bars=[('Duet','$20',320,AMB,'duet'),('Grok bot','$30',470,GR,'grok'),('ChatGPT Dots','$20+ (Plus/Pro)',320,CY,'dots')]
for i,(who,amt,h,col,key) in enumerate(bars):
    x=180+i*380; rr(d,(x,900-h,x+300,900),22,col)
    af=font(30 if len(amt)>6 else 44,True)
    tw=d.textbbox((0,0),amt,font=af)[2]
    d.text((x+150-tw/2, 900-h-72),amt,font=af,fill=INK)
    ct(d,(x,900-h,x+300,900),who,font(34,True),(10,15,28))
    ct(d,(x,915,x+300,965),who,font(24,True),MUT)
    reg('s7',key+'All',(x-12,900-h-84,x+312,972)); comp((x-12,900-h-84,x+312,972),pad=0)
    reg('s7',key,(x,900-h,x+300,900)); reg('s7',key+'Price',(x+150-tw/2-10,900-h-76,x+150+tw/2+10,900-h-20))
d.text((180,990),'per month · re-check on publish day',font=font(20),fill=MUT)
reg('s7','chart',(150,320,1300,1000))
rr(d,(1380,330,1800,900),24,(22,31,52),(42,56,86),2)
d.text((1414,366),'Value check',font=font(30,True),fill=AMB)
for i,line in enumerate(['same login','your memory','messages you first','students free']):
    y0=450+i*95; d.line([(1416,y0+18),(1428,y0+32),(1448,y0+6)],fill=GR,width=6); d.text((1462,y0+2),line,font=font(24),fill=INK)
d.text((1414,840),'more bots → more cost',font=font(22,True),fill=RED)
reg('s7','value',(1380,330,1800,900)); comp((1380,330,1800,900)); reg('s7','title',(64,176,938,316))
im.save(f'{OUT}/S7.png'); save_plate(im,'S7')

# S8 then → now (fal.ai art, no text) + Delivery Pilot card, below the two-line headline
im,d=grad((24,14,34),(9,14,30))
m=art('S8-heater.jpg',(900,506)); im.paste(m,(80,440)); d=ImageDraw.Draw(im)
d.rounded_rectangle((80,440,980,946),radius=24,outline=(60,44,80),width=3)
reg('s8','list',(80,440,980,946)); reg('s8','art',(80,440,980,946)); reg('s8','artAll',(72,432,988,1000)); comp((72,432,988,1000),pad=0)
d.text((96,962),'then: clothes keep us warm',font=font(22,True),fill=CY)
tw=d.textbbox((0,0),'now: the heater runs in the background',font=font(22,True))[2]
d.text((964-tw,962),'now: the heater runs in the background',font=font(22,True),fill=AMB)
rr(d,(1050,440,1690,1000),28,(26,36,62),AMB,4)
d.text((1090,480),'DELIVERY PILOT',font=font(26,True),fill=AMB)
d.text((1090,530),'Membership',font=font(50,True),fill=INK)
d.text((1090,600),'Free for students',font=font(36,True),fill=GR)
reg('s8','free',(1084,596,1420,648))
d.text((1090,670),'AI courses · mentor · live sessions',font=font(24),fill=MUT)
d.text((1090,710),'built together, as a community',font=font(24),fill=MUT)
rr(d,(1090,800,1510,870),34,AMB); ct(d,(1090,800,1510,870),'Join the community',font(24,True),(17,24,39))
reg('s8','join',(1084,794,1516,876)); reg('s8','card',(1050,440,1690,1000)); comp((1050,440,1690,1000))
reg('s8','avatar',(1712,872,1860,1020)); reg('s8','title',(64,176,1228,388))
im.save(f'{OUT}/S8.png'); save_plate(im,'S8')
import json
json.dump(REG,open(f'{OUT}/regions.json','w'),indent=1)
print('assets written')
