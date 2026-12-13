#!/usr/bin/env python3
"""Initial draft render in the advised format.

A as the spine, B for the phone demo, C for the big-idea beats.
- Latest script from /api/scripts?doc=ours
- Kokoro voiceover per scene (local /api/kokoro/speak)
- One 1920x1080 frame per scene (Chrome screenshot) using storyboard refs
- ffmpeg concat to public/video/renders/initial-format-v1.mp4
"""
import json, os, re, subprocess, tempfile, urllib.request, html, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'public', 'video', 'renders')
FRAMES = os.path.join(OUT, 'initial', 'frames')
AUDIO = os.path.join(ROOT, 'public', 'video', 'assets', 'audio')
os.makedirs(FRAMES, exist_ok=True); os.makedirs(AUDIO, exist_ok=True); os.makedirs(OUT, exist_ok=True)

# F = focus: the slide alone, full frame, no top bar, title or face panel (S1 opens on the centre)
LAYOUT = {'S1':'F','S2':'C','S3':'A','S4':'C','S5':'B','S6':'A','S7':'C','S8':'C'}
SHOW_META = os.environ.get('SHOW_META') == '1'         # scene pill, timecode, brand, layout tag: off in renders viewers see
TAIL_S = float(os.environ.get('TAIL_S', '0.2'))         # pad after each scene's last word: cuts land at about 0.6 s (were ~1.5 s)
END_HOLD_S = float(os.environ.get('END_HOLD_S', '2.0'))  # hold the last scene (the CTA card) after the VO
LOUDNESS = os.environ.get('LOUDNESS', '-14')             # integrated LUFS for the final mix ('' = leave as is)
CARDS = os.path.join(ROOT, 'public', 'video', 'assets', 'cards')
PHOTO = os.path.join(CARDS, 'rifat.jpg')          # presenter photo (make-cards.py)
OUTRO = os.path.join(CARDS, 'outro.png')          # end card: finish on the presenter's face
OUTRO_S = float(os.environ.get('OUTRO_S', '3.5'))  # seconds of end card after the last line (0 = none)
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'

def get_script():
    url = os.environ.get('SCRIPT_URL', 'http://localhost:8080/api/scripts?doc=ours')
    with urllib.request.urlopen(url, timeout=20) as r:
        d = json.load(r)
    return d['versions'][-1]

def speak(text, dest):
    body = json.dumps({'text': text, 'voice': 'bm_daniel', 'speed': 1.0}).encode()
    req = urllib.request.Request('http://localhost:8080/api/kokoro/speak', data=body, headers={'content-type': 'application/json'}, method='POST')
    with urllib.request.urlopen(req, timeout=120) as r:
        data = r.read()
    open(dest, 'wb').write(data)

def dur(path):
    return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',path], text=True).strip())

def clean_vo(vo):
    return re.sub(r'\[[^\]]*\]', '', vo).replace('  ', ' ').strip()

