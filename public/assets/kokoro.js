// Kokoro TTS controls shared by every page (loaded by nav.js).
// Works with the local Kokoro API through /api/kokoro/speak; fails soft on Fly.io.
(function () {
  const DEFAULT_VOICE = 'bm_daniel';
  const IS_LOCAL = ['localhost', '127.0.0.1', '[::1]'].includes(location.hostname);
  const cache = new Map();
  const state = { audio: null, key: null, token: 0, playing: false, label: '' };

  const emit = (name, detail = {}) => {
    state.playing = name === 'playing';
    window.dispatchEvent(new CustomEvent('kokoro-state', { detail: { state: name, ...detail } }));
  };
  const keyFor = (text, voice, speed) => `${voice}|${speed}|${text}`;

  async function fetchAudio(text, voice, speed) {
    const key = keyFor(text, voice, speed);
    if (cache.has(key)) return cache.get(key);
    const res = await fetch('/api/kokoro/speak', {
      method: 'POST',
      headers: { 'content-type': 'application/json' },
      body: JSON.stringify({ text, voice, speed }),
    });
    if (!res.ok) {
      let message = `HTTP ${res.status}`;
      try { const j = await res.json(); if (j && j.error) message = j.error; } catch (e) {}
      throw new Error(message);
    }
    const url = URL.createObjectURL(await res.blob());
    cache.set(key, url);
    if (cache.size > 40) {
      const [oldKey, oldUrl] = cache.entries().next().value;
      cache.delete(oldKey);
      URL.revokeObjectURL(oldUrl);
    }
    return url;
  }

  function stop() {
    state.token += 1;
    if (state.audio) {
      try { state.audio.pause(); state.audio.currentTime = 0; } catch (e) {}
    }
    state.audio = null;
    state.key = null;
    state.label = '';
    emit('idle');
  }

  async function speak(text, opts = {}) {
    const clean = String(text || '').trim();
    if (!clean) throw new Error('Nothing to read');
    const voice = opts.voice || DEFAULT_VOICE;
    const speed = Number(opts.speed) || 1;
    stop();
    const token = state.token;
    state.label = opts.label || '';
    emit('synth', { label: state.label });
    try {
      const url = await fetchAudio(clean, voice, speed);
      if (token !== state.token) return false;
      const audio = new Audio(url);
      state.audio = audio;
      state.key = keyFor(clean, voice, speed);
      emit('playing', { label: state.label });
      await new Promise((resolve, reject) => {
        audio.onended = resolve;
        audio.onerror = () => reject(new Error('Audio playback failed'));
        audio.play().catch(reject);
      });
      if (token === state.token) emit('idle');
      return true;
    } catch (err) {
      const message = IS_LOCAL ? err.message : `${err.message} — Kokoro runs on your Mac: open localhost:8080 or use the Send to Kokoro TTS extension`;
      if (token === state.token) emit('error', { label: state.label, error: message });
      throw new Error(message);
    }
  }

  let statusCache = { at: 0, value: null };
  async function status(force = false) {
    if (!IS_LOCAL) {
      return { ok: false, hosted: true, docker: false, container: false, detail: 'hosted page: open localhost:8080, or use the Send to Kokoro TTS extension which calls your Mac directly' };
    }
    if (!force && statusCache.value && Date.now() - statusCache.at < 20000) return statusCache.value;
    try {
      const res = await fetch('/api/prereq-status', { cache: 'no-store' });
      const j = await res.json();
      const value = {
        ok: Boolean(j.kokoro && j.kokoro.ok),
        detail: (j.kokoro && j.kokoro.detail) || 'unknown',
        docker: j.docker && j.docker.ok,
        container: j.container && j.container.ok,
      };
      statusCache = { at: Date.now(), value };
      return value;
    } catch (e) {
      const value = { ok: false, detail: 'backend unreachable', docker: false, container: false };
      statusCache = { at: Date.now(), value };
      return value;
    }
  }

  window.KokoroCtl = {
    speak,
    stop,
    status,
    voice: DEFAULT_VOICE,
    get playing() { return state.playing; },
    get label() { return state.label; },
    isSpeaking: (label) => state.playing && state.label === label,
  };

  // Any element with data-kokoro="text" or data-kokoro-from="selector" becomes a listen button.
  document.addEventListener('click', async (e) => {
    const el = e.target.closest('[data-kokoro], [data-kokoro-from]');
    if (!el) return;
    e.preventDefault();
    const text = el.dataset.kokoro || (el.dataset.kokoroFrom ? (document.querySelector(el.dataset.kokoroFrom) || {}).value : '');
    const label = el.dataset.kokoroLabel || 'line';
    if (window.KokoroCtl.isSpeaking(label)) { window.KokoroCtl.stop(); return; }
    const old = el.textContent;
    try {
      el.textContent = '⏳ …';
      await window.KokoroCtl.speak(text, { label });
    } catch (err) {
      el.textContent = old;
      el.title = `Kokoro: ${err.message}`;
      return;
    }
    el.textContent = old;
  });
})();
