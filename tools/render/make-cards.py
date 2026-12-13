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
# oversized slightly vs .big (1163x212 at 63,176) so zero underlying letters ever peek out
shot('title-cost.png', 1220, 236, '''<div style="position:absolute;inset:0;background:#070b16;border:2px solid #223055;border-radius:22px;display:flex;align-items:center;padding:0 34px">
  <div style="font-size:66px;font-weight:900;line-height:1.04;letter-spacing:-.01em">💳 THE REAL COST:<br><span class="amb">AUTO-CHARGED USAGE</span></div></div>''')

# ---- S1-5: clean Claude Duet UI with original alternating text (replaces competitor screenshot) ----
shot('duet-routines.jpg', 1460, 920, '''<div style="position:absolute;inset:0;background:#111318;display:flex;font-size:20px;color:#e7ecf7">
  <div style="width:310px;background:#181b22;border-right:1px solid #262b36;padding:24px 18px;display:flex;flex-direction:column;gap:14px">
    <div style="font-size:24px;font-weight:900;display:flex;align-items:center;gap:10px">✨ Claude Duet</div>
    <div style="background:#232834;border-radius:10px;padding:10px 14px;font-weight:700">📋 Everything</div>
    <div style="padding:8px 14px;color:#9aa4b8">✅ Tasks</div>
    <div style="padding:8px 14px;color:#9aa4b8">⚡ Make</div>
    <div style="margin-top:10px;font-size:14px;letter-spacing:.08em;color:#6d778c;text-transform:uppercase">Channels</div>
    <div style="padding:8px 14px;color:#cbd5e1">📁 Delivery Pilot</div>
    <div style="margin-top:10px;font-size:14px;letter-spacing:.08em;color:#6d778c;text-transform:uppercase">Sessions</div>
    <div style="background:#1f293d;border:1px solid #38bdf8;border-radius:10px;padding:10px 14px"><b>🚀 Delivery Pilot</b><div style="font-size:14px;color:#f59e0b;margin-top:2px">Needs input · Cloud</div></div>
    <div style="padding:8px 14px;color:#cbd5e1"><b>🐙 Repo Context</b><div style="font-size:14px;color:#6d778c">Synced · GitHub</div></div>
    <div style="padding:8px 14px;color:#cbd5e1"><b>📥 Inbox Triage</b><div style="font-size:14px;color:#6d778c">Daily 8 AM · Active</div></div>
  </div>
  <div style="flex:1;padding:34px 48px;display:flex;flex-direction:column;gap:22px;justify-content:center">
    <div style="align-self:flex-end;background:#3a1f18;border:1px solid #6b3526;border-radius:18px;padding:14px 22px;max-width:74%">How do I keep my routines running automatically?</div>
    <div style="background:#1d212b;border:1px solid #2d3342;border-radius:18px;padding:20px 24px;max-width:86%;line-height:1.55">
      <div style="font-weight:800;margin-bottom:8px">Three routines are active for you right now:</div>
      <div>• <b>☀️ Morning brief:</b> every day at 8 AM</div>
      <div>• <b>🔍 Check-ins:</b> every 3 hours (asks before sending)</div>
      <div>• <b>📥 Inbox triage:</b> reply today · can wait · ignore</div>
    </div>
    <div style="align-self:flex-end;background:#3a1f18;border:1px solid #6b3526;border-radius:18px;padding:14px 22px">Link my GitHub repo as context</div>
    <div style="background:#1d212b;border:1px solid #2d3342;border-radius:18px;padding:16px 24px;max-width:78%">✅ Done — <b>Delivery Pilot</b> repo linked as your context holder.</div>
    <div style="margin-top:8px;background:#1a1e27;border:1px solid #303747;border-radius:16px;padding:14px 20px;color:#7e889b">+ Message Claude Duet…</div>
  </div>
</div>''', transparent=False)

# ---- S1-1: clean top hook (no placeholder thumbnail badge) ----
shot('hook-thumb.png', 1680, 196, '''<div class="panel" style="position:absolute;inset:4px;padding:20px 34px;display:flex;align-items:center;gap:24px">
  <div style="width:92px;height:92px;border-radius:22px;background:rgba(245,158,11,.15);border:2px solid #f59e0b;display:flex;align-items:center;justify-content:center;font-size:56px;flex-shrink:0">🔥</div>
  <div style="display:flex;flex-direction:column;gap:8px">
    <div style="font-size:48px;font-weight:900;letter-spacing:-.01em">CLAUDE DUET JUST RAISED THE BAR</div>
    <div style="font-size:27px;font-weight:700" class="mut">👀 Why your current bots are already falling behind — and what changed</div>
  </div>
</div>''')

