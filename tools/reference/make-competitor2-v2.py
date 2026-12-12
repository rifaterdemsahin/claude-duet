#!/usr/bin/env python3
"""Build the v2 competitor-2 reference set.

- Copies every v1 frame into public/shotlist/competitor2/v2/
- C2-01: replaces the UI profile name "Nate" with "Rifat" (deterministic pixel edit)
- C2-02, C2-08, C2-10, C2-13: clean 1044x592 graphics with exact words/numbers
Video-derived frames stay generation references only; derived graphics are safe to use.
"""
import os, json, math
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, 'public', 'shotlist', 'competitor2')
OUT = os.path.join(SRC, 'v2')
os.makedirs(OUT, exist_ok=True)

W, H = 1044, 592
NAVY = (11, 16, 32)
PANEL = (18, 25, 42)
INK = (232, 238, 248)
MUTED = (143, 163, 196)
AMBER = (245, 158, 11)
CYAN = (56, 189, 248)
GREEN = (52, 211, 153)
PURPLE = (167, 139, 250)
PINK = (244, 114, 182)

F = '/System/Library/Fonts/Helvetica.ttc'
FB = '/System/Library/Fonts/Supplemental/Arial Bold.ttf'
def font(size, bold=False):
    return ImageFont.truetype(FB if bold else F, size, index=0 if not bold else 0)

def gradient(top, bottom):
    img = Image.new('RGB', (W, H), top)
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / (H - 1)
        c = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        d.line([(0, y), (W, y)], fill=c)
    return img

def rounded(d, box, r, fill, outline=None, width=1):
    d.rounded_rectangle(box, radius=r, fill=fill, outline=outline, width=width)

def center_text(d, box, text, fnt, fill):
    b = d.textbbox((0, 0), text, font=fnt)
    x = box[0] + (box[2] - box[0] - (b[2] - b[0])) / 2
    y = box[1] + (box[3] - box[1] - (b[3] - b[1])) / 2 - b[1]
    d.text((x, y), text, font=fnt, fill=fill)

# 1) copy v1 -> v2, then edit C2-01
for name in os.listdir(SRC):
    if name.endswith('.jpg'):
        Image.open(os.path.join(SRC, name)).convert('RGB').save(os.path.join(OUT, name), quality=92)

img = Image.open(os.path.join(OUT, 'c2_00-15.jpg')).convert('RGB')
d = ImageDraw.Draw(img)
bg = img.getpixel((20, 565))
d.rectangle([26, 556, 63, 580], fill=bg)
d.text((31, 560), 'Rifat', font=font(11), fill=(150, 159, 178))
img.save(os.path.join(OUT, 'c2_00-15.jpg'), quality=92)

# 2) C2-02 usage zoom with $250
img = gradient((13, 18, 36), (8, 12, 24))
d = ImageDraw.Draw(img)
rounded(d, (48, 44, W - 48, H - 44), 22, PANEL, (34, 46, 72), 2)
d.text((84, 76), 'Usage', font=font(30, True), fill=INK)
d.text((84, 118), 'Critical: usage is shared with Claude and Claude Code', font=font(16), fill=AMBER)
rounded(d, (84, 158, W - 84, 300), 16, (24, 33, 54), (45, 60, 90), 2)
d.text((110, 180), "You're using your weekly credit", font=font(18, True), fill=INK)
d.text((110, 214), '$250 of credit each week. Most work uses the credit first.', font=font(15), fill=MUTED)
d.text((110, 250), '$51.85 / $250 used', font=font(22, True), fill=INK)
rounded(d, (110, 282, W - 110, 294), 6, (40, 52, 78))
rounded(d, (110, 282, 110 + int((W - 220) * 0.2074), 294), 6, AMBER)
d.text((W - 320, 250), '21% used', font=font(15, True), fill=AMBER)
rows = [('Messages', '10%'), ('Calendar scheduler page refresh', 'New'), ('Check-ins', 'New'), ('Morning brief', 'New')]
y = 330
for label, val in rows:
    d.text((110, y), label, font=font(15), fill=INK)
    d.text((W - 190, y), val, font=font(14, True), fill=MUTED)
    d.line([(110, y + 34), (W - 110, y + 34)], fill=(32, 43, 66))
    y += 52
