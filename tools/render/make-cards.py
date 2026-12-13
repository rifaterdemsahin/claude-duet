#!/usr/bin/env python3
"""Presenter cards, infographics and shot-list stills for the render (spec §6).

Each card is a small HTML page screenshotted by headless Chrome, so emoji and type render like the site.
Writes public/video/assets/cards/:
  rifat.jpg          the presenter photo (source: PRESENTER_PHOTO, a headshot the presenter supplied)
  presenter.png      name card: photo, name, IBM · Microsoft (spoken in S2), LinkedIn
  jevons.png         S8 infographic: auto-charge and the Jevons paradox loop (words from the S8 voice-over)
  outro.png          1920x1080 end card: the presenter's face, name, LinkedIn, the ask
  duet-welcome.jpg   shot list C2-03 (real Claude Duet UI) with the other creator's name blurred out
Run: python3 tools/render/make-cards.py   (then the draft render picks up presenter photo + outro)
"""
import os, subprocess, tempfile, base64, html
from PIL import Image, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'public', 'video', 'assets', 'cards')
os.makedirs(OUT, exist_ok=True)
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
PHOTO = os.environ.get('PRESENTER_PHOTO', os.path.expanduser('~/projects/work-and-meaning/assets/rifat erdem sahin.jpeg'))
NAME, LINKEDIN = 'Rifat Erdem Sahin', 'linkedin.com/in/rifaterdemsahin'

