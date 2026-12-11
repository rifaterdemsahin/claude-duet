// Page feedback box: a text box + copy button on every page (loaded by nav.js).
// Drafts persist per path in localStorage; copying produces one paste-ready block.
(function () {
  const path = location.pathname;
  const draftKey = 'duet-page-feedback:' + path;
  const pageLabel = (document.body.dataset.page || path.replace(/^\//, '') || 'index');
  const pageTitle = document.title.split('·')[0].trim() || pageLabel;

  function escapeHtml(s) {
    return String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  }

  function mount() {
    const main = document.querySelector('main');
    if (!main || document.getElementById('page-feedback')) return;
    const section = document.createElement('section');
    section.className = 'card';
    section.id = 'page-feedback';
    section.style.marginTop = '24px';
    section.innerHTML = `
      <h2 style="margin-top:0">📝 Feedback on this page</h2>
      <p class="stat" style="margin-top:0">Notes on <b>${escapeHtml(pageTitle)}</b>. Drafts stay in this browser; <b>Copy feedback</b> puts one paste-ready block on the clipboard.</p>
      <label class="stat" style="display:block"><b>Your feedback</b></label>
      <textarea id="pageFeedbackText" style="width:100%;min-height:110px" placeholder="What should change on this page? Be specific: section, wording, number, missing link…"></textarea>
      <div class="toolbar" style="margin-top:10px">
        <button class="btn primary" type="button" id="pageFeedbackCopy">📋 Copy feedback</button>
        <button class="btn" type="button" id="pageFeedbackSave" title="Also record it in the activity feed">💾 Save to activity</button>
        <button class="btn" type="button" id="pageFeedbackClear">🗑 Clear</button>
        <span class="status" id="pageFeedbackStatus"></span>
      </div>`;
    main.appendChild(section);

    const box = section.querySelector('#pageFeedbackText');
    const status = section.querySelector('#pageFeedbackStatus');
    try { box.value = localStorage.getItem(draftKey) || ''; } catch (e) {}
    box.addEventListener('input', () => {
      try { localStorage.setItem(draftKey, box.value); } catch (e) {}
    });

    const block = () => {
      const text = box.value.trim();
      if (!text) return '';
      return [
        `# Feedback on ${pageTitle}`,
        `Page: ${location.origin}${path}`,
        `Saved: ${new Date().toISOString()}`,
        '',
        text,
      ].join('\n');
    };

    section.querySelector('#pageFeedbackCopy').addEventListener('click', async () => {
      const text = block();
      if (!text) { status.textContent = 'Write something first.'; return; }
      try {
        await navigator.clipboard.writeText(text);
        status.textContent = 'Copied.';
      } catch (e) {
        box.focus();
        box.select();
        status.textContent = document.execCommand('copy') ? 'Copied.' : 'Clipboard blocked — text selected.';
      }
    });

    section.querySelector('#pageFeedbackSave').addEventListener('click', async () => {
      const text = box.value.trim();
      if (!text) { status.textContent = 'Write something first.'; return; }
      status.textContent = 'Saving…';
      try {
        const res = await fetch('/api/activity', {
          method: 'POST',
          headers: { 'content-type': 'application/json' },
          body: JSON.stringify({ action: 'feedback', detail: `${path}: ${text}` }),
        });
        status.textContent = res.ok ? 'Saved to activity.' : `Could not save (${res.status}).`;
      } catch (e) {
        status.textContent = 'Could not save: ' + e.message;
      }
    });

    section.querySelector('#pageFeedbackClear').addEventListener('click', () => {
      box.value = '';
      try { localStorage.removeItem(draftKey); } catch (e) {}
      status.textContent = 'Cleared.';
    });
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', mount);
  else mount();
})();
