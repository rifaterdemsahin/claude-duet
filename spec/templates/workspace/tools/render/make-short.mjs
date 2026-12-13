#!/usr/bin/env node
// Cut a vertical Short (1080×1920, 30 fps, ≤60 s) from a finished render (MASTER_SPEC §6.1). Zero dependencies;
// needs ffmpeg and Google Chrome (for the hook/CTA overlay, so emoji and type match the site).
//
//   node tools/render/make-short.mjs spec/shorts/<id>.json [--dry-run]
//
// The plan lists segments in source seconds. Each is snapped to word boundaries from
// public/video/renders/<render>.captions.json (no clipped words), cut with 60 ms audio fades, stacked
// in order, and laid out vertically: blurred full-bleed background, the 16:9 render fit to width in
// the middle (its burned-in captions stay readable), hook on top, CTA below. Loudness −14 LUFS / −1 dBTP.
// Writes public/video/shorts/<id>.mp4, <id>.json, <id>.jpg (poster) and updates index.json for /short.
import { readFile, writeFile, mkdir, mkdtemp, rm } from 'node:fs/promises';
import { existsSync } from 'node:fs';
import { join, dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { execFileSync } from 'node:child_process';
import { tmpdir } from 'node:os';

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), '..', '..');
const CHROME = process.env.CHROME || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const W = 1080, H = 1920, VW = 1080, VH = 608, VY = Math.round((H - VH) / 2), MAX_S = 60;
const planPath = process.argv[2];
if (!planPath) { console.error('usage: node tools/render/make-short.mjs spec/shorts/<id>.json [--dry-run]'); process.exit(2); }
const plan = JSON.parse(await readFile(resolve(ROOT, planPath), 'utf8'));
const src = join(ROOT, plan.source || `public/video/renders/${plan.render}-animated.mp4`);
if (!existsSync(src)) { console.error(`make-short: source not found: ${src}`); process.exit(1); }
const esc = (s) => String(s).replace(/[&<>]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' }[c]));

// ---- snap segments to word boundaries ----
let words = [];
try {
  const cap = JSON.parse(await readFile(join(ROOT, `public/video/renders/${plan.render}.captions.json`), 'utf8'));
  words = cap.cues.flatMap((c) => c.words || []).sort((a, b) => a.s - b.s);
} catch { console.warn('make-short: no captions.json; using the plan times as given'); }
const segs = plan.segments.map((g) => {
  let from = g.from, to = g.to;
  if (words.length) {
    const i = words.findIndex((w) => w.s >= g.from - 0.06);
    const j = words.map((w) => w.e <= g.to + 0.06).lastIndexOf(true);
    if (i !== -1 && j >= i) {
      const prevEnd = i > 0 ? words[i - 1].e : 0, nextStart = j + 1 < words.length ? words[j + 1].s : Infinity;
      from = Math.max(prevEnd + 0.03, words[i].s - 0.15, 0);
      to = Math.min(nextStart - 0.03, words[j].e + 0.25);
      g.text = words.slice(i, j + 1).map((w) => w.w).join(' ');
    }
  }
  return { ...g, from: +from.toFixed(3), to: +to.toFixed(3), dur: +(to - from).toFixed(3) };
});
const total = segs.reduce((a, s) => a + s.dur, 0);
console.log(segs.map((s, n) => `${n + 1}. ${s.from.toFixed(2)}–${s.to.toFixed(2)} (${s.dur.toFixed(1)} s) ${s.why || ''}`).join('\n'));
console.log(`total ${total.toFixed(1)} s`);
if (total > MAX_S) { console.error(`make-short: ${total.toFixed(1)} s is over ${MAX_S} s; trim the plan`); process.exit(1); }
if (process.argv.includes('--dry-run')) process.exit(0);

// ---- overlay (hook on top, CTA below, transparent window for the video) ----
const tmp = await mkdtemp(join(tmpdir(), 'short-'));
const overlay = join(tmp, 'overlay.png');
await writeFile(join(tmp, 'overlay.html'), `<!doctype html><meta charset="utf-8"><style>
html,body{margin:0;width:${W}px;height:${H}px;overflow:hidden;background:transparent;font-family:-apple-system,'Segoe UI',system-ui,sans-serif;color:#e7ecf7}
.top{position:absolute;left:60px;right:60px;top:${VY - 430}px;height:370px;display:flex;flex-direction:column;justify-content:flex-end;gap:18px}
.tag{align-self:flex-start;background:#f59e0b;color:#0b1020;font-weight:900;font-size:34px;padding:8px 22px;border-radius:999px}
.hook{font-size:84px;line-height:1.05;font-weight:900;letter-spacing:-.02em;text-shadow:0 6px 24px rgba(0,0,0,.7)}
.frame{position:absolute;left:0;right:0;top:${VY - 6}px;height:${VH + 12}px;border-top:6px solid #f59e0b;border-bottom:6px solid #f59e0b}
.cta{position:absolute;left:60px;right:60px;top:${VY + VH + 70}px;display:flex;flex-direction:column;gap:16px;align-items:center;text-align:center}
.cta b{font-size:56px;font-weight:900;background:rgba(11,16,32,.82);border:3px solid #38bdf8;border-radius:28px;padding:18px 34px}
.cta span{font-size:34px;font-weight:700;color:#9aa6c4;text-shadow:0 4px 16px rgba(0,0,0,.8)}
</style><body><div class="top"><div class="tag">${esc(plan.tag || '⚡ New AI agent')}</div><div class="hook">${esc(plan.hook)}</div></div>
<div class="frame"></div><div class="cta"><b>${esc(plan.cta)}</b><span>${esc(plan.ctaSub || 'Subscribe for the next breakdown')}</span></div></body>`);
execFileSync(CHROME, ['--headless=new', '--disable-gpu', `--screenshot=${overlay}`, `--window-size=${W},${H}`, '--hide-scrollbars', '--default-background-color=00000000', `file://${join(tmp, 'overlay.html')}`], { stdio: 'ignore' });

// ---- cut, stack, lay out, normalise ----
const outDir = join(ROOT, 'public/video/shorts');
await mkdir(outDir, { recursive: true });
const out = join(outDir, `${plan.id}.mp4`);
const F = 0.06;
const parts = segs.map((s, n) =>
  `[0:v]trim=${s.from}:${s.to},setpts=PTS-STARTPTS,fps=30[v${n}];` +
  `[0:a]atrim=${s.from}:${s.to},asetpts=PTS-STARTPTS,afade=t=in:d=${F},afade=t=out:st=${Math.max(0, s.dur - F).toFixed(3)}:d=${F}[a${n}]`).join(';');
const cat = `${segs.map((_, n) => `[v${n}][a${n}]`).join('')}concat=n=${segs.length}:v=1:a=1[cv][ca]`;
const layout = `[cv]split[c1][c2];` +
  `[c1]scale=-2:${H},crop=${W}:${H},gblur=sigma=40,eq=brightness=-0.28:saturation=0.8[bg];` +
  `[c2]scale=${VW}:${VH}:flags=lanczos[fg];` +
  `[bg][fg]overlay=0:${VY}[base];[base][1:v]overlay=0:0,format=yuv420p[vout];` +
  `[ca]loudnorm=I=-14:TP=-1:LRA=11,aresample=48000[aout]`;
execFileSync('ffmpeg', ['-v', 'error', '-y', '-i', src, '-loop', '1', '-i', overlay,
  '-filter_complex', `${parts};${cat};${layout}`, '-map', '[vout]', '-map', '[aout]', '-shortest',
  '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-r', '30', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out], { stdio: ['ignore', 'ignore', 'inherit'] });
execFileSync('ffmpeg', ['-v', 'error', '-y', '-ss', '1.5', '-i', out, '-frames:v', '1', '-vf', 'scale=540:-1', join(outDir, `${plan.id}.jpg`)]);
const probe = JSON.parse(execFileSync('ffprobe', ['-v', 'error', '-show_entries', 'format=duration,size', '-of', 'json', out], { encoding: 'utf8' })).format;
await rm(tmp, { recursive: true, force: true });

// ---- record ----
const meta = { id: plan.id, render: plan.render, plan: planPath, builtAt: new Date().toISOString(), width: W, height: H, fps: 30,
  duration: +(+probe.duration).toFixed(2), bytes: +probe.size, video: `/video/shorts/${plan.id}.mp4`, poster: `/video/shorts/${plan.id}.jpg`,
  title: plan.title, description: plan.description, fullVideo: plan.fullVideo, hook: plan.hook, cta: plan.cta, segments: segs };
await writeFile(join(outDir, `${plan.id}.json`), JSON.stringify(meta, null, 2) + '\n');
const idxPath = join(outDir, 'index.json');
let idx = { shorts: [] };
try { idx = JSON.parse(await readFile(idxPath, 'utf8')); } catch {}
idx.shorts = [{ id: meta.id, render: meta.render, duration: meta.duration, builtAt: meta.builtAt, json: `/video/shorts/${plan.id}.json` }, ...(idx.shorts || []).filter((s) => s.id !== meta.id)];
await writeFile(idxPath, JSON.stringify(idx, null, 2) + '\n');
console.log(`short: ${out.replace(ROOT + '/', '')} · ${meta.duration} s · ${(meta.bytes / 1e6).toFixed(1)} MB`);