# ---- S1-4: 9GAG comedy reaction meme for "I need to get sharper" ----
shot('meme-sharper.png', 760, 560, '''<div style="position:absolute;inset:0;background:#141414;border:3px solid #f59e0b;border-radius:26px;padding:22px 26px;display:flex;flex-direction:column;gap:14px">
  <div style="display:flex;align-items:center;justify-content:space-between">
    <span style="font-size:22px;font-weight:900;color:#fff">ME TRYING TO GET SHARPER</span>
    <span style="background:#fff;color:#111;font-weight:900;font-size:20px;padding:4px 12px;border-radius:8px;letter-spacing:.05em">9GAG</span>
  </div>
  <div style="flex:1;background:#1f2430;border-radius:18px;display:grid;grid-template-columns:1fr 1fr;gap:14px;padding:18px;align-items:center;text-align:center">
    <div style="background:#111622;border-radius:14px;padding:18px;height:100%;display:flex;flex-direction:column;justify-content:center;gap:10px">
      <div style="font-size:84px;line-height:1">✏️☕</div>
      <div style="font-size:24px;font-weight:900;color:#93c5fd">MY BRAIN AT 8 AM</div>
      <div style="font-size:19px;color:#8fa3c4">"just one more coffee"</div>
    </div>
    <div style="background:#111622;border:2px solid #f59e0b;border-radius:14px;padding:18px;height:100%;display:flex;flex-direction:column;justify-content:center;gap:10px">
      <div style="font-size:84px;line-height:1">🤖🧠⚡</div>
      <div style="font-size:24px;font-weight:900;color:#f59e0b">14 AI BOTS RUNNING</div>
      <div style="font-size:19px;color:#8fa3c4">"we already replied"</div>
    </div>
  </div>
  <div style="font-size:22px;font-weight:800;text-align:center;color:#f59e0b">😂 Either get sharper… or outsource your memory</div>
</div>''', transparent=False)

# ---- S3-6: phone on the table with Snapchat messages coming in ----
shot('snapchat-phone.png', 480, 660, '''<div style="position:absolute;inset:12px;display:flex;flex-direction:column;align-items:center;justify-content:center">
  <div style="width:390px;background:#0b0f19;border:6px solid #334155;border-radius:42px;padding:22px 18px 26px;box-shadow:0 24px 60px rgba(0,0,0,.65);transform:rotate(-4deg);display:flex;flex-direction:column;gap:12px">
    <div style="width:90px;height:10px;background:#1e293b;border-radius:99px;align-self:center;margin-bottom:4px"></div>
    <div style="text-align:center;font-size:18px;color:#94a3b8;font-weight:700">📱 Phone on desk · 9:41</div>
    <div style="background:#fffc00;color:#111;border-radius:18px;padding:14px 16px;display:flex;align-items:center;gap:12px;box-shadow:0 6px 18px rgba(255,252,0,.22)">
      <span style="font-size:34px">👻</span>
      <div><div style="font-weight:900;font-size:20px">Snapchat · now</div><div style="font-size:18px;font-weight:700">New Snap from Maya 📸</div></div>
    </div>
    <div style="background:#fffc00;color:#111;border-radius:18px;padding:14px 16px;display:flex;align-items:center;gap:12px">
      <span style="font-size:34px">👻</span>
      <div><div style="font-weight:900;font-size:20px">Snapchat · 1m</div><div style="font-size:18px;font-weight:700">Alex is typing… 💬</div></div>
    </div>
    <div style="background:rgba(255,252,0,.88);color:#111;border-radius:18px;padding:14px 16px;display:flex;align-items:center;gap:12px">
      <span style="font-size:34px">👻</span>
      <div><div style="font-weight:900;font-size:20px">Snapchat · 2m</div><div style="font-size:18px;font-weight:700">2 unread Snaps 🔥</div></div>
    </div>
  </div>
</div>''')