# ---- presenter photo (square, 900 px) ----
dst = os.path.join(OUT, 'rifat.jpg')
if os.path.exists(PHOTO):
    im = Image.open(PHOTO).convert('RGB'); s = min(im.size)
    im.crop(((im.width - s) // 2, 0, (im.width + s) // 2, s)).resize((900, 900), Image.LANCZOS).save(dst, quality=90)
elif not os.path.exists(dst):
    raise SystemExit(f'presenter photo not found: {PHOTO} (set PRESENTER_PHOTO)')
PHOTO_URI = 'data:image/jpeg;base64,' + base64.b64encode(open(dst, 'rb').read()).decode()

CSS = """*{box-sizing:border-box;margin:0}html,body{background:transparent;font-family:-apple-system,BlinkMacSystemFont,"Helvetica Neue",Arial,sans-serif;color:#e7ecf7}
.panel{background:linear-gradient(160deg,#17223d,#0b1226);border:3px solid #f59e0b;border-radius:34px;box-shadow:0 20px 60px rgba(0,0,0,.45)}
.li{display:inline-flex;align-items:center;gap:14px;background:#0a66c2;color:#fff;border-radius:14px;padding:10px 20px;font-weight:800}
.li b{background:#fff;color:#0a66c2;border-radius:6px;padding:0 7px;font-size:.9em}
.amb{color:#f59e0b}.mut{color:#8fa3c4}"""

def shot(name, w, h, body, transparent=True):
    page = os.path.join(tempfile.mkdtemp(), 'card.html')
    open(page, 'w').write(f'<!doctype html><meta charset="utf-8"><style>{CSS} html,body{{width:{w}px;height:{h}px;overflow:hidden}}</style><body>{body}</body>')
    png = os.path.join(OUT, name)
    args = [CHROME, '--headless=new', '--disable-gpu', f'--screenshot={png}', f'--window-size={w},{h}', '--hide-scrollbars']
    if transparent: args.append('--default-background-color=00000000')
    subprocess.run(args + [f'file://{page}'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    print('card', name, f'{w}x{h}')

# ---- S2: who is talking (on "IBM and Microsoft") ----
shot('presenter.png', 760, 640, f'''<div class="panel" style="position:absolute;inset:10px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px;text-align:center">
  <img src="{PHOTO_URI}" style="width:270px;height:270px;border-radius:50%;object-fit:cover;border:6px solid #f59e0b">
  <div style="font-size:50px;font-weight:900;letter-spacing:-.01em">{NAME}</div>
  <div style="font-size:30px;font-weight:800" class="mut">🏢 IBM · 🪟 Microsoft</div>
  <div class="li" style="font-size:26px"><b>in</b>{LINKEDIN}</div></div>''')

# ---- S8: auto-charge × Jevons paradox (every step is a phrase from the S8 voice-over) ----
steps = [('🤖', 'AI does more of your work', 'the tools get better every few months'),
         ('📈', 'so we use it more', 'like the heater that now runs in the background'),
         ('💳', 'auto-charge tops it up', 'AI companies charge for the work done for you'),
         ('🔁', 'usage and spend keep rising', 'efficiency does not cut the bill: Jevons paradox')]
cards = ''.join(f'''<div style="flex:1;background:rgba(255,255,255,.04);border:2px solid #2a3a5c;border-radius:22px;padding:22px 18px;text-align:center;display:flex;flex-direction:column;justify-content:center">
  <div style="font-size:84px;line-height:1">{e}</div><div style="font-size:32px;font-weight:900;margin-top:12px">{html.escape(t)}</div>
  <div style="font-size:21px;margin-top:8px" class="mut">{html.escape(d)}</div></div>{'<div style="align-self:center;font-size:48px;color:#f59e0b">→</div>' if i < 3 else ''}'''
                for i, (e, t, d) in enumerate(steps))
shot('jevons.png', 1560, 580, f'''<div class="panel" style="position:absolute;inset:10px;padding:34px 38px;display:flex;flex-direction:column;gap:24px">
  <div style="display:flex;align-items:baseline;gap:18px"><span style="font-size:52px;font-weight:900">⚡ Auto-charge</span><span style="font-size:40px" class="mut">×</span><span style="font-size:52px;font-weight:900" class="amb">Jevons paradox 🔥</span></div>
  <div style="display:flex;gap:14px;flex:1">{cards}</div>
  <div style="font-size:24px;text-align:center" class="mut">🛡️ Be aware · ⚠️ set limits · 💰 learn to manage your budget</div></div>''')

# ---- end card: finish on the presenter's face ----
shot('outro.png', 1920, 1080, f'''<div style="position:absolute;inset:0;background:radial-gradient(circle at 30% 45%,#1d2b4d,#070b16 70%)"></div>
  <div style="position:absolute;left:150px;top:190px;width:700px;height:700px;border-radius:50%;overflow:hidden;border:10px solid #f59e0b;box-shadow:0 0 90px rgba(245,158,11,.35)"><img src="{PHOTO_URI}" style="width:100%;height:100%;object-fit:cover"></div>
  <div style="position:absolute;left:960px;top:300px;display:flex;flex-direction:column;gap:26px">
    <div style="font-size:40px;font-weight:800" class="amb">👋 Thanks for watching</div>
    <div style="font-size:92px;font-weight:900;letter-spacing:-.02em;line-height:1">{NAME}</div>
    <div class="li" style="font-size:36px;align-self:flex-start"><b>in</b>{LINKEDIN}</div>
    <div style="font-size:34px;font-weight:700" class="mut">🎓 Delivery Pilot · AI courses, built together</div></div>''', transparent=False)

# ---- shot list C2-03 (real Claude Duet UI) with the other creator's name blurred ----
src = os.path.join(ROOT, 'public', 'shotlist', 'competitor2', 'v2', 'c2_02-50.jpg')
im = Image.open(src).convert('RGB')
for box in [(352, 394, 430, 418), (6, 550, 110, 578)]:           # "Hi Nate," in the welcome, "Nate · Ultra" at bottom left
    im.paste(im.crop(box).filter(ImageFilter.GaussianBlur(9)), box)
im.save(os.path.join(OUT, 'duet-welcome.jpg'), quality=92)
print('card duet-welcome.jpg (names blurred)')

# ---- S8 headline for the point (S8-1..S8-3): covers the slide's CTA headline until the ask begins ----
# same box and type as the layout-C .big headline (initial-format-render.py): left 63, top 176, 1163x212
shot('title-cost.png', 1163, 212, '''<div style="position:absolute;inset:0;background:#070b16;border:1px solid #223055;border-radius:22px;display:flex;align-items:center;padding:0 32px">
  <div style="font-size:66px;font-weight:900;line-height:1.04;letter-spacing:-.01em">💳 THE REAL COST:<br><span class="amb">AUTO-CHARGED USAGE</span></div></div>''')

# ---- S1-5: shot list C2-05 (Duet routines: Morning brief, Check-ins) instead of the empty-chat still; name blurred ----
src = os.path.join(ROOT, 'public', 'shotlist', 'competitor2', 'v2', 'c2_05-20.jpg')
im = Image.open(src).convert('RGB')
for box in [(6, 550, 110, 578)]:                                 # "Nate · Ultra" at bottom left
    im.paste(im.crop(box).filter(ImageFilter.GaussianBlur(9)), box)
im.save(os.path.join(OUT, 'duet-routines.jpg'), quality=92)
print('card duet-routines.jpg (name blurred)')
