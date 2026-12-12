#!/usr/bin/env python3
"""Add animated subtitles to the initial render.

- Regenerates each scene with Kokoro /dev/captioned_speech (audio + word timings).
- Cue = up to 5 words; each word fills amber as spoken (ASS karaoke) with a pop-in.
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

header = '''[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,Arial,66,&H000B9EF5,&H00FFFFFF,&H00101828,&H80000000,-1,0,0,0,100,100,1,0,1,5,2,2,90,90,74,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
'''
events = []
start = 0.0
for s in scenes:
    sid = s['id']; words = words_by[sid]; ad = durations[sid]; vd = ad + 1.0
    offset = start + 0.3  # audio delay in the segment
    cue = []; cue_len = 0
    def flush(cue):
        if not cue: return
        t0 = cue[0]['start'] + offset
        t1 = cue[-1]['end'] + offset + 0.08
        parts = []
        for i, w in enumerate(cue):
            nxt = cue[i+1]['start'] + offset if i+1 < len(cue) else t1
            cs = max(1, int(round((nxt - (w['start'] + offset)) * 100)))
            parts.append(f'{{\\kf{cs}}}{w["w"]}')
        text = ' '.join(parts)
        pop = '{\\fad(70,40)\\t(0,110,\\fscx107\\fscy107)\\t(110,210,\\fscx100\\fscy100)}'
        events.append(f'Dialogue: 0,{ass_time(t0)},{ass_time(t1)},Sub,,0,0,0,,{pop}{text}')
    for w in words:
        cue.append(w); cue_len += len(w['w']) + 1
        if len(cue) >= 5 or cue_len > 26:
            flush(cue); cue = []; cue_len = 0
    flush(cue)
    start += vd

open(ASS, 'w').write(header + '\n'.join(events) + '\n')
print('ASS cues:', len(events), '→', ASS)

env = dict(os.environ, HIDE_CAP='1', OUT_NAME='initial-format-v2-base.mp4', OUT_JSON='initial-format-v2-base.json')
subprocess.run(['python3', os.path.join(ROOT,'tools','render','initial-format-render.py')], check=True, env=env)
base = os.path.join(OUT, 'initial-format-v2-base.mp4')
final = os.path.join(OUT, 'initial-format-v2.mp4')
subprocess.run(['ffmpeg','-y','-v','error','-i',base,'-vf',f'ass={ASS}','-c:v','libx264','-crf','20','-preset','medium','-c:a','copy','-movflags','+faststart',final], check=True)
print('subtitled render:', final, f'{dur(final):.2f}s')