# ---- S5-3: graphic next to Send / Edit text box ----
shot('send-edit-card.png', 560, 200, '''<div class="panel" style="position:absolute;inset:6px;padding:18px 24px;display:flex;align-items:center;gap:18px">
  <div style="width:92px;height:92px;border-radius:20px;background:rgba(56,189,248,.16);border:2px solid #38bdf8;display:flex;align-items:center;justify-content:center;font-size:50px;flex-shrink:0">📧</div>
  <div style="display:flex;flex-direction:column;gap:10px;flex:1">
    <div style="font-size:24px;font-weight:900">✉️ Drafted Email Ready</div>
    <div style="display:flex;gap:12px">
      <span style="background:#22c55e;color:#08120c;font-weight:900;font-size:22px;padding:7px 18px;border-radius:12px">📤 Send</span>
      <span style="background:#f59e0b;color:#111;font-weight:900;font-size:22px;padding:7px 18px;border-radius:12px">✏️ Edit</span>
    </div>
  </div>
</div>''')

# ---- YouTube Thumbnail (1280x720): relates directly to Frame 1 (rising skills bars + Claude Duet) & triggers curiosity ----
shot('youtube-thumbnail.png', 1280, 720, f'''<div style="position:absolute;inset:0;background:radial-gradient(circle at 75% 40%,#1e3a6e 0%,#0b1020 58%,#060914 100%)"></div>
  <div style="position:absolute;left:56px;top:44px;display:flex;align-items:center;gap:14px">
    <span style="background:#ef4444;color:#fff;font-weight:900;font-size:28px;padding:8px 20px;border-radius:12px;letter-spacing:.04em;box-shadow:0 8px 24px rgba(239,68,68,.45)">🔥 WAIT… WHAT?!</span>
    <span style="background:rgba(15,23,42,.85);border:2px solid #38bdf8;color:#38bdf8;font-weight:800;font-size:24px;padding:7px 18px;border-radius:12px">⏱️ 3-MIN EXPLAINER</span>
  </div>
  <div style="position:absolute;left:56px;top:128px;max-width:740px">
    <div style="font-size:84px;font-weight:900;line-height:.98;letter-spacing:-.025em;text-shadow:0 8px 28px rgba(0,0,0,.75)">THE BAR JUST<br><span class="amb">MOVED AGAIN</span></div>
    <div style="margin-top:16px;font-size:32px;font-weight:800;color:#cbd5e1">👀 Why your bots are already behind</div>
  </div>
  <div style="position:absolute;left:56px;bottom:44px;width:720px;height:255px;background:rgba(10,16,32,.86);border:2px solid #263559;border-radius:24px;padding:22px 28px;display:flex;align-items:flex-end;gap:18px;box-shadow:0 18px 40px rgba(0,0,0,.5)">
    <div style="flex:1;height:24%;background:linear-gradient(180deg,#38bdf8,#1e3a8a);border-radius:10px 10px 4px 4px;position:relative"><span style="position:absolute;top:-32px;left:50%;transform:translateX(-50%);font-size:19px;font-weight:800;white-space:nowrap">💬 Chat</span></div>
    <div style="flex:1;height:40%;background:linear-gradient(180deg,#38bdf8,#1e3a8a);border-radius:10px 10px 4px 4px;position:relative"><span style="position:absolute;top:-32px;left:50%;transform:translateX(-50%);font-size:19px;font-weight:800;white-space:nowrap">🧑‍✈️ Copilot</span></div>
    <div style="flex:1;height:60%;background:linear-gradient(180deg,#38bdf8,#1e3a8a);border-radius:10px 10px 4px 4px;position:relative"><span style="position:absolute;top:-32px;left:50%;transform:translateX(-50%);font-size:19px;font-weight:800;white-space:nowrap">🤖 Agents</span></div>
    <div style="flex:1;height:96%;background:linear-gradient(180deg,#f59e0b,#b45309);border:3px solid #fde68a;border-radius:12px 12px 4px 4px;box-shadow:0 0 36px rgba(245,158,11,.55);position:relative"><span style="position:absolute;top:-36px;left:50%;transform:translateX(-50%);font-size:21px;font-weight:900;color:#f59e0b;white-space:nowrap">✨ CLAUDE DUET</span></div>
    <svg viewBox="0 0 660 210" style="position:absolute;inset:20px 24px;width:calc(100% - 48px);height:calc(100% - 40px);pointer-events:none;overflow:visible">
      <path d="M 30 185 Q 340 165 595 14" fill="none" stroke="#ef4444" stroke-width="8" stroke-linecap="round"/>
      <polygon points="602,6 572,14 592,36" fill="#ef4444"/>
    </svg>
  </div>
  <div style="position:absolute;right:48px;top:96px;width:410px;height:520px;border-radius:36px;overflow:hidden;border:6px solid #f59e0b;box-shadow:0 0 70px rgba(245,158,11,.35);background:#0f172a">
    <img src="{PHOTO_URI}" style="width:100%;height:100%;object-fit:cover;object-position:50% 18%">
    <div style="position:absolute;left:18px;right:18px;bottom:18px;background:rgba(6,9,18,.88);border:2px solid #f59e0b;border-radius:16px;padding:10px 14px;text-align:center;font-size:24px;font-weight:900;color:#f59e0b">❓ WHAT CHANGED?</div>
  </div>''', transparent=False)