def frame_html(s, layout, img_abs):
    title = html.escape(s['name'])
    onscreen = html.escape(s.get('onscreen',''))
    vo = clean_vo(s['vo'])
    caption = ' '.join(vo.split()[:12]) + ('…' if len(vo.split())>12 else '')
    stage = {'S1':'Hook','S2':'Thesis','S3':'What it is','S4':'What changed','S5':'Demo','S6':'Jobs','S7':'Value','S8':'CTA'}.get(s['id'],'Scene')
    # the presenter's photo (tools/render/make-cards.py) replaces the face-cam silhouette until the face cam is recorded
    face = (f'<div class="face photo"><img src="file://{PHOTO}"><b>RIFAT ERDEM SAHIN</b></div>' if os.path.exists(PHOTO)
            else '<div class="face"><div class="silhouette"></div><b>RIFAT</b><span>face cam</span></div>')
    avatar = f'<img src="file://{PHOTO}">' if os.path.exists(PHOTO) else 'R'
    if layout == 'A':
        body = f'''<div class="grid-a">
          {face}
          <div class="proof"><img src="file://{img_abs}"><div class="onscreen">{onscreen}</div></div>
        </div>'''
    elif layout == 'F':
        body = f'''<div class="full"><img src="file://{img_abs}"></div>'''
    elif layout == 'B':
        body = f'''<div class="full"><img src="file://{img_abs}"><div class="onyx">{onscreen}</div><div class="circle">{avatar}</div></div>'''
    else:
        body = f'''<div class="slide"><img src="file://{img_abs}"><div class="shade"></div><div class="big">{onscreen}</div>{f'<div class="mini">{avatar}</div>' if s['id']=='S8' else ''}</div>'''
    return f'''<!doctype html><meta charset="utf-8"><style>
    *{{box-sizing:border-box;margin:0}} html,body{{width:1920px;height:1080px;background:#0b1020;color:#e7ecf7;font-family:-apple-system,BlinkMacSystemFont,"Helvetica Neue",Arial,sans-serif;overflow:hidden}}
    .wrap{{position:absolute;inset:0;padding:64px 72px}}
    .top,.title,.cap,.meta{{position:relative;z-index:5}}
    .full,.slide{{z-index:1}} .full img,.slide img{{z-index:1}}
    .top{{display:flex;align-items:center;gap:18px;height:64px;visibility:{'visible' if SHOW_META else 'hidden'}}}
    .meta{{visibility:{'visible' if SHOW_META else 'hidden'}}}
    .chip{{background:#f59e0b;color:#111;font-weight:800;border-radius:999px;padding:6px 18px;font-size:22px}}
    .brand{{margin-left:auto;color:#8fa3c4;font-size:22px;letter-spacing:.08em;text-transform:uppercase}}
    .title{{margin-top:28px;font-size:58px;font-weight:800;line-height:1.05;max-width:1500px}}
    .grid-a{{display:grid;grid-template-columns:420px 1fr;gap:40px;margin-top:34px;height:760px}}
    .face{{border:3px solid #f59e0b;border-radius:24px;background:linear-gradient(160deg,#1a2440,#0d1426);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px}}
    .silhouette{{width:170px;height:170px;border-radius:50%;background:#2a3a5c;position:relative}} .silhouette:after{{content:"";position:absolute;left:20px;top:150px;width:130px;height:80px;border-radius:80px 80px 0 0;background:#2a3a5c}}
    .face.photo{{position:relative;overflow:hidden;justify-content:flex-end;padding-bottom:22px}} .face.photo img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 20%}}
    .face.photo b{{position:relative;background:rgba(6,9,18,.78);border-radius:12px;padding:8px 14px;font-size:22px}}
    .circle img,.mini img{{width:100%;height:100%;border-radius:50%;object-fit:cover;object-position:50% 20%}} .circle,.mini{{overflow:hidden}}
    .face b{{font-size:26px;letter-spacing:.1em}} .face span{{color:#8fa3c4;font-size:16px}}
    .proof{{position:relative;border:2px solid #223055;border-radius:24px;overflow:hidden;background:#070b16}}
    .proof img{{width:100%;height:100%;object-fit:cover}}
    .onscreen{{position:absolute;left:24px;right:24px;bottom:24px;background:rgba(5,8,16,.82);border:1px solid #2a3a5c;border-radius:14px;padding:18px 22px;font-size:26px;font-weight:800;letter-spacing:.03em}}
    .full,.slide{{position:absolute;inset:0}}
    .full img,.slide img{{width:100%;height:100%;object-fit:cover;opacity:1}}
    .onyx{{position:absolute;left:72px;right:72px;top:150px;font-size:26px;font-weight:800;background:rgba(5,8,16,.78);border:1px solid #2a3a5c;border-radius:14px;padding:14px 20px;display:inline-block;width:max-content;max-width:1400px}}
    .circle{{position:absolute;left:56px;bottom:210px;width:190px;height:190px;border-radius:50%;border:4px solid #f59e0b;background:#1a2440;display:flex;align-items:center;justify-content:center;font-size:64px;font-weight:800;color:#f59e0b}}
    .shade{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(6,9,18,.9) 0%,rgba(6,9,18,.55) 30%,rgba(6,9,18,0) 40%)}}
    .big{{position:absolute;left:66px;top:178px;width:max-content;max-width:1160px;font-size:72px;font-weight:900;line-height:1.06;letter-spacing:-.01em;background:rgba(6,9,18,.74);border:1px solid #223055;border-radius:22px;padding:26px 32px}}
    .mini{{position:absolute;right:64px;bottom:64px;width:140px;height:140px;border-radius:50%;border:3px solid #f59e0b;background:#1a2440;display:flex;align-items:center;justify-content:center;font-weight:800;color:#f59e0b;font-size:44px}}
    .cap{{position:absolute;left:72px;right:72px;bottom:44px;background:#060a14;border-left:6px solid #38bdf8;border-radius:10px;padding:14px 22px;font-size:24px;color:#dbe6f6}}
    .meta{{position:absolute;right:72px;bottom:44px;color:#5b6788;font-size:18px}}
    </style><body><div class="wrap">
      {'' if layout=='F' else f'''<div class="top"><span class="chip">{s['id']} · {stage}</span><span style="color:#8fa3c4;font-size:20px">{s.get('time','')}</span><span class="brand">Claude Duet · 3-minute explainer</span></div>'''}
      {f'<div class="title">{title}</div>' if layout=='A' else ''}
      {body}
      {'' if os.environ.get('HIDE_CAP') else f'<div class="cap">{html.escape(caption)}</div>'}
      {'' if layout=='F' else f'<div class="meta">layout {layout} · 1920×1080 · 30 fps</div>'}
    </div></body>'''

