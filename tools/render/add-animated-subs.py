#!/usr/bin/env python3
"""Add animated subtitles to the initial render.

- Regenerates each scene with Kokoro /dev/captioned_speech (audio + word timings).
- Cue = 8–12 words (build-captions.mjs); each word fills amber as spoken (ASS karaoke) with a pop-in.
- Re-renders the base video without the static caption bar, then burns the ASS file in.
"""
import base64, json, os, re, subprocess, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
AUDIO = os.path.join(ROOT, 'public', 'video', 'assets', 'audio')
OUT = os.path.join(ROOT, 'public', 'video', 'renders')
ASS = os.path.join(OUT, 'initial-format-v2.ass')
VOICE = 'bm_daniel'
SPEED = 1.0

def get_script():
    with urllib.request.urlopen('http://localhost:8080/api/scripts?doc=ours', timeout=20) as r:
        return json.load(r)['versions'][-1]

def clean(vo): return re.sub(r'\[[^\]]*\]', '', vo).replace('  ', ' ').strip()

def captioned(text):
    body = json.dumps({'model':'kokoro','input':text,'voice':VOICE,'speed':SPEED,'response_format':'mp3','stream':False}).encode()
    req = urllib.request.Request('http://127.0.0.1:8880/dev/captioned_speech', data=body, headers={'content-type':'application/json'}, method='POST')
    with urllib.request.urlopen(req, timeout=180) as r:
        return json.load(r)

def dur(path):
    return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',path], text=True).strip())

def ts(t):
    h=int(t//3600); m=int((t%3600)//60); s=t%60
    return f'{h}:{m:02d}:{s:05.2f}'

def ass_time(t):
    h=int(t//3600); m=int((t%3600)//60); s=t%60
    return f'{h}:{m:02d}:{s:05.2f}'

script = get_script()
scenes = script['scenes']
words_by = {}
durations = {}
for s in scenes:
    sid = s['id']; text = clean(s['vo'])
    data = captioned(text)
    open(os.path.join(AUDIO, f'{sid}.mp3'), 'wb').write(base64.b64decode(data['audio']))
    toks = data.get('timestamps') or []
    words = [{'w': t['word'], 'start': t['start_time'], 'end': t['end_time']} for t in toks]
    words_by[sid] = words
    durations[sid] = dur(os.path.join(AUDIO, f'{sid}.mp3'))
    print(f"{sid}: {len(words)} words, audio {durations[sid]:.2f}s")

# Word timings → <ID>.words.json; cues + ASS come from the shared builder
# (tools/hyperframes/build-captions.mjs: 8–12 words per cue, never across a sentence end,
# punctuation on its word, script spelling for numbers).
for s in scenes:
    sid = s['id']
    json.dump({'scene': sid, 'script': script.get('label', ''), 'text': clean(s['vo']), 'voice': VOICE,
               'audioDuration': round(durations[sid], 3),
               'words': [{'w': w['w'], 'start': round(w['start'], 3), 'end': round(w['end'], 3)} for w in words_by[sid]]},
              open(os.path.join(AUDIO, f'{sid}.words.json'), 'w'), indent=1)

env = dict(os.environ, HIDE_CAP='1', OUT_NAME='initial-format-v2-base.mp4', OUT_JSON='initial-format-v2-base.json')
subprocess.run(['python3', os.path.join(ROOT,'tools','render','initial-format-render.py')], check=True, env=env)
subprocess.run(['node', os.path.join(ROOT, 'tools', 'hyperframes', 'build-captions.mjs'), 'initial-format-v2-base'], check=True)
ASS = os.path.join(OUT, 'initial-format-v2-base.ass')
base = os.path.join(OUT, 'initial-format-v2-base.mp4')
final = os.path.join(OUT, 'initial-format-v2.mp4')
subprocess.run(['ffmpeg','-y','-v','error','-i',base,'-vf',f'ass={ASS}','-c:v','libx264','-crf','20','-preset','medium','-c:a','copy','-movflags','+faststart',final], check=True)
print('subtitled render:', final, f'{dur(final):.2f}s')