# ---- S7-3: simplified AI harness diagram (1280x620 for crisp centralized 1080p display) ----
shot('ai-harness.png', 1280, 620, '''<div class="panel" style="position:absolute;inset:10px;padding:36px 44px;display:flex;flex-direction:column;gap:26px">
  <div style="display:flex;align-items:center;justify-content:space-between">
    <div style="font-size:48px;font-weight:900;letter-spacing:-.01em">⚙️ SIMPLIFIED <span class="amb">AI HARNESS</span></div>
    <div style="font-size:24px;font-weight:800;background:rgba(56,189,248,.16);border:2px solid #38bdf8;color:#38bdf8;padding:8px 18px;border-radius:99px">DIY Setup</div>
  </div>
  <div style="display:flex;align-items:center;gap:16px;flex:1">
    <div style="flex:1;background:rgba(255,255,255,.05);border:2px solid #38bdf8;border-radius:22px;padding:24px 16px;text-align:center">
      <div style="font-size:68px;line-height:1">📥</div>
      <div style="font-size:28px;font-weight:900;margin-top:12px">Context</div>
      <div style="font-size:20px;margin-top:4px" class="mut">Mail · Repo · Docs</div>
    </div>
    <div style="font-size:40px;color:#f59e0b;font-weight:900">→</div>
    <div style="flex:1;background:rgba(255,255,255,.05);border:2px solid #a78bfa;border-radius:22px;padding:24px 16px;text-align:center">
      <div style="font-size:68px;line-height:1">🧠</div>
      <div style="font-size:28px;font-weight:900;margin-top:12px">LLM + Tools</div>
      <div style="font-size:20px;margin-top:4px" class="mut">Prompts · Memory</div>
    </div>
    <div style="font-size:40px;color:#f59e0b;font-weight:900">→</div>
    <div style="flex:1;background:rgba(255,255,255,.05);border:2px solid #f59e0b;border-radius:22px;padding:24px 16px;text-align:center">
      <div style="font-size:68px;line-height:1">🛡️</div>
      <div style="font-size:28px;font-weight:900;margin-top:12px">Guardrails</div>
      <div style="font-size:20px;margin-top:4px" class="mut">Rules · Approval</div>
    </div>
    <div style="font-size:40px;color:#f59e0b;font-weight:900">→</div>
    <div style="flex:1;background:rgba(255,255,255,.05);border:2px solid #22c55e;border-radius:22px;padding:24px 16px;text-align:center">
      <div style="font-size:68px;line-height:1">📤</div>
      <div style="font-size:28px;font-weight:900;margin-top:12px">Action</div>
      <div style="font-size:20px;margin-top:4px" class="mut">Draft · Commit</div>
    </div>
  </div>
  <div style="font-size:25px;text-align:center" class="mut">🔧 Your own harness = full control · ✨ Duet = ready out of the box</div>
</div>''')

# ---- S3-5: claude.ai/duet style HITL approval card ----
shot('duet-ui-hitl.png', 680, 520, '''<div style="position:absolute;inset:0;background:#f8fafc;color:#0f172a;border-radius:26px;border:3px solid #f59e0b;padding:24px 28px;display:flex;flex-direction:column;gap:14px">
  <div style="display:flex;align-items:center;justify-content:space-between;border-bottom:1px solid #e2e8f0;padding-bottom:12px">
    <div style="display:flex;align-items:center;gap:10px;font-weight:900;font-size:24px"><span style="width:28px;height:28px;border-radius:50%;background:#c26d53;display:inline-block"></span> claude.ai/duet</div>
    <span style="background:#fef3c7;color:#92400e;font-weight:800;font-size:16px;padding:4px 12px;border-radius:99px">⏸️ Approval Required</span>
  </div>
  <div style="background:#f1f5f9;border-radius:16px;padding:16px 18px;font-size:20px;line-height:1.45">
    <div style="font-weight:800;margin-bottom:6px">✉️ Drafted reply · Skool invite</div>
    <div style="color:#475569">"Hi! Your Delivery Pilot repo access is ready — want me to send this invite now?"</div>
  </div>
  <div style="display:flex;gap:12px;margin-top:auto">
    <div style="flex:1;background:#16a34a;color:#fff;font-weight:900;font-size:22px;padding:12px;border-radius:14px;text-align:center">✓ Approve &amp; Send</div>
    <div style="flex:1;background:#e2e8f0;color:#0f172a;font-weight:800;font-size:22px;padding:12px;border-radius:14px;text-align:center">✏️ Edit</div>
  </div>
</div>''', transparent=False)