RUN_ID = re.sub(r'\.mp4$','',os.environ.get('OUT_NAME','initial-format-v1.mp4'))
STARTED = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
def progress(state, done, of):
    '''<id>.progress.json: live status for /render (git-ignored); a local server seeing it start favorites /render.'''
    try:
        json.dump({'render':RUN_ID,'state':state,'frame':done,'of':of,'unit':'scenes','fps':None,'etaSeconds':None,'startedAt':STARTED,
                   'updatedAt':time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),'pid':os.getpid()}, open(os.path.join(OUT,f'{RUN_ID}.progress.json'),'w'))
    except OSError: pass
def favorite_render():
    '''⭐ A render started: pin /render in the menu favorites on the synced site (SYNC_URL, default
    https://claude-duet.fly.dev; SYNC_URL=off for tests). Local servers pick it up from the progress file. Fail-soft.'''
    sync = os.environ.get('SYNC_URL','https://claude-duet.fly.dev').rstrip('/')
    if not sync or sync == 'off': return
    try:
        req = urllib.request.Request(f'{sync}/api/menu/favorite', data=json.dumps({'key':'render','reason':f'draft render of {RUN_ID} started'}).encode(),
                                     headers={'content-type':'application/json'}, method='POST')
        added = json.load(urllib.request.urlopen(req, timeout=3)).get('added')
        print(f"⭐ /render favorite on {sync}: {'added' if added else 'already there'}")
    except Exception: print(f'⭐ /render favorite: {sync} not reachable (skipped)')

