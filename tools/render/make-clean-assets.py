#!/usr/bin/env python3
"""Original 1920x1080 graphics for the draft render: Rifat, unique examples, data sources, 4-bot value chart."""
from PIL import Image, ImageDraw, ImageFont
import os
W,H=1920,1080
OUT=os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),'public','video','renders','initial','clean')
os.makedirs(OUT,exist_ok=True)
FB='/System/Library/Fonts/Supplemental/Arial Bold.ttf'; F='/System/Library/Fonts/Helvetica.ttc'
def font(s,b=False): return ImageFont.truetype(FB if b else F,s)
def grad(top,bot):
    im=Image.new('RGB',(W,H),top); d=ImageDraw.Draw(im)
    for y in range(H):
        t=y/(H-1); d.line([(0,y),(W,y)],fill=tuple(int(top[i]+(bot[i]-top[i])*t) for i in range(3)))
    return im,ImageDraw.Draw(im)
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
    rr(d,(170,y,1740,y+150),18,(22,31,52),(42,56,86),2)
    d.text((200,y+24),t1,font=font(26,True),fill=INK)
    d.text((200,y+70),t2,font=font(18),fill=MUT)
    if i==0:
        d.ellipse((1600,y+40,1690,y+130),fill=CY); ct(d,(1600,y+40,1690,y+130),'R',font(42,True),(11,16,32))
    else:
        d.ellipse((1622,y+55,1668,y+101),fill=AMB if i==1 else GR)
im.save(f'{OUT}/S1.png')

# S3 proactive tokens
im,d=grad((13,20,40),(8,13,26))
d.text((120,120),'A different world is coming',font=font(44,True),fill=INK)
d.text((120,180),'tokens are being used proactively',font=font(30,True),fill=AMB)
cx,cy=960,620
rr(d,(cx-170,cy-100,cx+170,cy+100),24,(30,42,68),AMB,3); ct(d,(cx-170,cy-100,cx+170,cy+100),'TOKENS',font(32,True),AMB)
items=[('Channels',CY),('Tasks',GR),('Invites',PU),('Triage',RED)]
pos=[(300,420),(300,820),(1620,420),(1620,820)]
for (label,col),(x,y) in zip(items,pos):
    rr(d,(x-160,y-60,x+160,y+60),18,(23,32,54),col,2); ct(d,(x-160,y-60,x+160,y+60),label,font(26,True),col)
    d.line([(x+(160 if x<cx else -160),y),(cx+(170 if x<cx else -170),cy)],fill=(60,76,106),width=3)
im.save(f'{OUT}/S3.png')

# S4 usage $250
im,d=grad((14,20,38),(8,12,24))
rr(d,(200,150,1720,930),28,PANEL,(40,54,84),2)
d.text((260,200),'Usage',font=font(40,True),fill=INK); d.text((260,258),'critical: shared with Claude and Claude Code',font=font(24),fill=AMB)
rr(d,(260,330,1660,560),20,(24,33,54),(45,60,90),2)
d.text((300,370),'Weekly credit',font=font(26,True),fill=INK); d.text((300,420),'$250 of credit each week',font=font(22),fill=MUT)
d.text((300,480),'$51.85 / $250 used',font=font(36,True),fill=INK)
rr(d,(300,530,1500,546),8,(40,52,78)); rr(d,(300,530,300+int(1200*0.2074),546),8,AMB)
for i,(a,b) in enumerate([('Messages','10%'),('Calendar refresh','New'),('Check-ins','New'),('Morning brief','New')]):
    y=620+i*70; d.text((300,y),a,font=font(22),fill=INK); d.text((1480,y),b,font=font(20,True),fill=MUT); d.line([(300,y+42),(1620,y+42)],fill=(34,46,72))
im.save(f'{OUT}/S4.png')