# ---- S4-2: accurate launch availability & billing card ----
shot('billing-card.png', 820, 440, '''<div class="panel" style="position:absolute;inset:8px;padding:28px 34px;display:flex;flex-direction:column;gap:16px;justify-content:center">
  <div style="font-size:36px;font-weight:900">🌐 150+ Countries Live</div>
  <div style="background:rgba(239,68,68,.14);border:2px solid #ef4444;border-radius:16px;padding:14px 18px;font-size:24px;font-weight:800;color:#fca5a5">⚠️ Excludes UK, EEA &amp; Switzerland at launch</div>
  <div style="background:rgba(56,189,248,.12);border:1px solid #38bdf8;border-radius:16px;padding:14px 18px;font-size:23px;font-weight:700">🔗 Standalone app: <span class="amb">claude.ai/duet</span> <span class="mut">(not a tab in main Claude)</span></div>
  <div style="font-size:22px;font-weight:700" class="mut">💳 Billing country decides access · Waitlist possible</div>
</div>''')

# ---- S6-1: Why GitHub? glassmorphic callout ----
shot('repo-memory-callout.png', 860, 180, '''<div class="panel" style="position:absolute;inset:6px;padding:18px 26px;display:flex;align-items:center;gap:20px;border-color:#38bdf8">
  <div style="font-size:56px;flex-shrink:0">🐙</div>
  <div>
    <div style="font-size:28px;font-weight:900;color:#38bdf8">Why GitHub as memory?</div>
    <div style="font-size:22px;font-weight:700;margin-top:4px">Structured, version-controlled markdown memory synced via scheduled Actions / MCP.</div>
  </div>
</div>''')

# ---- S6-2 / S6-3: Copy-pasteable Standing Instruction card ----
shot('standing-instruction.png', 940, 290, '''<div style="position:absolute;inset:6px;background:#090f1e;border:2px solid #f59e0b;border-radius:22px;padding:22px 28px;display:flex;flex-direction:column;gap:12px;box-shadow:0 18px 44px rgba(0,0,0,.6)">
  <div style="display:flex;align-items:center;justify-content:space-between">
    <span style="font-size:22px;font-weight:900;color:#f59e0b">📋 STANDING INSTRUCTION · INBOX TRIAGE</span>
    <span style="font-size:17px;font-weight:800;background:rgba(52,211,153,.16);color:#34d399;padding:4px 12px;border-radius:99px">Copy-paste prompt</span>
  </div>
  <div style="background:#11192e;border:1px solid #263559;border-radius:14px;padding:16px 20px;font-family:ui-monospace,Menlo,monospace;font-size:21px;line-height:1.48;color:#e2e8f0">
    Every morning at 8:00 AM: Scan unread emails &amp; Skool repo. Categorize into <span style="color:#f59e0b">[Reply Today]</span>, <span style="color:#38bdf8">[Can Wait]</span>, <span style="color:#94a3b8">[Ignore]</span>. Draft member invites &amp; replies, and hold for my approval before sending.
  </div>
</div>''')

# ---- S8-4 / S8-5: Free template inside Delivery Pilot CTA card ----
shot('delivery-pilot-template.png', 840, 460, '''<div class="panel" style="position:absolute;inset:8px;padding:28px 34px;display:flex;flex-direction:column;gap:16px;justify-content:center">
  <div style="font-size:20px;font-weight:900;background:rgba(245,158,11,.16);color:#f59e0b;border:1px solid #f59e0b;padding:5px 14px;border-radius:99px;align-self:flex-start">🎁 FREE TEMPLATE INSIDE DELIVERY PILOT</div>
  <div style="font-size:36px;font-weight:900;line-height:1.12">Claude Duet Inbox Triage Prompt + GitHub Repo Sync Starter</div>
  <div style="display:flex;flex-direction:column;gap:8px;font-size:23px;font-weight:700;color:#cbd5e1;margin-top:4px">
    <div>✅ Copy-paste Standing Instruction</div>
    <div>✅ Skool → GitHub Sync Action + MCP guide</div>
    <div>✅ Free for students · Mentors &amp; live sessions</div>
  </div>
</div>''')

