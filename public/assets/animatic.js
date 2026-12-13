// Animatic player: plays X-sheet cells as a moving storyboard over the render's sound.
//
//   window.DuetAnimatic.open({
//     title, audio: '/video/renders/x.mp4', total: 184,
//     cells: [{ key, start, end, frame, exposure, img, layer, tween, keyframe, action, scene }],
//     captions: [{ start, end, text, words: [{ w, s, e }] }],   // optional, from frames.json
//     from: 0, to: 184,                                          // optional range (one cell, one scene…)
//   });
//
// Tweens (Hold, Push in, Pull out, Pan left, Pan right, Pop, Fade) are drawn from the cell's
// progress, so scrubbing and pausing show the exact pose. The sound comes from the render; when it
// can't play, a silent clock keeps time. Zero dependencies; styles are injected once.
(function () {
  const CSS = `
  .anx { position: fixed; inset: 0; z-index: 2147483000; background: rgba(3,6,14,.94); display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 10px; padding: 14px; }
  .anx[hidden] { display: none; }
  .anx-head { width: var(--anx-w); display: flex; align-items: center; gap: 10px; color: var(--muted); font-size: 13px; }
  .anx-head b { color: var(--text); font-size: 15px; }
  .anx-stage { position: relative; width: var(--anx-w); aspect-ratio: 16 / 9; overflow: hidden; background: #000; border-radius: 12px; border: 1px solid var(--line); container-type: inline-size; }
  .anx-stage img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; transform-origin: 50% 50%; will-change: transform, opacity; }
  .anx-hud { position: absolute; top: 1.6cqw; right: 1.6cqw; display: flex; gap: .6cqw; font: 700 max(10px, 1.05cqw) ui-monospace, monospace; }
  .anx-hud span { background: rgba(7,11,22,.78); border: 1px solid var(--line); color: var(--text); border-radius: 999px; padding: .3cqw .9cqw; }
  .anx-hud .tw { color: var(--brand); }
  .anx-cap { position: absolute; left: 0; right: 0; bottom: 0; min-height: 12.5cqw; display: flex; align-items: center; justify-content: center; padding: 1.6cqw 13cqw 2.2cqw; background: linear-gradient(rgba(7,11,22,0), rgb(7,11,22) 34%); text-align: center; }
  .anx-cap div { font: 800 3.15cqw/1.22 Arial, Helvetica, sans-serif; color: var(--text); text-shadow: 0 .25cqw .5cqw rgba(0,0,0,.7); }
  .anx-cap div.pop { animation: anxpop .21s ease-out; }
  .anx-cap span.on { color: var(--brand); }
  .anx-cap.off { display: none; }
  @keyframes anxpop { 0% { transform: scale(.94); opacity: 0; } 55% { transform: scale(1.06); opacity: 1; } 100% { transform: scale(1); } }
  .anx-bar { width: var(--anx-w); position: relative; height: 26px; background: #070b16; border: 1px solid var(--line); border-radius: 8px; cursor: pointer; overflow: hidden; }
  .anx-bar i { position: absolute; top: 0; bottom: 0; border-right: 1px solid #070b16; opacity: .55; }
  .anx-bar i.cur { opacity: 1; }
  .anx-bar .range { position: absolute; top: 0; bottom: 0; border: 2px solid var(--text); border-radius: 6px; pointer-events: none; }
  .anx-bar .ph { position: absolute; top: -2px; bottom: -2px; width: 2px; background: var(--text); pointer-events: none; }
  .anx-ctl { width: var(--anx-w); display: flex; gap: 6px; align-items: center; flex-wrap: wrap; color: var(--muted); font-size: 12.5px; }
  .anx-ctl .tc { font: 700 13px ui-monospace, monospace; color: var(--accent); min-width: 150px; }
  .anx-ctl .act { flex: 1; min-width: 200px; color: var(--text); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
  .anx-leg { display: flex; gap: 8px; }
  .anx-leg em { font-style: normal; display: inline-flex; align-items: center; gap: 4px; }
  .anx-leg em::before { content: ''; width: 9px; height: 9px; border-radius: 3px; background: var(--c); }
  `;
  const LAYER_COLOR = { Graphics: 'var(--accent)', Captions: 'var(--brand)', 'A-roll': 'var(--ok)', 'B-roll': 'var(--muted)', FX: 'var(--bad)' };
  const esc = (s) => String(s ?? '').replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const FPS = 30;
  const tc = (t) => { t = Math.max(0, t); const m = Math.floor(t / 60), s = Math.floor(t % 60), f = Math.floor((t % 1) * FPS + 1e-6); return `${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}:${String(f).padStart(2, '0')}`; };
  const ease = (p) => 0.5 - Math.cos(Math.PI * Math.min(1, Math.max(0, p))) / 2;
  const backOut = (p) => { const c = 1.9; p = Math.min(1, Math.max(0, p)) - 1; return 1 + (c + 1) * p * p * p + c * p * p; };

  /** Pose of a cell at time t: { scale, x (%), opacity }. */
  function pose(cell, t) {
    const dur = Math.max(1 / FPS, cell.end - cell.start), dt = Math.max(0, t - cell.start), p = ease(dt / dur);
    switch (cell.tween) {
      case 'Push in': return { scale: 1 + 0.12 * p, x: 0, opacity: 1 };
      case 'Pull out': return { scale: 1.12 - 0.12 * p, x: 0, opacity: 1 };
      case 'Pan left': return { scale: 1.12, x: 4 - 8 * p, opacity: 1 };
      case 'Pan right': return { scale: 1.12, x: -4 + 8 * p, opacity: 1 };
      case 'Pop': return { scale: 0.82 + 0.18 * backOut(dt / 0.35), x: 0, opacity: Math.min(1, dt / 0.12) };
      case 'Fade': return { scale: 1, x: 0, opacity: Math.min(1, dt / 0.6) };
      default: return { scale: 1, x: 0, opacity: 1 };
    }
  }

  let root, st = null;
  function build() {
    if (root) return;
    const style = document.createElement('style');
    style.textContent = CSS;
    document.head.appendChild(style);
    root = document.createElement('div');
    root.className = 'anx';
    root.hidden = true;
    root.setAttribute('data-no-feedback', '');
    root.innerHTML = `
      <div class="anx-head"><b class="anx-title">Animatic</b><span class="anx-sub"></span><span style="flex:1"></span>
        <span class="anx-leg">${Object.entries(LAYER_COLOR).map(([l, c]) => `<em style="--c:${c}">${l}</em>`).join('')}</span>
        <button class="btn-sm anx-x" type="button" title="Close (Esc)">✕ Close</button></div>
      <div class="anx-stage"><img class="anx-b" alt=""><img class="anx-a" alt="">
        <div class="anx-hud"><span class="sc"></span><span class="ly"></span><span class="tw"></span><span class="fr"></span></div>
        <div class="anx-cap"><div></div></div></div>
      <div class="anx-bar"><div class="ph"></div></div>
      <div class="anx-ctl">
        <button class="btn-sm anx-prev" type="button" title="Previous cell (←)">⏮</button>
        <button class="btn-sm anx-play" type="button" title="Play / pause (Space)">▶ Play</button>
        <button class="btn-sm anx-next" type="button" title="Next cell (→)">⏭</button>
        <span class="tc"></span><span class="act"></span>
        <label><input type="checkbox" class="anx-capt" checked> Captions</label>
        <label><input type="checkbox" class="anx-hudt" checked> X-sheet HUD</label>
        <label><input type="checkbox" class="anx-all"> Whole video</label>
      </div>`;
    document.body.appendChild(root);
    const q = (c) => root.querySelector(c);
    st = { a: q('.anx-a'), b: q('.anx-b'), cap: q('.anx-cap'), capText: q('.anx-cap div'), bar: q('.anx-bar'), ph: q('.ph'), hud: q('.anx-hud'), tcEl: q('.tc'), act: q('.act'), play: q('.anx-play') };
    q('.anx-x').onclick = close;
    st.play.onclick = toggle;
    q('.anx-prev').onclick = () => stepCell(-1);
    q('.anx-next').onclick = () => stepCell(1);
    q('.anx-capt').onchange = (e) => st.cap.classList.toggle('off', !e.target.checked);
    q('.anx-hudt').onchange = (e) => { st.hud.style.display = e.target.checked ? '' : 'none'; };
    q('.anx-all').onchange = (e) => { st.range = e.target.checked ? [0, st.total] : st.ownRange; drawBar(); seek(st.range[0]); };
    st.bar.onclick = (e) => { const r = st.bar.getBoundingClientRect(); seek(((e.clientX - r.left) / r.width) * st.total); };
    window.addEventListener('keydown', (e) => {
      if (root.hidden) return;
      if (e.key === 'Escape') close();
      else if (e.key === ' ') { e.preventDefault(); toggle(); }
      else if (e.key === 'ArrowRight') { e.preventDefault(); stepCell(1); }
      else if (e.key === 'ArrowLeft') { e.preventDefault(); stepCell(-1); }
    });
    const size = () => root.style.setProperty('--anx-w', `${Math.floor(Math.min(1280, window.innerWidth - 40, (window.innerHeight - 190) * 16 / 9))}px`);
    window.addEventListener('resize', size);
    size();
  }

  function drawBar() {
    const T = st.total || 1;
    st.bar.querySelectorAll('i, .range').forEach((x) => x.remove());
    const frag = document.createDocumentFragment();
    st.cells.forEach((c, n) => {
      const i = document.createElement('i');
      i.style.left = `${(c.start / T) * 100}%`;
      i.style.width = `${(Math.max(0.05, c.end - c.start) / T) * 100}%`;
      i.style.background = LAYER_COLOR[c.layer] || 'var(--muted)';
      i.title = `${c.frame} · ${c.layer} · ${c.tween} · ${c.keyframe}`;
      i.dataset.n = n;
      frag.appendChild(i);
    });
    if (st.range[0] > 0 || st.range[1] < T) {
      const r = document.createElement('div');
      r.className = 'range';
      r.style.left = `${(st.range[0] / T) * 100}%`;
      r.style.width = `${((st.range[1] - st.range[0]) / T) * 100}%`;
      frag.appendChild(r);
    }
    st.bar.appendChild(frag);
  }

  const now = () => (st.useAudio && st.audio.readyState >= 1 ? st.audio.currentTime : st.clockT + (st.playing ? (performance.now() - st.clockAt) / 1000 : 0));
  function cellAt(t) {
    let lo = 0, hi = st.cells.length - 1, best = 0;
    while (lo <= hi) { const m = (lo + hi) >> 1; if (st.cells[m].start <= t + 1e-6) { best = m; lo = m + 1; } else hi = m - 1; }
    return best;
  }
  function seek(t) {
    t = Math.max(0, Math.min(st.total, t));
    if (st.useAudio) { try { st.audio.currentTime = t; } catch {} }
    st.clockT = t; st.clockAt = performance.now();
    draw(t);
  }
  function stepCell(d) {
    const n = Math.max(0, Math.min(st.cells.length - 1, cellAt(now()) + d));
    seek(st.cells[n].start + 0.001);
  }
  async function play() {
    if (now() >= st.range[1] - 0.02) seek(st.range[0]);
    st.playing = true;
    st.clockT = now(); st.clockAt = performance.now();
    st.play.textContent = '⏸ Pause';
    if (st.useAudio) {
      try { await st.audio.play(); } catch { st.useAudio = false; st.clockAt = performance.now(); }
    }
    loop();
  }
  function pause() {
    st.clockT = now();
    st.playing = false;
    if (st.useAudio) st.audio.pause();
    st.play.textContent = '▶ Play';
  }
  function toggle() { st.playing ? pause() : play(); }
  function loop() {
    if (!st.playing || root.hidden) return;
    let t = now();
    if (t >= st.range[1]) { pause(); seek(st.range[1] - 0.001); return; }
    draw(t);
    requestAnimationFrame(loop);
  }

  function draw(t) {
    const n = cellAt(t), c = st.cells[n];
    if (!c) return;
    if (n !== st.cur) {
      const prevCell = st.cells[st.cur];
      if (prevCell && prevCell.img !== c.img) { // keep the outgoing picture underneath for a short dissolve
        st.b.src = prevCell.img;
        const pp = pose(prevCell, Math.min(t, prevCell.end));
        st.b.style.transform = `translateX(${pp.x}%) scale(${pp.scale})`;
        st.b.style.opacity = 1;
      }
      st.a.src = c.img;
      st.cur = n;
      st.hud.querySelector('.sc').textContent = c.scene || '';
      st.hud.querySelector('.ly').textContent = c.layer;
      st.hud.querySelector('.tw').textContent = c.tween;
      st.act.textContent = `${c.keyframe} — ${c.action || ''}`;
      st.bar.querySelectorAll('i.cur').forEach((x) => x.classList.remove('cur'));
      st.bar.querySelector(`i[data-n="${n}"]`)?.classList.add('cur');
    }
    const p = pose(c, t);
    const dissolve = c.tween === 'Pop' || c.tween === 'Fade' ? 1 : Math.min(1, (t - c.start) / 0.15);
    st.a.style.transform = `translateX(${p.x}%) scale(${p.scale})`;
    st.a.style.opacity = p.opacity * dissolve;
    if (p.opacity * dissolve >= 1) st.b.style.opacity = 0;
    const fr = Math.floor(t * FPS + 1e-6) + 1;
    st.hud.querySelector('.fr').textContent = `X ${String(fr).padStart(4, '0')} · ${fr - c.frame + 1}/${c.exposure}f`;
    st.tcEl.textContent = `${tc(t)} / ${tc(st.total)}`;
    st.ph.style.left = `${(t / (st.total || 1)) * 100}%`;
    // captions
    const cue = st.captions.find((x) => t >= x.start && t < x.end);
    if (cue !== st.cue) {
      st.cue = cue;
      st.capText.className = '';
      st.capText.innerHTML = cue ? cue.words.map((w) => `<span>${esc(w.w)}</span>`).join(' ') : '';
      if (cue) { void st.capText.offsetWidth; st.capText.className = 'pop'; }
    }
    if (cue) st.capText.querySelectorAll('span').forEach((s, i) => s.classList.toggle('on', cue.words[i].s <= t));
  }

  function open(opts) {
    build();
    if (st.audio) { st.audio.pause(); st.audio.removeAttribute('src'); }
    const cells = (opts.cells || []).slice().sort((a, b) => a.start - b.start);
    Object.assign(st, {
      cells, captions: opts.captions || [], total: Number(opts.total) || (cells.length ? cells[cells.length - 1].end : 0),
      cur: -1, cue: undefined, playing: false, clockT: 0, clockAt: performance.now(), useAudio: false,
    });
    st.ownRange = [Math.max(0, opts.from ?? 0), Math.min(st.total, opts.to ?? st.total)];
    st.range = st.ownRange;
    root.querySelector('.anx-all').checked = st.range[0] <= 0 && st.range[1] >= st.total;
    root.querySelector('.anx-title').textContent = opts.title || 'Animatic';
    root.querySelector('.anx-sub').textContent = `${cells.length} cells · ${st.captions.length ? `${st.captions.length} caption cues` : 'no caption timings'} · ←/→ cell · Space play`;
    cells.forEach((c) => { const im = new Image(); im.src = c.img; });
    st.audio = new Audio();
    st.audio.preload = 'auto';
    if (opts.audio) {
      st.audio.src = opts.audio;
      st.useAudio = true;
      st.audio.onloadedmetadata = () => { try { st.audio.currentTime = st.clockT; } catch {} };
      st.audio.onerror = () => { const t = now(); st.useAudio = false; st.clockT = t; st.clockAt = performance.now(); };
    }
    st.b.style.opacity = 0;
    root.hidden = false;
    drawBar();
    seek(st.range[0] + 0.001);
    if (opts.autoplay !== false) play();
  }
  function close() {
    if (!st) return;
    pause();
    root.hidden = true;
  }

  window.DuetAnimatic = { open, close, pose };
})();