def main():
    latest = get_script(); scenes = latest['scenes']
    print('script:', latest['label'], len(scenes), 'scenes')
    progress('rendering', 0, len(scenes)); favorite_render()
    parts=[]; report=[]
    for i,s in enumerate(scenes):
        progress('rendering', i, len(scenes))
        sid=s['id']; layout=LAYOUT.get(sid,'A')
        img=os.path.join(ROOT,'public','storyboard','refs',f'{sid}.jpg')
        clean=os.path.join(os.path.dirname(FRAMES),'clean',f'{sid}.png')
        if os.path.exists(clean): img=clean
        if not os.path.exists(img):
            img=os.path.join(ROOT,'public','shotlist','competitor2',f'c2_{s["time"].split("-")[0].replace(":","-")}.jpg')
        audio=os.path.join(AUDIO,f'{sid}.mp3')
        if not os.path.exists(audio) or os.environ.get('FORCE_VO'):
            speak(clean_vo(s['vo']), audio)
        # trim the voice's trailing silence (word timings start at 0, so the lead is untouched); the gap at a cut is then TAIL_S
        trimmed=os.path.join(FRAMES,f'{sid}.vo.wav')
        subprocess.run(['ffmpeg','-y','-v','error','-i',audio,'-af','areverse,silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.05,areverse',trimmed],check=True)
        audio=trimmed
        ad=dur(audio)
        page=os.path.join(FRAMES,f'{sid}.html'); png=os.path.join(FRAMES,f'{sid}.png')
        open(page,'w').write(frame_html(s,layout,img))
        ok=False
        for attempt in range(4):
            r=subprocess.run([CHROME,'--headless=new','--disable-gpu',f'--screenshot={png}','--window-size=1920,1080','--hide-scrollbars',f'file://{page}'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            if r.returncode==0 and os.path.exists(png):
                ok=True; break
            time.sleep(1.2)
        if not ok:
            raise SystemExit(f'Chrome screenshot failed for {sid}')
        # plate frame: the same layout with the slide's components painted out (build-ins in the animatic)
        plate=os.path.join(os.path.dirname(FRAMES),'clean',f'{sid}-plate.png')
        if os.path.exists(plate):
            ppage=os.path.join(FRAMES,f'{sid}-plate.html'); ppng=os.path.join(FRAMES,f'{sid}-plate.png')
            open(ppage,'w').write(frame_html(s,layout,plate))
            subprocess.run([CHROME,'--headless=new','--disable-gpu',f'--screenshot={ppng}','--window-size=1920,1080','--hide-scrollbars',f'file://{ppage}'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        seg=os.path.join(FRAMES,f'{sid}.mp4'); vd=ad+0.3+TAIL_S+(END_HOLD_S if i==len(scenes)-1 else 0)
        padded=os.path.join(FRAMES,f'{sid}.pad.wav')
        subprocess.run(['ffmpeg','-y','-v','error','-i',audio,'-af',f'adelay=300:all=1,apad=pad_dur={vd:.3f},volume=1.0','-t',f'{vd:.3f}','-ar','24000','-ac','1',padded], check=True)
        subprocess.run(['ffmpeg','-y','-v','error','-loop','1','-i',png,'-i',padded,'-t',f'{vd:.3f}','-r','30',
                        '-c:v','libx264','-preset','veryfast','-tune','stillimage','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest',seg], check=True)
        parts.append(seg); report.append({'scene':sid,'layout':layout,'audio_s':round(ad,2),'video_s':round(vd,2),'onscreen':s.get('onscreen','')})
        print(f'{sid} layout {layout} audio {ad:.2f}s -> {vd:.2f}s')
    if OUTRO_S > 0 and os.path.exists(OUTRO):
        seg=os.path.join(FRAMES,'outro.mp4')
        subprocess.run(['ffmpeg','-y','-v','error','-loop','1','-i',OUTRO,'-f','lavfi','-i','anullsrc=r=24000:cl=mono','-t',f'{OUTRO_S:.3f}','-r','30',
                        '-vf','scale=1920:1080,format=yuv420p','-c:v','libx264','-c:a','aac','-b:a','192k','-shortest',seg], check=True)
        parts.append(seg); print(f'outro end card {OUTRO_S:.1f}s')
    lst=os.path.join(FRAMES,'list.txt')
    open(lst,'w').write('\n'.join(f"file '{p}'" for p in parts))
    out=os.path.join(OUT, os.environ.get('OUT_NAME','initial-format-v1.mp4'))
    if LOUDNESS:
        # normalise the mix for YouTube (-14 LUFS, -1 dBTP); picture is copied
        subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',lst,'-c:v','copy','-af',f'loudnorm=I={LOUDNESS}:TP=-1:LRA=11','-ar','48000','-c:a','aac','-b:a','192k',out], check=True)
    else:
        subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',lst,'-c','copy',out], check=True)
    total=dur(out)
    json.dump({'script':latest['label'],'total':total,'scenes':report,'outro_s':OUTRO_S if os.path.exists(OUTRO) else 0}, open(os.path.join(OUT, os.environ.get('OUT_JSON','initial-format-v1.json')),'w'), indent=2)
    progress('done', len(scenes), len(scenes))
    print('rendered', out, 'total', total, 's')

if __name__=='__main__': main()