# S5 data sources
im,d=grad((10,15,30),(16,24,44))
d.text((120,110),'Data sources feed Claude Duet',font=font(40,True),fill=INK)
d.text((120,164),'second brain · GitHub · Skool repo · email · calendar',font=font(22),fill=MUT)
cx,cy=960,650
rr(d,(cx-220,cy-90,cx+220,cy+90),24,(30,41,66),AMB,3); ct(d,(cx-220,cy-90,cx+220,cy+90),'Claude Duet',font(34,True),AMB)
chips=[('Email',CY),('Calendar',CY),('Drive',CY),('Slack',CY),('GitHub repo',GR),('Skool repo',GR),('Second brain',PU)]
pos=[(300,330),(620,260),(1020,250),(1440,320),(380,930),(900,980),(1480,920)]
for (label,col),(x,y) in zip(chips,pos):
    rr(d,(x-150,y-50,x+150,y+50),16,(24,33,54),col,2); ct(d,(x-150,y-50,x+150,y+50),label,font(22,True),col)
    d.line([(x, y+(50 if y<cy else -50)),(cx, cy+(-90 if y<cy else 90))],fill=(60,76,106),width=3)
im.save(f'{OUT}/S5.png')

# S6 repo/invites/triage
im,d=grad((14,22,42),(8,13,26))
cards=[('Skool repo → data','README + members + posts indexed',CY),('Invites → drafted','3 waiting · ask before sending',AMB),('Inbox → triaged','reply today · can wait · ignore',GR)]
for i,(t1,t2,col) in enumerate(cards):
    x=140+i*600
    rr(d,(x,330,x+520,760),26,(23,32,54),col,3)
    d.text((x+34,380),t1,font=font(30,True),fill=col); d.text((x+34,440),t2,font=font(20),fill=MUT)
    for j in range(4): rr(d,(x+34,520+j*46,x+486,556+j*46),10,(32,44,70))
im.save(f'{OUT}/S6.png')

# S7 four bars + evaluation
im,d=grad((12,18,36),(8,12,24))
bars=[('Duet','$20',430,AMB),('Dots','$20',430,CY),('Grok bot','$30+',600,GR),('DeepSeek','low cost',300,PU)]
for i,(who,amt,h,col) in enumerate(bars):
    x=180+i*400; rr(d,(x,880-h,x+300,880),22,col)
    d.text((x+150-(d.textbbox((0,0),amt,font=font(40,True))[2])/2, 880-h-70),amt,font=font(40,True),fill=INK)
    ct(d,(x,900,x+300,950),who,font(24),MUT)
# evaluation card on the right
rr(d,(1540,270,1840,850),24,(22,31,52),(42,56,86),2)
d.text((1565,300),'Value check',font=font(24,True),fill=AMB)
for i,line in enumerate(['setup','context','proactive','students']):
    d.text((1565,370+i*90),'✓',font=font(30,True),fill=GR); d.text((1610,374+i*90),line,font=font(20),fill=INK)
d.text((1565,760),'more bots → more cost',font=font(18,True),fill=RED)
im.save(f'{OUT}/S7.png')

# S8 rules + end card
im,d=grad((24,14,34),(9,14,30))
rr(d,(120,240,980,900),26,(22,30,50),(60,44,80),2)
d.text((160,280),'Example rules',font=font(34,True),fill=INK)
for i,t in enumerate(['Ask before paying','No auto-send to new contacts','Stop if a site blocks the browser']):
    d.text((160,380+i*120),'• '+t,font=font(24,True),fill=[AMB,PU,GR][i])
rr(d,(1080,260,1800,880),28,(26,36,62),AMB,4)
d.text((1120,310),'DELIVERY PILOT',font=font(26,True),fill=AMB)
d.text((1120,370),'Membership',font=font(46,True),fill=INK)
d.text((1120,430),'Free for students',font=font(34,True),fill=GR)
d.text((1120,500),'AI courses · mentor · live sessions',font=font(22),fill=MUT)
rr(d,(1120,600,1540,670),34,AMB); ct(d,(1120,600,1540,670),'Join the community',font(22,True),(17,24,39))
im.save(f'{OUT}/S8.png')
print('assets written')