d.text((110, H - 84), 'Zoom of Settings - Usage · values updated to $250 for this reference', font=font(13), fill=MUTED)
img.save(os.path.join(OUT, 'c2_01-35.jpg'), quality=92)

# 3) C2-08 data sources graphic
img = gradient((10, 15, 30), (16, 24, 44))
d = ImageDraw.Draw(img)
d.text((60, 46), 'Data sources feed Claude Duet', font=font(28, True), fill=INK)
d.text((60, 86), 'Second brain, GitHub and the Skool repo are context, not a chat feature', font=font(15), fill=MUTED)
cx, cy = W // 2, 330
rounded(d, (cx - 150, cy - 56, cx + 150, cy + 56), 20, (30, 41, 66), AMBER, 3)
center_text(d, (cx - 150, cy - 56, cx + 150, cy + 56), 'Claude Duet', font(24, True), AMBER)
chips = [('Email', CYAN), ('Calendar', CYAN), ('Drive', CYAN), ('Slack', CYAN), ('GitHub repo', GREEN), ('Skool repo', GREEN), ('Second brain', PURPLE)]
positions = [(150, 190), (420, 160), (690, 160), (900, 220), (180, 470), (460, 500), (780, 480)]
for (label, col), (x, y) in zip(chips, positions):
    rounded(d, (x - 78, y - 26, x + 78, y + 26), 14, (24, 33, 54), col, 2)
    center_text(d, (x - 78, y - 26, x + 78, y + 26), label, font(14, True), col)
    d.line([(x, y + (26 if y < cy else -26)), (cx, cy + (-60 if y < cy else 60))], fill=(60, 76, 106), width=2)
d.text((60, H - 66), 'Graphic made for v2 · exact words, no AI text artifacts', font=font(13), fill=MUTED)
img.save(os.path.join(OUT, 'c2_15-25.jpg'), quality=92)

# 4) C2-10 skill/playbook colourful
img = gradient((18, 14, 42), (10, 22, 40))
d = ImageDraw.Draw(img)
d.text((60, 46), 'A skill is a playbook', font=font(34, True), fill=INK)
d.text((60, 92), 'Same source, same playbook, same finished asset — every time', font=font(16), fill=MUTED)
boxes = [('Source material', 'notes, data, a request', CYAN), ('Playbook', 'the recipe or SOP', PURPLE), ('Finished asset', 'a report, video, doc', GREEN)]
x = 70
for i, (title, sub, col) in enumerate(boxes):
    rounded(d, (x, 210, x + 270, 400), 22, (26, 30, 54), col, 3)
    d.text((x + 24, 238), title, font=font(22, True), fill=col)
    d.text((x + 24, 276), sub, font=font(14), fill=MUTED)
    if i < 2:
        d.polygon([(x + 282, 305), (x + 318, 322), (x + 282, 339)], fill=AMBER)
    x += 330
d.text((60, 470), 'Colourful v2 replacement · new words, same idea', font=font(15), fill=AMBER)
img.save(os.path.join(OUT, 'c2_16-20.jpg'), quality=92)

# 5) C2-13 rules with examples
img = gradient((26, 12, 30), (10, 16, 34))
d = ImageDraw.Draw(img)
d.text((60, 46), 'Example rules', font=font(32, True), fill=INK)
d.text((60, 90), 'Standing instructions the agent must respect', font=font(15), fill=MUTED)
rules = ['Always ask before paying — even inside a rule',
         'Never send a reply to a new contact without review',
         'If a site blocks the browser, stop and report',
         'Draft invites, but let me approve the first send']
y = 150
for i, rule in enumerate(rules):
    rounded(d, (70, y, W - 70, y + 78), 16, (28, 22, 44), (80, 52, 100), 2)
    d.ellipse((96, y + 27, 120, y + 51), fill=AMBER if i % 2 == 0 else PURPLE)
    d.text((140, y + 24), rule, font=font(17, True), fill=INK)
    y += 96
d.text((70, H - 58), 'v2 graphic · example rules written for this video', font=font(13), fill=MUTED)
img.save(os.path.join(OUT, 'c2_18-25.jpg'), quality=92)
print('v2 images written to', OUT)
