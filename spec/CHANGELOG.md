# Changelog

All notable changes to the Claude Duet video workspace. The app version is in `package.json` and reported by `/healthz`.

## 0.69.2 · 🚀 £3.90 YouTube test is live

- **Launch log (`public/data/ads-launch.json`):** campaign `claude-duet · min-spend` created in the GBP account for exactly £3.90 total, 14–19 Dec 2026 (Enabled · Eligible; Google estimate 220–720 views at £0.01–£0.03). Channel linked from YouTube Studio and approved in Google Ads; screenshot of the created campaign added. Own-audience segments created; their exclusion is still to retry, and the hourly spend guard is an owner step.
- **Runbook (`spec/ads/RUNBOOK.md`):** link from the channel side when the Ads login doesn't own the channel (never pick a look-alike channel from search), and create YouTube segments before excluding them; brand-new segments can fail to save as exclusions while they populate.

## 0.69.1 · Ads launch moves to a GBP account

- **Launch log (`public/data/ads-launch.json`):** new launch `claude-duet-2026-12-gbp`. A second Google Ads account was finished in Expert mode (UK · UK time · GBP, which can't be changed later) with a £3.90 cap; the ₺190 TRY draft stays a draft and never spends. Payment method: the owner adds it on Google's payment screen, never Claude.

## 0.69.0 · 🚀 Ads launch log, runbook and passkey guide

- **🚀 Launch log on `/ads` (`public/data/ads-launch.json`, MASTER_SPEC §6.2):** the first real launch (Claude Duet video `BWLZbg5IXcU`, ₺190 ≈ $5 cap, 14–19 Dec 2026) step by step with ✅/⏳/⬜ status, screenshots (`public/ads/shots/<launch>/`) and copy-ready code (oEmbed check, plan, prereq ticks, spend guard).
- **Runbook (`spec/ads/RUNBOOK.md`):** the 18 Google Ads UI steps Claude follows in Chrome, why there is no API route (no secrets, so nothing in Key Vault; vault names listed in case one is added later), and what stays with the owner.
- **Passkey guide (`spec/ads/GOOGLE_PASSKEYS.md`):** why Google Ads' "Confirm that it's you" fails with "Your admin has not enabled passkeys for sign-in" (Workspace *Skip passwords* off) and the two fixes: password via *Try another way*, or the Admin console setting.
- **Plan in any currency:** `/api/ads` clamps now allow account currencies (cap ≤ 100 000, CPV ≤ 1 000); the default video is `BWLZbg5IXcU`.

## 0.68.0 · 📣 YouTube ads readiness on /ads and /prerequisites

- **Ads readiness status (`public/assets/ads-status.js`, MASTER_SPEC §6.2):** one card on both `/ads` and `/prerequisites` showing what must be true before the $5 test can run. 🤖 auto checks: plan saved, cap with daily ≤ cap, own audience excluded, 3+ keywords and a country, in-feed copy, video public and embeddable (YouTube oEmbed, fail-soft). ✋ manual steps ticked on either page and saved on the server: Google Ads account, payment method, channel linked, campaign with the exact name, own-audience exclusion, budget + end date, spend guard previewed, guard hourly. Shows **✅ ready to launch** or **⏳ n/total done**.
- **API:** `GET /api/ads/status`, `POST /api/ads/prereqs {id, done}` (store key `adsPrereqs`, logged to activity).

## 0.67.0 · 📣 YouTube Ads: a $5 cold-audience test

- **YouTube Ads (`/ads`, 🚀 Publish, MASTER_SPEC §6.2):** plans a test that shows the video to people outside your own audience for the least money: $5 hard cap ($1/day, ~5 days), Google Ads video campaign that excludes your subscribers and past viewers (YouTube Studio Promote as the simpler fallback), in-feed format, max CPV, tight keywords, made-for-kids excluded. Live estimate (days, view range from an assumed CPV), route-specific setup steps, a copyable setup brief, results (spend, paid views, avg % viewed, likes, subscribers, clicks → cost per view/subscriber/like) and a verdict that compares paid retention with organic.
- **Spend guard (`GET /api/ads/guard.js`):** a Google Ads Script generated from the saved plan; runs hourly and only pauses matching video campaigns once lifetime spend reaches the cap or today's spend reaches the daily budget. The workspace itself never calls Google or spends money.
- **API:** `GET/POST /api/ads` (store key `ads`, clamped input, `estimate` computed server-side). Workflow `publish` stage gains the `ads-test` task.

## 0.66.0 · Shorts thumbnail

- **Short v2 cover (`public/video/shorts/claude-duet-short-v2-thumb.png`, 1080×1920):** *"Normal Claude waits. Duet messages YOU first"* with 📲, the 🤖 Claude Duet tag and "⏱️ 40-second breakdown"; no face, text inside the centre 1080×1350 for the 4:5 grid crop.
- **`make-short.mjs` (MASTER_SPEC §6.1):** builds the cover from the plan's `thumbnail` with every Short, or alone with `--thumb-only`. `/short` shows it with a PNG download.

## 0.65.0 · Short v2: simple cards, only what the voice says

- **Short v2 (`spec/shorts/claude-duet-short-v2.json`, `/short`):** 39.5 s, rebuilt from the v1 review. The header is gone, the presenter's face is gone, and the CTA shows only on a 3 s end card. Every card shows just the phrases the voice-over says, each appearing on its word: hook *"Normal Claude waits for a question → Duet messages you first"*, morning brief, email/calendar/Slack, its own cloud computer, asks before anything sensitive, junior colleague, send/edit, price bars, *"it does the first pass, I do the judgement"*. Big ≤4-word captions, −14.9 LUFS.
- **`make-short.mjs` cards layout (MASTER_SPEC §6.1):** `layout: "cards"` with `beats` + `endCard`; one Chrome-rendered state per item/caption change with frame-exact timing, `bars` kind, end-card music. v1's `framed` layout still builds. §6.1 now carries the Short rules (hook first, only voice-over items, no header, no face, CTA at the end).

## 0.64.0 · Vertical Short and the 🚀 Publish menu

- **Short (`/short`, `tools/render/make-short.mjs`, MASTER_SPEC §6.1):** a 51 s 1080×1920 Short cut from the final `initial-format-v13` render (`spec/shorts/claude-duet-short-v1.json`): out for everyone → what it is (messages you first, own cloud computer, asks before anything sensitive) → "my whole IT career in one button" → price comparison → "you cannot out-memorise the change" → "it does the first pass, I do the judgement". Segments snap to word boundaries; blurred fill, fit-to-width frame, hook + CTA overlay, −14 LUFS. The page plays and downloads it, copies the Shorts title and description and lists the segments.
- **🚀 Publish menu group (`nav.js`, MASTER_SPEC §5):** `📺 YouTube Publish` (`/videos`) moved out of `▶️ Video & Review` and joined by `📱 Short`; five menu groups now.
- **Pipeline (`/render`):** step 5c builds the Short. Workflow `publish` stage gains the `short` task.

## 0.63.0 · Final video: ❓ Why page with scoring, spec catch-up and a frozen spec snapshot

- **Why (`/why`, ✍️ Plan & Script, MASTER_SPEC §18):** new page and `GET/POST /api/why` for the rationale behind the video (reverse response marketing; a format that performs for a small channel; self-learning journey; content for the Skool community; multi-purpose reuse) and a weighted scoring system: five criteria with weights summing to 100, each scored 0–5 **planned** (before building) and **actual** (after publishing), totals out of 100 with 🟢/🟡/🔴 bands. Planned score: 91/100 🟢. Copy as markdown; saves verified with `SaveStatus`.
- **Final spec snapshot (`npm run spec:snapshot`, `tools/spec/snapshot.mjs`):** when a video is final, `spec/` is frozen into `spec-releases/<app>-v<version>-<label>/` with a `RELEASE.md`, indexed in `public/data/spec-releases.json` and listed on `/why`. This release takes the first one: `spec-releases/claude-duet-v0.63.0-final/`.
- **Spec catch-up (v0.55–v0.62.1):** MASTER_SPEC §0 feature index, §3.1 (`/api/why`), §5 navigation (`❓ Why`, `📺 YouTube Publish`), §6 (final voice swap contract, review → render loop, native 1080p + `dim` alpha, external AI critique, publish package, confirm destructive actions), §7 (start with `/why`, end with the snapshot) and new §18; REUSABLE_PATTERNS, spec README and the skill procedure (the "no text-to-speech" rule now matches the fal.ai final voice).
- **Workflow (`spec/workflow.json` + starter):** `why` task opens the script stage; `spec-snapshot` and `why-actual` tasks close the publish stage; `afterEveryChange` includes the snapshot when a video is final.

## 0.62.1 · YouTube Publish link in Video & Review menu

- **Navigation & Review (`nav.js`, `/review`):** Renamed `/videos` to `📺 YouTube Publish` in the `▶️ Video & Review` menu and added a `📺 YouTube Publish` quick-link button to `/review`'s top toolbar.

## 0.62.0 · Render v13: fal.ai British documentary voice & layout polish

- **Voiceover (`fal-ai/elevenlabs/tts/turbo-v2.5` · `George`):** Re-generated S1–S8 narration with a charismatic British male documentary voice and full multi-chunk word timings.
- **S1 hook:** Strengthened the opening line and `hook-thumb.png` so viewers immediately know why they are here and what they get in 3 minutes.
- **S2 (`0:49`) & S3 (`0:56`):** Enlarged the S2 flywheel (`[0.54, 0.34, 0.34, 0.52]`) with a bigger 🧭 emoji + 2-line `purpose` (`r = 82` outer pills, zero overlap), and added `background-size: contain` to `.anx-fx .ins.mat` so S3's `duet-ui-updates.jpg` never stretches.
- **S5 (`1:39`), S6 & S7 (`2:25`):** Raised the S5 face circle (`bottom: 210px`) above captions, held `🧠 judgement stays with me` through `s6-3` and `s6-4`, and wrote `Duet`, `Grok bot`, and `ChatGPT Dots` inside the S7 bars.

## 0.61.3 · Azure invoice prerequisite on /prerequisites

- **Prerequisites (`/prerequisites`):** Added the Azure subscription invoice check and direct link (`portal.azure.com/.../invoices`) to both the checklist and tool matrix so `dp-kv-deliverypilot` Key Vault access for YouTube uploads is tracked.

## 0.61.2 · Auto-favorite /videos in publish stage

- **Favorites & Workflow (`server.mjs`, `spec/MASTER_SPEC.md` §16):** Moving the workflow into the `publish` stage (`POST /api/workflow {current: "publish"}`) now automatically pins `/videos` (YouTube title, description, thumbnail & embed) to `⭐ Favorites` via `addMenuFavorite`.

## 0.61.1 · Workflow updated for /critic video ingestion

- **Workflow (`spec/workflow.json` & `/workflow`):** Added the `critic-ingest` task (*"Ingest rendered video in /critic (AI critique prompt + versioned answers)"*) to `previs` and updated `publish` directions for `/critic` ingestion and `/videos` YouTube metadata.

## 0.61.0 · Render v12 & /critic versioned AI review

- **Critic (`/critic`):** Added the `🤖 AI Critique Prompt & Versioned Answers` panel (`externalReviews` in `critique.json`) storing the prompt and versioned analysis for `initial-format-v11`.
- **S1 (`00:00`):** Removed the placeholder thumbnail badge from `hook-thumb.png` and sized it cleanly over the top header (`[0.06, 0.05, 0.88, 0.175]`).
- **S3 (`00:54–01:16`):** Replaced mockups with the uploaded `claude.ai/duet` UI (`duet-ui-updates.jpg`), added `duet-ui-hitl.png` (Approve & Send / Edit), and added `🛡️ Sandboxed VM · Injection Guardrails` next to the cloud computer.
- **S4 (`01:18–01:26`):** Dimmed UK/EEA/CH on the S4 launch map and replaced `billing-country.jpg` with `billing-card.png` (`Excludes UK, EEA & Switzerland at launch • Access via claude.ai/duet`).
- **S6 (`01:52–02:14`):** Added `repo-memory-callout.png` (*Why GitHub?*) and the copy-pasteable `standing-instruction.png` prompt card.
- **S7 & S8 (`02:18–03:20`):** Updated Dots to `$20+ (Plus/Pro)`, added `🖥️ Shared cloud VM across bots` on Grok, fixed the `02:44` header overlap (`title-cost.png` `1220×236`), added cloud workflow pills, hid the living-room heater in `s8-4`/`s8-5`, and added `delivery-pilot-template.png` on the left.

## 0.60.1 · YouTube title, description & embed on /videos

- **Videos (`/videos`):** Added copyable YouTube title (*"Claude Duet Explained in 3 Minutes — The Bar Just Moved Again"*), chaptered description for `https://youtu.be/ZFz_SbOAjIw`, thumbnail preview, and YouTube embed alongside `format-v11`.

## 0.60.0 · Render v11: native 1080p visual polish & centralized S7 AI Harness

- **1080p visuals:** `extract-frames.mjs` now extracts all scene slides, end card, and build-in plates at native **1920×1080** (`-q:v 2`, previously `960×540`), and `animatic.js` refines 1080p shadows, gradients, and pill borders.
- **S7 (`02:32.7`) AI Harness:** Upgraded `ai-harness.png` to `1280×620`, centered it at `[0.16, 0.14, 0.68, 0.58]`, and added `dim` `alpha: 0.86` support in `animatic.js` / `server.mjs` / `build-animation-plan.mjs` to fade out the background behind the diagram.
- **Review (`/review`):** Set `format-v11` as the current render.

## 0.59.1 · YouTube thumbnail on top of /review

- **YouTube Thumbnail (`youtube-thumbnail.png`):** Generated a 1280×720 high-curiosity YouTube thumbnail in `make-cards.py` (*"THE BAR JUST MOVED AGAIN"*, presenter + rising skills bars matching Frame 1 `s1-1`) and added it to the top of `/review` with a download button and side-by-side Frame 1 preview.

## 0.59.0 · Render v10: all 13 format-v9 review notes implemented

- **S1:** Added curiosity thumbnail hook (`hook-thumb.png`) at top of `s1-1`, animated **bot race** (`race` FX) in `s1-2`, **9GAG** comedy meme (`meme-sharper.png`, documented 9GAG rule in `MASTER_SPEC.md`) in `s1-4`, and original alternating Claude Duet UI text in `duet-routines.jpg` (`s1-5`).
- **S2 & S8 transitions:** Fixed `inset`, `label`, `flywheel`, and `cover` in `animatic.js` so carried-over elements (`dur <= 0.05`) never vanish/flicker at cell cuts (`00:41.1` and `03:01.1`). Split `s2-5` flywheel center text `🤝 Duet\n+ you` onto 2 lines.
- **S3:** Added full-color emojis to the S3 task boxes (`💬 Channels`, `📋 Tasks`, `✉️ Invites`, `📥 Triage`) and a desk phone with incoming Snapchat notifications (`snapchat-phone.png`) in `s3-6`.
- **S4:** Removed `"That is the headline; the details can wait —"` from `S4.mp3`, `S4.words.json`, and `s4-3` anchor.
- **S5:** Added emoji graphics to all S5 data-source boxes and `send-edit-card.png` next to the `📤 Send / ✏️ Edit` text box in `s5-3`.
- **S7 & S8:** Added simplified AI harness diagram (`ai-harness.png`) in `s7-3` and animated `burn` FX (money burning 💵💸🔥) over the `auto-charge` box in `s8-1`. Mixed to `-14.4 LUFS` and set `format-v10` as current on `/review`.

## 0.58.1 · /review Clear all confirmation

- **Review (`/review`):** clicking **🗑️ Clear all** now asks for confirmation (`confirm(...)`) before clearing the active feedback notes for the current version.

## 0.58.0 · Render v9: publish-ready polish — locked camera, one style, music + sound effects, −14 LUFS

From the v8 recommendations, the external review and the final-cut brief.

**Picture**
- No production chrome on screen: the scene pill, timecode, brand strip and layout tag are hidden (`SHOW_META=1` brings them back). Their space is kept, so layout-A mapping holds.
- **Locked camera:** every cell is `wide`, so no label, bar or node is ever cropped. Only the end card keeps a slow push.
- One visual style: the supplied illustrations sit on navy brand mats (`inset` `mat`).
- Dims let 60% through (were 38%), so dimmed bars and labels stay readable.
- Nothing sits in the caption band any more: every label, chip and card ends above y 0.81.
- In layout-A scenes (S3, S6) the caption band starts right of the face panel, so captions never cover the face.

**By scene**
- **S1:** the bots pop in big from the first beat. The found-lead card is 30% larger. S1-5 shows the real Duet routines screen (shot list C2-05, name blurred) instead of the empty chat.
- **S2:**
  - The painted ring and the small "expectations" caption are gone.
  - The flywheel is the only loop: four numbered pills (1 build · 2 push limits · 3 fix · 4 repeat), hidden until its cue.
  - The out-memorise card sits lower.
  - The first-pass card sits over the bars while the loop stays visible.
- **S3:** the HITL label lifts above the subtitles.
- **S4:** no dimming for "the details can wait"; 👉 next: what it does.
- **S5:** the synced phone arrives on "phone". The drafted-reply card (SEND ALL / EDIT) lands on "send". 📥 daily inbox triage: active ✅.
- **S6:** the chips sit above the subtitles.
- **S7:** the first bar builds on the first beat.
- **S8:**
  - The point gets its own headline (💳 THE REAL COST: AUTO-CHARGED USAGE, `make-cards.py` `title-cost.png`) until the ask.
  - The Jevons card starts on "point". 🧥 then / 🔥 now are large on the right.
  - The weekly-limit card moves off the headline.
  - On "Join" the slide's own membership card is painted out with a plate crop (`inset` `flat`, `src: plate:S8`, `crop: <region>`), so there is one Delivery Pilot card, not two.
  - The CTA holds 2 s after the last word (`END_HOLD_S`).

**Sound**
- Scene cuts are tight: the voice's trailing silence is trimmed and the pad is 0.2 s, so gaps are about 0.6 s (were 1.5 s). v9 runs 3:28 (v8 3:33).
- New `tools/render/mix-audio.mjs`:
  - a composed Am–F–C–G music bed, measured and calibrated to sit 20 dB under the voice after sidechain ducking; it fades in, lifts for S8 and fades out;
  - synthesised whoosh on cuts, pop when a card or clip lands, click on big labels, and a soft hit on the end card, never two within 0.35 s;
  - loudnorm to −14 LUFS / −1 dBTP.
  - It keeps the dry voice and refuses to mix a mix. `<id>-mix.json` lists every effect with its time.
- The draft render is normalised to −14 LUFS too (`LOUDNESS`).

## 0.57.0 · Render v8: supporting visuals on their spoken lines

- Nine supporting illustrations (`public/video/assets/visuals/`) land as `inset` cards on the word they illustrate, each box sized to the image's aspect ratio:
  - S1-4 *found lead* phone on “lead”, gone on “either”;
  - S2-3 *cannot out-memorise change / self-learn*, held into S2-4 until “build”;
  - S2-5 *first pass: Claude Duet → judgement: you* on “first”;
  - S3-2 *you ask | Duet asks you*, held into S3-3 until “every”;
  - S3-5 *HITL* drafted reply with SEND ALL / EDIT on “asks”;
  - S4-2 *billing country check* on “billing”;
  - S5-1 *synced from laptop* phone with channels on “history”;
  - S8-3 *weekly limit* on “usage”;
  - S8-5 *Delivery Pilot* membership card on “Join”, before the outro.
- A card that carries across a cut re-appears instantly in the next cell (`dur` 0.05) so it does not blink.
- **`/critic` recommendations → prompt:** the critic watches the whole render (frames every 2 s plus the sound) and writes timed recommendations to `critique.json` `recommendations[]` (`at`, `scene`, `text`). `/critic` shows them in an editable text box that autosaves per render in the browser (`localStorage`), with **📋 Copy as prompt** to paste back to Claude and **↺ Reset to critic**.
- **Fixes found by watching the whole render:**
  - The `clip` footage was painted at the wrong size in headless Chrome, leaving the right two-thirds black. Frames now paint into a `<canvas>`.
  - The outro end card never showed, because the `end` cell started at the last frame. `extract-frames.mjs` now starts it at `total − outro_s`, and `cellPlan` honours an earlier `lineStart` for the end card. v7's animated MP4 still has both faults; v8 is the fixed one.
- Render `initial-format-v8` (same draft and voice as v7) is current on `/review`; `/critic` reviews it.

## 0.56.0 · Render v7 from the v6 review: your face, real Duet UI, B-roll, Jevons infographic, emojis

- **Show, not tell:** every chip, label, bubble and bar label in the animation plan carries an emoji (☀️ morning brief, 🙋 HITL, 💳 auto-charge, 📊 usage …).
- **Presenter on screen:** `tools/render/make-cards.py` (new) builds cards as HTML → headless Chrome screenshots (so emoji render): the presenter photo, a name card (face, Rifat Erdem Sahin, 🏢 IBM · 🪟 Microsoft, LinkedIn) that slides into the empty right half of S2 on “IBM”, and a 1920×1080 outro. The draft render puts the photo in the layout-A face panel (S3, S6) and the B/C corner circles instead of the silhouette, and appends a 3.5 s end card so the film **ends on your face** (`OUTRO_S`).
- **S2-2 shows the actual Claude Duet UI** from the shot list (C2-03, Duet’s welcome “… come to you when something needs you”), with the other creator’s name blurred.
- **Script v13:** S3 says “I use my second brain and my GitHub repos as context holders.”
- **Footage:** a new `clip` move plays muted video in a box, seeked to the cell time (the capture awaits each seek), with `rate`, `from` and `until`. S3-6 cuts to junior-developer B-roll generated in Canva (`public/video/assets/broll/junior-dev.mp4`) on “a junior colleague with better manners”.
- **S8 infographic:** auto-charge × Jevons paradox in the centre (🤖 AI does more → 📈 we use more → 💳 auto-charge tops up → 🔁 usage and spend rise) from “auto-charge” until “like”, then the heater picture. `inset` gains `bare` (no frame, whole image) and `until` (leaves on a cue).
- **Critic fixes:** one ring in S2-4 (the slide ring now builds on S2-5); the S8-3 usage meter and chips moved off the illustration; the silhouette is gone.
- **Render `initial-format-v7`** (3:33) is current on `/review`, `/critic` reviews it, and `/render` lists the cards step.

## 0.55.0 · Download links on /render

- **⬇ Downloads on `/render`:** every render row and the player list the files that exist for it, each a real `download` link with a clear file name: 🎞️ animated MP4 (`<id>-animated.mp4`), 🎬 draft MP4 (`<id>-draft.mp4`), 💬 subtitles (`.ass`), 🔤 captions JSON and 📄 scene report, with MP4 sizes. The main download under the player is highlighted. `GET /api/renders` now returns `files: {ass, captions, report}` beside `draft` and `animated`.
- The `/render` player is full width (site.css caps videos at 360 px elsewhere).

## 0.54.0 · Starting a render pins /render to ⭐ Favorites

- **Auto-favorite on render start:** when a render process starts, `/render` is added to the menu's ⭐ Favorites (once; nothing changes if it is already there, and it comes back on the next render if you unstar it). The activity feed logs “⭐ render auto-favorited: … started”.
- **Three ways in, all fail-soft:** `capture-animatic.mjs` calls the new `POST /api/menu/favorite {key, reason}` on the server it captures from and on the synced site (`SYNC_URL`, default Fly; `SYNC_URL=off` for tests); `initial-format-render.py` calls the synced site; and every local server watches `public/video/renders/*.progress.json` every 5 s and favorites `/render` when a fresh run appears. The endpoint only accepts real page keys (`CLEAN_PAGES`) and is idempotent.
- **Draft renders report progress too:** `initial-format-render.py` writes `<id>.progress.json` (state `rendering`, scene n of 8 → `done`), so `/render` shows a 🎬 rendering bar for the draft as well as the capture, and lists a new render id before its MP4 exists.

## 0.53.0 · Render v6 from the v5 review: centred hook, Duet hub, cloud computer, connected lines; /changes shows time and age

- **Script v12:** S2 opens on “Every few months …”: “The core message:” is gone (S2 voice-over regenerated, 30.1 s).
- **S1 focuses on the centre:** new layout **F** (`initial-format-render.py`) shows the slide alone, full frame — no top bar, title or face panel. The chart, the workspace card and its three rows sit in the middle; the case-chip row and the face arrow that covered the rows are gone.
- **S1 ends on the real Claude Duet shot:** the shot list's C2-01 workspace screenshot (`/shotlist/competitor2/v2/c2_00-15.jpg`) slides in as an `inset` on “Claude Duet” in S1-5.
- **S3:** the centre hub is a Claude Duet graphic (two rings, “Claude Duet”, “runs on your tokens · proactively”) instead of “TOKENS”, and “its own computer in the cloud” — a cloud with a monitor — builds in above it on “computer” and connects down.
- **No lines to nowhere (S3, S5):** connector lines are no longer painted on the slides. `make-clean-assets.py` → `link()` writes each connector to `regions.json` `_links`; a build may carry `link: [x1, y1, x2, y2]`, and the builder emits a new **`link`** move that draws the line on the same word as its node and keeps it for the rest of the scene (`animatic.js`, `sanitizeMotion`, `build-animation-plan.mjs`).
- **Render `initial-format-v6`** (3:28, 112 moves, 34 build-ins): `initial-format-v6-animated.mp4` is the default on `/review`; `/critic` reviews it.
- **New `/render` page** (▶️ Video & Review), inspired by the render page of the jimmy-vs-joe explainer: the status of every render from `GET /api/renders` (draft and animated MP4 sizes, script version, length, frames, plates, caption cues, whether the animation plan and the critic point at it, the render `/review` calls current), a **live capture bar** (`capture-animatic.mjs` now writes `<id>-animated.progress.json`: frame, fps, ETA, capturing → encoding → done | failed; git-ignored; the page polls every 5 s while it runs), a player with scene jumps, the storyboard stills (click to seek) and the six pipeline steps with copy buttons. **Search** (`/` to focus, `?q=` in the URL) filters renders, scenes, storyboard lines and commands together and highlights the matches.
- **`/changes` shows date · time · how long ago** for every curated entry, script version and activity row (refreshed each minute). `node tools/changes/sync-changes.mjs` adds new CHANGELOG releases to `public/data/changes.json` with their release time (`at`, from git) — the curated log had stopped at 0.44.0.

## 0.52.0 · The animated video: build-ins on the spoken word, and a keynote critic

- **The whole video is animated now:** `initial-format-v5-animated.mp4` is the 🎞️ animatic rendered to the real file. `tools/render/capture-animatic.mjs` drives headless Chrome over the DevTools protocol (Node built-ins only), draws every frame of `/animatic-render?v=<render>` (camera, moves, build-ins and the 8–12-word karaoke captions as a pure function of time) and pipes them to ffmpeg with the draft's Kokoro voice-over. `/review` opens it by default.
- **Only what is being said is on screen:** `make-clean-assets.py` writes a **plate** per slide (`S<n>-plate.png`, the slide with every component painted out); the render script turns plates into plate frames and `extract-frames.mjs` copies them (`s<n>-plate.jpg`). `spec/animation/plan.json` → `builds` names each component and the word that brings it in (e.g. S4's three fact cards on “countries”, “waitlist”, “billing”; S7's bars on “Duet”, “Grok”, “Dots”); the builder turns them into `cover` moves (33 build-ins) that hide the box with the plate until that word and wipe it in. Covers draw after `pop` and before overlays, so a popped card still hides its unspoken rows.
- **`/critic` rebuilt** as a keynote-style critique of the latest render (`/data/critique.json`): black stage, one idea per slide, the animated video, what works, the three fixes that matter, and one slide per scene with a verdict (Keep / Simplify / Cut), the critique, what to do, a live silent loop of that scene's animatic and motion numbers computed from the plan (moves per 10 s, build-ins, overlays, time to the first move). **▶ Present** turns it into full-screen slides; **📋 Copy fixes as prompt** collects the fixes.

## 0.51.0 · Machine doctor, updated prerequisites and evals

- **`npm run doctor`** (`tools/setup/doctor.sh`): one POSIX script checks Node 20+, git (macOS stub aware), ffmpeg/ffprobe, python3 + Pillow, Google Chrome, Docker/Colima/Kokoro, the Fly.io CLI and whether `FAL_KEY` / `DEEPINFRA_API_KEY` are set (never their values), and prints the exact install command for this machine's package manager. Check-only: it installs nothing. Patterns learned from the `v2.video/install.sh` one-command installer are written up in spec §8.1.
- **`/prerequisites`** gains a live **🧰 Machine check** table (from `/api/prereq-status` → `tools`) with a Copy fixes button; the macOS/Linux commands, checklist and cost table now include Python + Pillow, Chrome, git via `xcode-select`, Fly and the fal.ai slide-art step.
- **Evals:** `npm run evals` runs 14 fake-machine cases (`spec/evals/prereqs/`): ready Mac, missing ffmpeg, git stub, old Node, apt as user, apk as root, no package manager, optional tools missing, Docker stopped, Pillow missing, keys never leaked (JSON and text), the not-ready report and a bad option. `npm run check` now runs them. A mutated doctor (leaked key, dropped sudo) fails 3 cases, so the evals do catch regressions.

## 0.50.0 · Render v4: slide fixes + fal.ai illustrations, /review on v4

- **Draft render `initial-format-v4`** (3:28, script v11) is now the default on `/review` (v1 stays in the version menu; the scene list reads the selected render's JSON) and the latest on `/frames`.
- **Slide fixes** in `tools/render/make-clean-assets.py`: content on layout-C slides (S2, S4, S7, S8) now sits below the headline instead of under it, and the layout-C shade only darkens the headline band. S4 now shows what the script says (world map + 150+ countries · waitlist · billing country) instead of the unscripted usage panel; S7 shows the three scripted agents in VO order (Duet $20, Grok bot $30, ChatGPT Dots $20) without the DeepSeek bar or clipped label, with drawn check marks; S5's nodes clear the on-screen bar and the face circle; S8 pairs a then → now picture with the Delivery Pilot card. S2 is now drawn by the same script.
- **fal.ai illustrations** (`tools/fal/scene-art.mjs`, prompts in `spec/render/scene-art.json`): text-free art only — the S4 dotted world map and the S8 sweater → heater picture (flux/dev, 2 variants each, about $0.06; `--dry-run` prints the estimate and the script refuses anything over $2). All words and numbers stay drawn locally, so no model invents a label or price. The key is read from `FAL_KEY` only.
- **Animation regions follow the slides:** the slide script writes `clean/regions.json`, merged into `spec/animation/plan.json`; S4's three frames are rewritten (map wipe, facts light up on their words, spotlight), S8-1 wipes the then → now picture in on “heater”. 40/40 frames, 108 moves, 0 warnings.

## 0.49.0 · Frames feedback applied: script v11, new draft v3, story-driven animation moves

- **Script v11** (from 25 `/frames` annotations): 13 voice-over edits in S1, S2, S5, S7, S8 (installing bots as assistants, cases outsourced, “simplified video in less than three minutes”, IBM/Microsoft compounding times, force it to its limits, meaningful purpose, IT career, talks/updates/builds/repeats, apps, “at this stage”, Jevons paradox + heater, budget warning, “we … as a community”). Every edit stays inside its sentence so the frame keys (s1-1 … end) are unchanged. `[CONFIRM: final cut under 3:00]` added to S1.
- **Draft render `initial-format-v3`** (3:28) with fresh Kokoro VO + word timings, no burned caption bar (`HIDE_CAP=1`), 80 caption cues and 40 per-sentence frames. `initial-format-render.py` takes `SCRIPT_URL`.
- **New animatic moves:** `bars` (growing bars, last one amber), `curve` (exponential curve draws), `chips` (items arrive in turn, the last makes an entrance), `inset` (crop of another frame slides in — `"src": "frame:s1-1"`), `counter`, `fill` (database/meter fills), `flywheel` (labels light up, centre text lands), `bubble` (assistant asks/talks), and `size: "lg"` labels. Still, overlay, move list, server sanitizer and plan builder all understand them.
- **Plan rewritten** for s1-1…s1-5, s2-1, s2-2, s2-4, s3-4…s3-6, s5-3, s5-4, s5-6, s6-1, s8-1, s8-3, s8-4: rising skills bar with Duet last, bots arriving and Duet's dramatic entry, outsourced attention, career chips + compounding curve, Duet UI inset, purpose flywheel, data filling up, HITL bubble, assistant bubbles, job captions timed to the words, then → now heater. 40/40 frames, 104 moves, 0 warnings.

## 0.48.0 · Feedback on animation descriptions

- **Select any words in an animation description and press 💬 Feedback on this**, on the card's description box, the motion spec, the numbered move list, or the description line under the 🎞️ animatic. The note is filed under the frame (`s2-2 · 00:27:03 · S2 … › Animation description`) and lands in the 💬 dock, **Collect prompt** and `/feedback` with the rest.
- **Reusable opt-in:** `feedback.js` now takes selections inside any `textarea`/`input` marked `data-feedback="Label"` and inside `[data-feedback]` containers outside `main`; `data-fb-section` names the section. The feedback pop, composer and toast sit above full-screen players.
- **Animatic:** pressing its description pauses playback, and its Space/arrow/Esc shortcuts step aside while you type a note.
- **Spec:** §16, §0 index, reusable index, AGENTS.md.

## 0.47.0 · Animation descriptions, motion stills and the motion in the player

- **Every frame has an animation description and a motion spec** (camera start → end + numbered moves: reveal, pop, highlight, spotlight, arrow, chip, fade). All 40 frames are written in `spec/animation/plan.json` against named regions of each layout, with moves timed to spoken words; `tools/hyperframes/build-animation-plan.mjs` builds them (40/40 frames, 94 moves, every word anchor resolved) into `public/data/animation-plan.json`.
- **See it as a still:** each card's frame carries the annotated motion (CAM START → CAM END, numbered boxes, arrows, chips; **Motion overlay** toggle), a **Start · Mid · End** pose strip, the move list with times, and the editable description + motion JSON. Edits redraw the still at once and autosave.
- **See it in the player:** the 🎞️ animatic now performs the camera moves and the moves, and shows the description under the picture. Still and player share one renderer, so they always match.
- **Saved + exported:** `/api/animation` keeps a per-frame description and sanitized motion (only when changed from the plan); X-sheet CSV/JSON and `/api/animation/xsheet` include both; the storyboard PDF adds an ANIMATION block, drops the ACTION block when it only repeats the spoken line, and prints quotes, dashes and arrows instead of “?”.
- **Spec:** §6 animation-description pattern, §0 index, reusable index, AGENTS.md.

## 0.46.0 · Animatic preview, real sentence timing, 8–12-word captions

- **🎞️ Animatic on `/frames`:** play the whole video, one scene, or one X-sheet cell as a moving storyboard: each cell's image posed by its tween (Hold, Push in, Pull out, Pan, Pop, Fade), the render's sound, karaoke captions, an X-sheet HUD and a layer-coloured scrub bar (`public/assets/animatic.js`). Unsaved panel edits play straight away.
- **Real timings:** `tools/kokoro/word-timings.mjs` writes Kokoro word timings for each scene (all 8 match the committed MP3s). `extract-frames.mjs` now uses real sentence spans and takes **one real grab per sentence**: 40 distinct frames instead of 9 shared slides.
- **Line-locked X-sheet:** `public/assets/xsheet-plan.mjs` (shared by page + server) starts each cell where its line starts (frame 1 for the first, the scene start for each opener), so the cells tile all 5,522 frames; exports list cells in that order. The last 240-frame clamp in the export path is gone.
- **Captions to spec:** `tools/hyperframes/build-captions.mjs` + `caption-cues.mjs` chunk 8–12 words per cue, never across a sentence, punctuation attached, the script's spelling for numbers ("150-plus", not "one hundred and fifty-plus"); `initial-format-v1.captions.json` + `.ass` (69 cues). `add-animated-subs.py` now uses the same builder instead of its 5-word chunks.
- **Script v10:** S7's monthly prices carry a `[CONFIRM]` tag, so the publish-day check counts them; voice-over unchanged.
- **Video kit:** `public/assets/*.mjs` is now carried by the templates, and new videos get a `script-competitor2.json` seed: `templates:test` had been failing with HTTP 500 on `/api/scripts` and `/api/workflow`.
- **Spec:** §2 subtitle rules, §6 timings/animatic pattern, §0 index, reusable index, AGENTS.md.

## 0.45.0 · X-sheet keyframe beside the frame + sign-off fixes

- **Layout:** on `/frames` the 🎬 animation keyframe (X-sheet) panel now sits open in the left column under the frame image, so picture and keyframe read together; the right column keeps the spoken line and feedback.
- **Exposure clamp 240 → 900 frames** (client + `/api/animation`): a long hold such as the S5→S6 cell (284 f) was shown but silently cut to 240 on save.
- **Workflow checks:** `vo-audio` also counts the raw Kokoro MP3s in `public/video/assets/audio/` (the normalized `audio/vo/` mixes are git-ignored, so Fly.io always reported 0 / 8); `render` picks the latest render by modified time, not by name.
- **Spec:** §6 frames pattern notes the left-column X-sheet panel and the 900-frame exposure limit.

## 0.44.0 · Storyboard + X-sheet PDF export

- **Export PDF:** the `/frames` toolbar links `GET /api/frames.pdf?render=…`, producing a cover plus one 16:9 page per frame with the embedded frame image, scene, timecode, spoken/beat line and the full X-sheet keyframe (frame, exposure, layer, keyframe, action, tween, note).
- **Dependency-free:** `buildStoryboardPdf` reuses `xsheetData()` (generated + manual frames) and `serializePdfPages` with de-duplicated JPEG XObjects — a 40-frame draft is 41 pages, ~350 KB, 9 images.
- **Downloads** as `storyboard-<render>.pdf`; manual frames and edited keyframes are included.
- **Spec:** §3.1 endpoint, §6 frames pattern, §0 index and reusable index updated.

## 0.43.0 · Animation keyframes and OpenToonz X-sheet

- **Per-frame X-sheet:** every `/frames` row gets a collapsible **🎬 Animation keyframe · X-sheet** with DeepSeek-style columns: X-sheet frame, exposure, layer, keyframe, action/dialogue, tween and note. Defaults derive from the frame/scene; edits autosave through `GET/POST /api/animation`.
- **Exports:** **X-sheet CSV**, **OpenToonz handoff JSON** (rows + `vectorTween`), and a copyable OT brief. `GET /api/animation/xsheet?render=` returns merged generated + manual rows for an MCP/script.
- **OpenToonz mapping:** new [`OPENTOONZ_MCP.md`](OPENTOONZ_MCP.md) maps columns to OT columns/cells and vector tween types. **No OpenToonz app or MCP exists on this server**, so no `.tnz` is generated; the X-sheet is the handoff for the OT machine.
- **Spec:** §3.1 endpoints, §6 frames pattern, §0 index and reusable index updated.

## 0.42.0 · Pick shot-list images for added frames

- **Add frame → shot list:** the dialog now lists the S1–S8 reference stills (`/storyboard/refs/manifest.json`) plus any `image` in the previs manifest. Clicking one converts it to a 960×540 JPEG, previews it, and highlights the selection; insert behaves like a captured frame.
- **Unchanged fallbacks:** capture-at-time and upload remain; manual frames still merge into time order with edit/delete and feedback.
- **Spec:** §6 manual-frame pattern and the reusable index updated.

## 0.41.0 · Add frames between frames

- **`/frames` insert:** every card is followed by **＋ Add frame here** (including after the last). The dialog prefills the midpoint time, captures the render at that time via canvas (or accepts an uploaded still), and takes an optional beat note.
- **Storage:** `POST /api/frames` writes the JPEG to `DATA_DIR/frames/<render>/<id>.jpg` and metadata to `store.manualFrames`; `GET /api/frames?render=` lists with image URLs, `DELETE` removes frame + file, `GET /api/frame-image` streams the JPEG. JPEG only, ≤2.5 MB, image optional when editing.
- **Page:** manual frames merge into time order, count in the stats (`➕ N added`) and scene totals, carry feedback boxes, support edit (keep/replace image) and delete, and survive reload. `frames.json` stays generated.
- **Spec:** §3.1 endpoints, §6 frames pattern, §0 index and the reusable index updated; activity logs with 🖼️.

## 0.40.0 · Highlight feedback on every page

- **Select → annotate:** on any page, select ≥3 chars and press **💬 Feedback on this**; the composer stores the quote, nearest section, priority and note through `POST /api/page-feedback`. Saved open quotes re-highlight with the CSS Custom Highlight API.
- **Dock + collection:** a fixed 💬 dock lists the page's annotations, counts all open items across pages, and **📋 Collect prompt** copies/downloads one markdown brief grouped by page (`window.DuetFeedback.formatPrompt`). The bottom card now saves whole-page notes into the same collection.
- **`/feedback` hub:** filter by status/page, preview/copy/download the bulk prompt, mark done or won't-do, reopen, delete. Live stats for open/pages/done/total.
- **API/store:** `GET/POST/DELETE /api/page-feedback` with clamping (quote ≤600, note ≤2000, max 500), store migration `pageFeedback`, and 🗨️ activity entries. Menu entry after Changes.

## 0.39.0 · Sentences and shots on /frames

- **Sentence-level frames:** the draft storyboard is now one card per sentence (39 across 8 scenes) plus the end card. Sentence times are distributed across each scene's VO span; the static scene frame is reused, so the storyboard stays 9 images.
- **Shots from `/shotlist`:** each scene header shows the A-roll framing + direction, visual reference, feel/motion and B-roll, pulled from `public/data/shotlist.json` (`direction` + `broll`), which `/shotlist` and `extract-frames.mjs` now share. Frames carry the scene `shot` object too.
- **Page behavior:** `Scene starts only` = the first sentence of each scene; `prev`/`next` context follows sentences; the kind badge says `💬 Sentence`; legacy HyperFrames renders still use caption lines.
- **Compatibility:** the stage deck keeps embedding the same 9 scene/end frames via the new `first` flag.

## 0.38.1 · Menu defaults match the saved order

- **Plan & Script:** default order now ends `… Kanban → Menu manager → Canva`, matching the order saved on 2026-12-12 17:42.
- **Video & Review:** default order is now `Frames → Review → Player → Critic & EDL → Recommendations → AI Studio → Videos`.
- **`/menu` reset:** restores this order; the live saved order already matches. Spec §5 lists updated.

## 0.38.0 · Frames and animated subtitles in the stage deck

- **Frames:** every scene slide now embeds the real 960×540 frame from `public/video/frames/` (JPEG `DCTDecode` XObject), and the review slide shows the end card — 9 images per deck, placed with `serializePdfPages(pages,W,H,images)`.
- **Animated subtitles:** new treatment slide (5-word cues, amber word-by-word fill, fade/pop, lower third, 90 px side margins, 74 px bottom, title-safe) plus a full subtitle-script appendix: 5-word cues timed from each scene's VO span (`makeCues`). `tools/render/add-animated-subs.py` still produces frame-exact karaoke ASS.
- **Deck:** 24 pages, ~320 KB, dependency-free; still placed as `DATA_DIR/canva/source.pdf` for the Canva round-trip.
- **Spec:** §16 Canva pattern, §0 index and the reusable index updated.

## 0.37.1 · Short machine label

- **Footer + deck:** the Fly machine label is shortened to its last 6 characters (`machine 3KJH9Z`) so it fits the footer; the full value remains in the footer tooltip. The stage deck cover uses the same label.
- **Placed deck:** regenerated and re-placed on `/canva` at v0.37.1.

## 0.37.0 · Stage deck for Canva

- **`/canva` → 🪄 Create + place stage deck:** builds a 16-page 16:9 PDF from the live workspace — cover (current stage, app/deploy), where-we-are (stage/task progress, next task, workflow note), script at a glance, one slide per rendered scene (on-screen text, VO excerpt, direction, layout/time), review state, open kanban fixes, direction notes, and the Canva loop — then imports it as the source PDF.
- **Endpoints:** `GET /api/canva/stage-deck` previews/downloads without replacing the source; `POST` writes `DATA_DIR/canva/source.pdf` and records the file. `buildStageDeckPdf` uses the shared `serializePdfPages` writer.
- **Flow:** download the deck, art-direct it in Canva, export the PDF, and drop it back on `/canva`; the re-import keeps the direction notes and feeds the fixes.
- **Spec:** §3.1 API, §16 Canva pattern, §0 index and `spec/REUSABLE_PATTERNS.md` updated.

## 0.36.0 · Version and last deployment in the footer

- **Footer:** every page footer now ends with `App vX · deployed <time> · machine N` (local servers say “local server”), loaded from `GET /api/version`.
- **Honest deploy stamp:** `recordDeployment()` persists `{version, machine, host, at}` in the store and only rewrites it when the app version or `FLY_MACHINE_VERSION` changes, so Fly auto stop/start keeps the real deployment time. `/api/version` also returns `startedAt` and `fly`.
- **Reusable index:** new [`spec/REUSABLE_PATTERNS.md`](REUSABLE_PATTERNS.md) scans `/changes` (41 entries) and consolidates the parts to carry to the next video; linked from §0/§11, the spec README and AGENTS.
- **Changed-log gaps:** added the missing 0.32.0 (review images) and 0.33.0 (`/frames` storyboard) entries to `public/data/changes.json` and sorted the log newest-first.

## 0.35.0 · Favorites in the top menu

- **⭐ Frames:** favorited by default and starred in the Video & Review menu; the new **⭐ Favorites** group at the front of the top menu lists it.
- **Star toggles:** every menu item has a ☆/⭐ control that saves through `POST /api/menu {favorites}` without following the link. Favorites paint on load, persist across reloads and hide the group when empty.
- **Menu state:** `GET/POST /api/menu` now carries `{order, favorites}`; order-only saves from `/menu` keep favorites, keys are sanitized to word chars/`-`, de-duped and capped at 60.
- **Spec:** §5 nav, §16 menu pattern, §3.1 API and §0 index updated; default favorites migrate into existing stores.

## 0.34.0 · Canva direction board

- **`/canva`** (Plan & Script): drop or choose the PDF exported from Canva (≤12 MB), preview it inline, and write a global direction note plus one line of direction per script scene. Registered in `CLEAN_PAGES`, the nav and `critic.js`.
- **Import/export:** `POST /api/canva` stores the PDF at `DATA_DIR/canva/source.pdf` and its metadata (`name`, `size`, `notes`, `directions`) in the store; `GET /api/canva/file` returns the untouched source (`?download=1` for attachment) and `DELETE` removes it while keeping the notes. The direction exports through `GET /api/canva/direction.pdf`, built by a dependency-free PDF writer.
- **Save confidence:** direction saves use `SaveStatus.run` with a read-back check; the pill, panel and quota errors are shared with the rest of the workspace.
- **Spec:** §3.1 API table, §3 tree, §5 nav, §16 pattern and §0 index updated; §11 version bumped.

## 0.33.0 · /frames storyboard for the draft render

- **`/frames` now has data:** `extract-frames.mjs` supports draft renders. `node tools/hyperframes/extract-frames.mjs initial-format-v1` reads `renders/initial-format-v1.json` for per-scene durations, pulls labels and voice-over from the latest script, and writes one 960×540 JPEG per scene plus the end card (9 frames) into `public/video/frames/initial-format-v1/`, with `frames.json` and a rewritten `index.json`. Legacy `vN` HyperFrames renders still use `renders/skool-intro-<vN>.mp4` + `scenes.json` `subs`.
- **Page:** `/frames` loads the draft storyboard with 8 scene heads (full VO), per-frame and per-scene feedback, the sticky spoken-line player, lightbox and prompt export. Empty-state hint and prompt sources now name the draft pipeline (`initial-format-render.py` + `make-clean-assets.py`).
- **Spec:** §6 records the extraction contract and the commit-`public/video/frames/` rule; §0 feature index updated.

## 0.32.0 · Review notes can carry guide images

- **`/review`:** each note can hold up to four images, added with the 🖼️ Add image picker, by dropping files on the note form, or by pasting a screenshot into the note box. Images are downscaled in the browser (≤1280 px wide, JPEG walked to ≤320 KB, navy matte for transparency), saved with the note in the same per-version `localStorage` record, and allowed without text.
- **Viewing:** thumbnails in the note list and in Implemented Review History open a lightbox with ◀/▶, ←/→, Esc and ⬇ Save image. Pending thumbnails preview before saving and can be removed one by one.
- **Exports and limits:** copied/downloaded markdown lists each note's image names; images stay local to the browser. Quota errors now name the problem instead of silently dropping the save.
- **Spec:** §6 documents the attachment pattern (compression, storage, lightbox); §0 feature index updated.

## 0.31.0 · Review page plays the draft

- **`/review`:** the render selector and player now point at `initial-format-v1.mp4` (184 s). The page builds its 8-scene timeline from `initial-format-v1.json` plus the latest script, so labels, durations and the scrub bar match the draft; the old `local-ai-vs-api-v1.mp4` option is gone.
- **Render metadata:** `initial-format-v1.json` now stores objects (`scene`, `layout`, `audio_s`, `video_s`, `onscreen`) instead of arrays.
- **v9 audio:** S8 re-synthesised so the draft CTA says “free for students”; runtime 184 s. `/format` and `/videos` updated to 3:04.
- **Kanban:** /kanban shipped in 0.30.0 with the seeded todo list.

## 0.30.0 · CTA “free for students” + Kanban board

- **Script v9:** the CTA now says the membership is **free for students** (eligibility stays `[CONFIRM]`); S8 on-screen is `DELIVERY PILOT · FREE FOR STUDENTS`. `/format` S8 row and `/strategy` P1 updated.
- **`/kanban`:** three columns (Todo / Doing / Done) with drag-and-drop and ← → moves, add card, edit modal (title, note, column), delete, copy board (markdown), and counts. Saved through `GET/POST /api/kanban` on the Fly volume; a `kanban` activity entry records counts.
- **Seeded todo list:** 14 cards from this project — subtitles blocked (no libass), Azure SAS, face-cam takes, phone capture, S5 swap, strategy holds, Skool/eligibility confirms, publish-day re-verification, 15:25 decision, publish; done: spec adaptation, competitor 2, initial render, v8/v9.
- **Registered** in `CLEAN_PAGES`, ✍️ Plan & Script (after Research), and `critic.js`; activity emoji 🗂️.

## 0.29.0 · Format executed + initial draft render

- **Format locked:** A is marked Recommended and is the default preview; the per-scene map is A for S1/S3/S6, B for S5, C for S2/S4/S7/S8. `/format` embeds the render and links the MP4.
- **Initial render:** `public/video/renders/initial-format-v1.mp4` — 1920×1080, 30 fps, 183 s, Kokoro `bm_daniel` VO from script v8, A/B/C layouts, clean CSS/Pillow graphics for S2/S5/S7/S8, captions in the lower third. Built by `tools/render/initial-format-render.py` (audio in `public/video/assets/audio/S1..S8.mp3`, frames ignored).
- **Script v8:** render-support pass; S1 on-screen drops the outdated “NO WAITLIST” (waitlist is possible). Copy otherwise unchanged from v7.
- **Videos page:** shows the reference (Nate Herk, 22:49) and this initial render instead of the stale starter clips.

## 0.28.0 · /format suggests a format for this project

- **Suggested format:** three layouts — **A** face left + proof right (S1, S3, S6), **B** full screen + face circle (S5 and dense UI), **C** slide/card only (S2, S4, S7, S8). A per-scene table maps all 8 scenes to layout, visual motif and on-screen text.
- **Live previews:** 🅰️/🅱️/🅲 buttons switch the frame between the three layouts (the drawing/notes tools still work).
- **Rules updated:** stage chips now name this video's beats; captions are 8–12 words per beat; the spec block adds the ~3:23 runtime.

## 0.27.0 · Bell notifications: done/ack, notes, copy state

- **Done/ack:** the 🔔 panel's “Do next” item gets a checkbox — manual tasks post `task.done` to `/api/workflow`, live-check tasks are acknowledged only (the check still fails until fixed). Failing checks each get an Acknowledge checkbox. States persist in `dp-bell-done`.
- **Notes:** a per-stage note box saves to `dp-bell-notes` as you type.
- **📋 Copy notification state:** copies the stage, progress, next action, failing checks, acknowledgements, your note, the workflow note, page and timestamp. “Clear acknowledgements” resets the current stage.
- **Spec:** §12 records the pattern.

## 0.26.0 · Competitor-2 reference set v2

- **12 captions/use cases rewritten** from the feedback; 15 of 16 references default to ✅ Use, 15:25 (data sources) stays undecided until reviewed.
- **Derived images:** `public/shotlist/competitor2/v2/` — C2-01 swaps the UI profile “Nate” → “Rifat”; C2-02 is a zoomed usage card with **$250** weekly credit; C2-08 is a new data-source graph; C2-10 is a colourful “skill is a playbook” slide with new words; C2-13 adds example rules. All generated deterministically with Pillow (`tools/reference/make-competitor2-v2.py`), so text is exact.
- **Rights:** every video-derived frame is marked `sourceType: video-frame*` and “ref only — never in the final video”; v2 graphics are `generated-graphic` and cleared. Shown as badges and in Copy notes.
- **Cost:** the manifest and page record fal draft/select pricing and note that v2 spent $0 (fal key 401; deterministic graphics). Manifest fields: `version`, `rights`, `cost`, `useCase`, `sourceType`, `original`.
- **Spec:** §6 rights rule + cost note; SKILL adds a references/rights step.

## 0.25.0 · Reference checkbox + editable text and use case

- **Checkbox:** the Use / Don’t-use button is now a native **☑ Use** checkbox on every reference card and in the modal; the summary (`N use · N don’t use · N undecided`) and filter follow it.
- **✏️ Edit:** a new Edit button (and the card itself) opens the modal focused on **Text on this reference**; a **Use case** field sits under it. Both save per reference in `dp-shotlist-ref-edits`, update the card live, and are used everywhere the caption is shown.
- **Copy:** Copy reference prints the edited caption, Use state, image and use case; Copy reference notes prefixes each note with the Use state and appends the use case.

## 0.24.0 · Use / don’t-use toggle on reference shots

- **Gallery:** every competitor reference card has a toggle (✅ Use → 🚫 Don’t use → ✅ Use). State lives in `dp-shotlist-ref-use` (browser), the card is colour-coded, and a “use · don’t use · undecided” summary sits above the grid.
- **Filter:** All references / ✅ Use / 🚫 Don’t use / • Undecided, with an empty-state message.
- **Modal:** the same toggle sits beside Copy reference and Open image; Copy reference prints the current Use state, and Copy reference notes prefixes each note with it.

## 0.23.1 · Copy buttons in the shot list

- **Shot modal:** **📋 Copy shot** copies scene, shot key, framing, direction, status/takes, timecoded lines and the note.
- **Reference modal:** **📋 Copy reference** copies time, chapter, image path/URL and the note.
- **Gallery:** **📋 Copy reference notes** copies every reference note that exists (and says when there are none). All three report the copied state inline.

## 0.23.0 · Shot list modals with notes

- **Shot rows:** clicking a shot (not its controls) opens a modal with the scene, shot kind, framing, description, timecoded lines, status/takes, and a note box. The note mirrors the row's textarea and saves through `/api/shotlist` (same shared state).
- **Reference frames:** clicking a competitor screenshot opens a modal with the image, time, chapter and a note box; notes persist per shot in `localStorage` (`dp-shotlist-ref-notes`) and the card shows a 📝 marker afterward.
- Esc or the backdrop closes; body scroll locks.
- Honest UI: “Saved locally” for reference notes (browser-only), “✅ Saved” for shoot notes (server).

## 0.22.0 · Script v7 from the storyboard notes

- **v7 saved** (`v7 (storyboard feedback: waitlist, Delivery Pilot, repo data)`): 8 scenes, 574 words, ~3:23 at 170 wpm. Available bots (S1); Claude Duet named in the thesis (S2); second-brain/GitHub data sources (S3); **waitlist possible + billing country** replaces “no waitlist” (S4); three jobs now use the Delivery Pilot Skool repo, proactive invitations/fast replies and inbox triage (S6); value caveat for people who build their own harness (S7); CTA names **Delivery Pilot** (S8).
- **Research reconciled:** the sourcing callout no longer reports a conflict — it now matches v7 (waitlist possible, billing country, UK/CH/EEA caveat still to verify). Critic gap changed to “verify countries, billing regions and Team toggle”.
- **Downstream:** previs manifest regenerated; `/okr` O1.KR1 points at v7; `/strategy` P1 retitled “Lock the final script (v7)” with the brief regenerated on local and Fly.

## 0.21.0 · Storyboard scene modal

- **Modal:** clicking a storyboard card opens a dialog with the AI reference at full size, id/time/path/framing, voiceover, on-screen text, shot, 🔒 Listen, “open image”, and a note box that stays in sync with the card’s note. Prev/next + ArrowLeft/Right, Esc/backdrop to close, body scroll locked.
- **Prompts:** `public/storyboard/refs/prompts.json` now holds curated, text-free prompts per scene; `tools/fal/reference-images.mjs` reads them as overrides. The fal key currently answers 401, so the images were not regenerated; the pipeline is ready for a valid key or the local `mflux-generate-flux2 --lora-style storyboard` path.
- **Ops:** the Cloudflare quick tunnel had dropped (503 from Fly). Restarted it, set the new `KOKORO_BASE` secret (`https://movers-dominant-freebsd-derek.trycloudflare.com`) and verified hosted speak: 200, 26 KB.

## 0.20.2 · Research after Changes in the Plan menu

- **Menu order:** 🔎 Research now sits immediately after 🔀 Changes in ✍️ Plan & Script (default in `nav.js` and in the saved order on local and Fly). Verified live: About → OKRs → Strategy → Inspiration → Script → Screenplay → Design → Shotlist → Competitor → Changes → Research → Menu manager.
- **Spec:** §5 menu list updated to match.

## 0.20.1 · Research: you are on the waitlist

- **`/research`:** adds a personal status card — “on the Claude Duet waitlist, noted 2026-12-11, no access yet” — and repeats it under “Who can use it”. The sourcing callout stays: the waitlist/invitation wording and the UK/CH/EEA block still need reconciling with script v6 on publish day.

## 0.20.0 · Research page under Plan & Script

- **`/research`:** the Claude Duet research note — what the app is, eligibility (Pro/Max/Ultra/Team, Team owner toggle, free excluded), the UK/Switzerland/EEA billing block, the four setup steps, approval cards and Settings → Rules, and the shared 5-hour/weekly limits with background work counting.
- **Sourcing guard:** a prominent callout flags that this note says *waitlist/invitation* and *UK/CH/EEA unavailable*, while script v6 and `/strategy` say *no waitlist, 150+ countries, some EU + CH/NO/IS waiting*. Reconcile on publish day; keep `[CONFIRM]`.
- **Registered** in `CLEAN_PAGES`, the ✍️ Plan & Script menu and `critic.js` (In Review, with the conflict as a gap). The workflow's Script stage now includes “Reconcile /research claims with the verified script”.

## 0.19.1 · Shot list survives the current scenes.json

- **Fix:** `/shotlist` crashed at `s.audioDur.toFixed` because `public/video/scenes.json` carries `duration` but no `audioDur`/`label`. The renderer now defaults missing timings to 0, shows “—” for a missing voice duration, falls back to `s.id` for the scene label, and guards the CSV export. Verified: 5 scene rows + 16 reference figures, zero exceptions.

## 0.19.0 · Competitor 2: the 23-minute walkthrough, reverse-engineered

- **Reference added:** “Master 97% of Claude Duet in Under 23 Minutes” (Nate Herk, 22:49, 8 chapters) as `competitor2`. `/competitor` now has a second section with its chapter beats, “our angle” (coverage checklist → our 3 minutes) and the screenshot set. Its claims stay `[CONFIRM]`.
- **Video scan:** downloaded, sampled every 5 s (274 frames), OCR-scanned to find screens, selected 16 diverse frames across chapters, cropped to the 1044×592 content pane, saved to `public/shotlist/competitor2/` with a manifest (`public/data/competitor2-shots.json`: time, chapter, caption, Azure URL).
- **Shot list:** `/shotlist#competitor2` renders the gallery with time/chapter captions and local/Azure status.
- **Azure:** `tools/azure/upload-competitor-shots.mjs` uploads the set from `AZURE_SAS_URL` and fills the manifest URLs. The current CLI default subscription is disabled (read-only) and the enabled ones are in another tenant, so the upload waits for a SAS token; local images are served meanwhile.
- **Docs:** MASTER_SPEC §6 adds the reverse-engineering pattern; SKILL lists both references.

## 0.18.0 · Storyboard reference drafts + Kokoro on every card

- **Reference images:** new `tools/fal/reference-images.mjs` generates one draft per scene from the previs manifest into `public/storyboard/refs/` (plus a manifest of model, steps, seed, prompt). All 8 generated on **fal-ai/flux/schnell** as the cheap draft; S1, S2 and S8 were re-run on **flux/dev** as selects. `FAL_KEY` comes from the environment only.
- **Storyboard:** cards now show the AI reference instead of the missing source-video frames; each card has 🔊 Listen, plus Listen to all / Stop; the scene-note textarea now reads the right key (`notes.scenes`); the three stale "reference frames" sections and their 404s are gone.
- **Model escalation (documented):** start on the cheapest model that expresses the idea; step up only when the scene, wording and composition stop changing. Iteration is the cost, not the final image; better inputs produce better references. Text artifacts in drafts are expected because words belong in the layout layer.
- **Spec:** MASTER_SPEC §6 adds the reference/model-escalation pattern and §17 adds storyboard listening; SETUP §5 documents the fal commands; SKILL step 5 and the workflow's storyboard stage now include reference drafts.

## 0.17.0 · Script v6 from the screenplay notes

- **v6 saved** (`v6 (screenplay feedback: proactive AI, Skool CTA)`), 8 scenes, 522 words, ~3:04 at 170 wpm. Applied all seven scene notes: install the bots + "welcome, Claude" (S1); reactive → proactive AI (S3); 150+ countries "spreading fast", details teased (S4); inbox "more active" and tools with AI brains (S5); volume, important threads, AI takes the admin (S6); cost rises with use cases, value is the question (S7); Skool membership + value-recognition mentor CTA and live/online courses (S8).
- **CTA changed** from the free-tier comparison to the Skool community. `[CONFIRM]` kept on the Skool URL, membership and mentor details; `[PROOF]` screens unchanged.
- **Downstream:** previs manifest regenerated, `/okr` O1.KR1 points at v6, `/strategy` P1 retitled "Lock the final script (v6)" with the brief regenerated on local and Fly.

## 0.16.0 · Kokoro network debugger

- **Bottom panel (`public/assets/kokoro.js`):** 🌐 Kokoro network opens on the first listen click and logs the whole path — `POST /api/kokoro/speak` (voice, speed, chars, truncated text), the workspace→`KOKORO_BASE` hop, `200 · 30 KB · 989 ms`, cache hits (no request), playing/finished, autoplay blocks and errors. Each row expands to JSON; **📋 Copy log** exports the trace. Header: requests · bytes · cache · errors · base.
- **Readiness calls** (`GET /api/prereq-status`) are logged too, including the resolved base (local `:8880` or the tunnel URL).
- **Autoplay** is reported as a playback note ("click 🔊 again"), not a network error.
- **Spec:** §17 documents the panel as a reusable pattern.

## 0.15.0 · Spec reconciled with the 0.2.0–0.14.0 workspace

- **`MASTER_SPEC.md`:** feature index, API table (`/api/menu`, `/api/strategy`, `/api/okr`, Kokoro start/restart/ext-test), env note for the tunnel, and the Plan & Script menu now list the new pages. New **§16 Planning, feedback and menu pages** (about alias, shared feedback box, changes log, menu order, strategy go-ahead, OKR deletes, completion percentages) and **§17 Kokoro listening, diagnostics and the Mac tunnel** (helper, buttons, scan/fix, tunnel, extension mechanics).
- **Skill kit:** `SKILL.md` adds the strategy go-ahead input, the listen-before-shoot step, screenplay notes and the new status rows; `SETUP.md` §4 documents the tunnel; `spec/README.md` says which seeds are per-video (`defaultStrategy()`, OKR arrays, `changes.json`) and how to refresh `tokens.json` review words.
- **Workflow:** the script stage now includes “Approve the pre-production go-ahead on /strategy”; the listen task points at the 🔊 buttons; `afterEveryChange` asks to reconcile §16–§17.
- **Tokens:** review regexes add Duet, Grok bot, ChatGPT Dots, build → fix → adapt, pre-production and 3-minute, so the next `new-video` flags them.
- **Templates fixed for reuse:** `templates.mjs` now fills `{{SOURCE_URL}}` (`--source`) and protects the skill path with `{{SKILL_DIR}}`, so the app-name token no longer turns `spec/skills/claude-duet-video` into `<new-app>-video`. `npm run templates:test` scaffolds, boots and validates a temp repo successfully (71 review lines listed in its TODO).
- **Reuse caveat:** pages and APIs travel via `templates/workspace/`, but strategy/OKR seeds and the change log are data to replace per video.

## 0.14.0 · Kokoro tunnel to the Mac (hosted site works)

- **`tools/kokoro/tunnel.sh`:** starts a Cloudflare quick tunnel to `127.0.0.1:8880`, extracts the `https://…trycloudflare.com` URL, and with `--fly` runs `fly secrets set KOKORO_BASE=<url> -a claude-duet` (the app restarts). `--test` curls `/health` through the tunnel first. The URL is written to the git-ignored `.kokoro-tunnel`.
- **Hosted app reached Kokoro:** confirmed `kokoro healthy on https://…trycloudflare.com`, 67 voices, `/api/kokoro/speak` → 36 KB MP3, extension test → 88 KB in ~2.1 s.
- **Page/docs:** `/kokoro` gains a "🌍 Tunnel to this Mac" card with the command, the live `KOKORO_BASE`, URL rotation, keep-it-open and exposure notes; `npm run kokoro:tunnel` (plus `kokoro:start` / `kokoro:stop`) added. `cloudflared` install hint included.
- **Caveat:** the quick-tunnel URL changes every run; re-run `--fly` after restarting it. Docker/container checks on Fly stay ❌ by design; the tunnel only exposes the API.

## 0.13.0 · Kokoro scan → find → test → fix, and the extension explained

- **`/kokoro` diagnostic panel:** 🩺 Scan (names the first failing stage and its exact command), 🔧 Fix (starts the container with `docker start`, or `tools/kokoro/start.sh` when Docker is off), ♻️ Restart, 🔊 Test voice, 🧩 Test extension call, with a timestamped log.
- **New local-only APIs:** `POST /api/kokoro/start`, `POST /api/kokoro/restart` (both 501 on Fly) and `POST /api/kokoro/ext-test`, which sends the exact `{model, input, voice, response_format}` request the Chrome extension sends and returns status, bytes and ms.
- **Hosted vs local:** the page and `kokoro.js` now say plainly that Fly cannot reach `localhost:8880`; use `http://localhost:8080` or the right-click extension. Errors include that hint instead of a bare "unreachable".
- **Extension documented:** what it does (thin client POSTing to `/v1/audio/speech`), host permission for `http://localhost:8880/*`, reload steps, page restrictions, first-run model load, port changes, and why it still works on the hosted site.
- **Docs:** `SETUP.md` §4 adds the two listening paths and the diagnostic buttons; stale sample copy replaced.

## 0.12.0 · Scene feedback in the screenplay view + Kokoro listen buttons

- **`/script?view=play`:** every scene now has its own feedback textarea. Notes are keyed by scene id, saved in the same `dp-script-notes-v2` store as the editor, shared both ways, flagged with ✓ note, and logged to the activity feed. The view adds **📋 Copy feedback**, **🗑 Clear notes**, and counts scene notes.
- **Kokoro:** new `public/assets/kokoro.js` (loaded by `nav.js`) wraps `/api/kokoro/speak` with a blob cache, stop, queueing and a `kokoro-state` event. The screenplay view gets **🔊 Listen** per scene plus Listen all / Stop; the editor gets 🔊 per scene, voice (bm_daniel, af_heart, am_michael, bf_emma) and speed (0.9/1/1.1) selectors, Listen all / Stop, and a live Kokoro readiness pill. Offline fails soft with the start hint.
- **Fixed:** the current-page 📍 marker no longer washes out menu links (kept from 0.7.0).

## 0.11.0 · Verified prices applied; strategy go-ahead recorded

- **Strategy:** the brief's go-ahead is stored (4/10 approved: script lock, verified numbers, scene boards, VO). Items 3–5 are on hold; 8–10 remain proposed. P2 now records the verified figures; P8 uses the corrected $20 Dots price; the brief was regenerated and saved on local and Fly.
- **Script v5:** Duet $20, Grok bot $30 (≈$200 realistic), **ChatGPT Dots $20** — so Duet and Dots tie on price, and Duet wins by living inside Claude. Country line now says 150+ and "not worldwide yet, but spreading fast". v4 was the first price correction; v5 fixes the tie wording. Runtime ~3:15 at 170 wpm.
- **Markers:** price `[CONFIRM]` resolved from /strategy; the EU list stays `[CONFIRM]`; `[PROOF]` screenshots stay. No invented numbers.
- **Downstream:** previs manifest regenerated; `/okr` O1.KR1/KR2 point at v5 and the verified figures.

## 0.10.0 · Pre-production strategy page

- **`/strategy`** under ✍️ Plan & Script: 10 strategic changes to settle before production (script lock, number verification, [PROOF] captures, face-cam takes, phone walkthrough, boards, VO, comparison graphics, end card, QA gate). Each item has an editable change/why/note, **✅ Go ahead**, **⏸ Hold**, delete and add.
- **Go-ahead:** per-item approval, **✅ Approve all**, live `N / M approved` progress. Everything auto-saves to `GET/POST /api/strategy` (validated, stored on the Fly volume) and logs a ✳️ strategy activity entry with the note.
- **Copyable, editable brief:** a 360 px textarea with **📋 Copy brief**, **💾 Save edited brief** and **↺ Regenerate from the list**; edits persist, and copying takes exactly what is in the box.
- **Registered** in `CLEAN_PAGES`, the Plan & Script menu, `critic.js`, and the activity emoji map.

## 0.9.0 · Script v3: the core message (build, fix, adapt)

- **Script v3 saved** as `v3 (core message: build, fix, adapt)` and synced to Fly. 8 scenes, 531 words, about 3:07 at 170 wpm. It answers the /inspiration feedback: rapid AI raises skill expectations, so the sustainable move is to self-learn — build with AI, break it, fix it, adapt.
- **Tone:** light, self-deprecating comedy in the narrator's own habits ("my inbox has never been more afraid"), never aimed at other people. The reference video stays structure-only.
- **Markers:** `[CONFIRM]` kept on prices, plan names, country counts and dates; `[PROOF]` kept on app screenshots, all blurred. Nothing invented.
- **Downstream:** previs prompts/feelings for S2 and S8 now describe the expectations chart and the build → fix → adapt loop; `/okr` O1.KR1 points at v3; critic registry updated.

## 0.8.0 · OKRs simplified for the 3-minute delivery; delete any line to feedback

- **`/okr` rewritten:** one outcome (a simple 3-minute Claude Duet explainer) and three delivery objectives (script locked, record/cut, publish + loop) with measurable targets. The old Delivery Pilot content is gone.
- **Delete any line:** every understood line, open question and key result has a 🗑 button. Deletion hides the line, saves it server-side (`GET/POST /api/okr`), logs `/okr: deleted line — …` to `/api/activity`, shows it in the page's "Deleted lines, sent to feedback" section, and offers ↩ Undo (15 s) plus ♻️ Restore all.
- **Feedback export** now includes the deleted lines; notes on deleted key results are excluded.

## 0.7.1 · Copy the saved menu order

- **`/menu`:** new **📋 Copy order** button. It copies a paste-ready block: the saved `{ group: [keys] }` JSON plus a readable `Group: item → item` list and the save timestamp. The status line reports "Copied N items across M groups".
- **Always current:** if a reorder is still in its debounce window, Copy order saves first; reset updates the cached order so the copy never goes stale.

## 0.7.0 · Menu percentages and automatic order logging

- **Automatic saving:** on `/menu`, ⬆️ / ⬇️ / "Move to" now save after a ~450 ms debounce (💾 Save now still forces it). Each save posts a human note, e.g. "moved 🔀 Changes up in ✍️ Plan & Script".
- **Feedback trail:** `/api/menu` accepts `note` and writes an activity entry (`action: menu`, 🧭) with the moved item and group counts, so every order change shows up in the feedback/activity feed on `/changes` without extra steps.
- **Completion percentages:** `critic.js` exposes `window.DUET_CRITIC_PAGES` and fires `duet-critic-ready`; `nav.js` puts each page's score (and each group's average) as a % pill on the menu, and `/menu` shows per-item and per-group percentages.
- **Nav marker fix:** the 📍 current-page marker no longer rewrites link text, so the % pills survive.

## 0.6.0 · Menu manager under Plan & Script

- **`/menu`:** lists every menu group and item with ⬆️ / ⬇️ and "Move to" controls, **💾 Save order**, **↺ Reset to default**, and a live status line. Its own feedback card is injected like every other page.
- **`GET/POST /api/menu`:** stores `{ order: { group: [keys] } }` in the workspace data store (validated and clamped), logs a `menu` activity entry, and survives deploys via the Fly volume.
- **`nav.js`:** exposes the default groups as `window.DUET_NAV`, applies the saved order on every page, and exposes `window.applyDuetMenuOrder` so the manager updates the nav without a reload.
- **Registered** in `CLEAN_PAGES`, the ✍️ Plan & Script menu and `critic.js`.

## 0.5.1 · Emojis in the core text

- **`/changes`:** each log item carries an emoji (🏠 📝 ⚙️ 🔗 🎯 🎬 ✍️ 📦 ☁️ …), the lead names the three sections, the how-to steps are emoji-numbered, script versions show 🚀 latest / ✍️ history, and activity rows get 💾 save, 🔄 workflow, 📝 feedback, ✏️ edit.
- **`public/data/changes.json`:** the curated entries were rewritten with per-item emojis, including this release.

## 0.5.0 · /about link and a feedback box on every page

- **`/about`:** the About page is served at `/about` (same content as `/`), and the ✍️ Plan & Script menu's 🏠 About item points there.
- **Feedback everywhere:** new `public/assets/feedback.js`, loaded by `nav.js`, adds a "📝 Feedback on this page" card with a text box, **📋 Copy feedback**, **💾 Save to activity** and **🗑 Clear** to every page, including `/changes`. Drafts persist per path in localStorage; saving writes to `/api/activity`.
- **Nav:** the external link now says "Source video ↗" instead of "Skool ↗".

## 0.4.0 · Changes page under Plan & Script

- **`/changes`:** new page in the ✍️ Plan & Script menu. It renders the curated log (`public/data/changes.json`), the saved script versions (`/api/scripts?doc=ours`) and the activity feed (`/api/activity`), plus the steps for logging a change.
- **Registered** in `CLEAN_PAGES`, `public/assets/nav.js` and `public/assets/critic.js`; the workflow's after-every-change list now says to add the change there.
- **Starter:** `spec/templates/starter/public/data/changes.json` so new repos start with a valid (placeholder) log.

## 0.3.0 · Simple 3-minute script (v2) and the competitor reference

- **Competitor:** `/competitor` now shows the reference video (`youtu.be/7chPHR49EA0?si=d5EiO-Jzcpx-PBWy`) with its 15 beats as notes, a "Simple 3-minute explainer" angle card, and the deltas against it. `example/script-competitor.json` gained `links` and `ourAngle`; `public/data/reference-script.json` holds the real title, URL and beats instead of placeholders.
- **Script v2:** 8 scenes, 485 words (~3:00 at 160 wpm): hook → what it is → what changed → one short demo → three jobs → fast comparison → verdict + usage warning → CTA. Saved through the API as `v2 (simple 3-minute explainer)`, so local and Fly.io share it. The seed `example/script-ours.json` is now v2; v1 stays in the store for history.
- **Docs:** `SKILL.md` scene guidance now allows 6–13 scenes; region is `fra` everywhere.

## 0.2.0 · Workspace scaffolded from the kit; /script live

- **Live workspace:** scaffolded `server.mjs`, `public/` (26 pages), `tools/`, `package.json`, `Dockerfile` and `fly.toml` from the adapted kit; `public/previs/manifest.json` keeps the 13-scene previs manifest.
- **Seed:** `/script` serves the 13-scene Claude Duet script (`spec/skills/claude-duet-video/example/script-ours.json`); `/api/scripts?doc=ours` returns it as `v1 (seed)`.
- **Docs:** `AGENTS.md` and `README.md` describe this video, not the source repo's story; `spec/workflow.json` tasks are the Claude Duet release breakdown.
- **Templates:** recaptured with `npm run templates:update`; `npm run check` passes.

## 1.6.0 · Adapted to the Claude Duet repo

- **Cloned kit:** `spec/` copied from `rifaterdemsahin/local-ai-versus-apo` and adapted to this repo.
- **Skill renamed:** `skills/skool-intro-video` → `skills/claude-duet-video`, with `SKILL.md` and `SETUP.md` rewritten for a release-breakdown explainer (verify docs, capture the app, compare, publish to YouTube). Every reference in the kit updated.
- **Seed script:** `example/script-ours.json` replaced with the 13-scene Claude Duet script derived from the source transcript (`youtu.be/7chPHR49EA0`), including the demo, three prompts, price/setup/ranking comparison, verdict and five quickfire tips.
- **Reference beat sheet:** `example/script-competitor.json` is now the structure-only beat sheet of the source video, with every number marked for re-verification.
- **Previs:** `src/previs.py` prompts and feelings rewritten for S1–S13.
- **Workflow and tokens:** `spec/workflow.json` stages describe the release breakdown (sourced claims, phone/desktop captures, price re-verification, YouTube publish); `templates/tokens.json` carries `claude-duet`, `Claude Duet` and the source URL.
- **Docs:** `spec/README.md` and `spec/MASTER_SPEC.md` no longer describe the Delivery Pilot workspace.

## 1.5.0 · Templates in spec/: new video in one command, captured from the latest workflow

- **`spec/templates/`:** `templates.mjs` with `update` (capture the workspace as tokenized templates), `check` (drift guard, now part of `npm run check`), `new` (scaffold and validate a new video repo) and `test` (scaffold in a temp dir and validate). It also has `tokens.json`, a generated `workspace/` and `manifest.json`, and `starter/` (generic home page, `_blank.html` new-page template, generic workflow).
- **`npm run new-video -- <dir> --title "…"`:** fills tokens, writes starter data with tracked `[CONFIRM]`/`[PROOF]` gaps, gives the repo its own token map and templates, then validates by booting the server and requesting every page and API. It writes `TODO-new-video.md` listing story-specific lines to rewrite, plus the ship commands.
- **Spec reconciled:** §0 feature index, §3.1 API reference, §3.2 environment variables, a full §5 navigation, the ☁️ sync step in §9, the seed-normalisation and raw-push rules in §13, and a "reconcile, don't just append" rule in §11. New §15. `spec/workflow.json` after-every-change now includes `templates:update`.

## 1.4.0 · Local ↔ Fly.io sync: both show the latest version

- **Sync:** a local server pulls the shared copy on Fly.io when scripts are read and pushes to it on every save. Merge is by version id, newest edit wins, and seeds are de-duplicated. New `POST /api/sync`. `GET` and `POST /api/scripts` return `sync` status. `SYNC_URL` configures it (off on Fly).
- **UI:** a ☁️ sync step in the save panel, ☁️ / ⚠️ in the pill, sync state on load, and "🔄 Newer version available · click to load" while `/inspiration` is open.
- **Spec:** new §13.

## 1.3.0 · Workflow tracker, 🔔 bell on every page, reminders

- **`/workflow` → 📍 Where we are now:** an animated stage stepper from `spec/workflow.json`, the current stage with live-checked (🔄) and manual tasks, 👉 Do next, 🧭 Direction, an autosaved "what's happening now" note, desktop reminders, an ✅ After every change list (including AGENTS.md) and recent activity.
- **🔔 Bell (`public/assets/bell.js`):** in the top bar of every page. It shows a badge of open tasks (red when a live check fails), a panel with where we are and what to do next, a once-per-session toast, and optional desktop reminders every 15/30/60 min.
- **API:** `GET/POST /api/workflow`. Live checks: `script-gaps`, `script-named`, `kokoro`, `vo-audio`, `render`. `prereqStatus()` is now shared.
- **Spec:** new §12. §10 Definition of done now includes updating AGENTS.md and the workflow. **AGENTS.md:** new "Keep the workflow current" rules.

## 1.2.0 · Autosave on /inspiration

- **⚡ Autosave:** saves 3 s after you stop typing into one rolling `vN (autosave)` version, which is updated in place and checked by reading it back. The pill animates ⟳ Autosaving… → ✅ Autosaved · verified. It retries every 10 s on failure and flushes when the tab is hidden or closed. There's a toggle, on by default.
- **💾 Save / ⌘S** now promotes the rolling autosave to a named version instead of duplicating it.
- **API:** `POST /api/scripts` accepts `autosave` and `replaceId` (rolling-version rule) and records `updatedAt`.
- **Spec:** §9 extended with the autosave pattern.

## 1.1.0 · Kokoro guide & alerts, live prerequisite checks, animated save confirmation

- **`/kokoro` (new, under Prerequisites):** how to use Kokoro and the “Send to Kokoro TTS” Chrome extension. Live readiness stages (server → Docker → container → API → voices), a “👉 What to do next” reminder, auto-check, browser notifications when a stage goes down or comes back, reminders while not ready, an alert log, a voiceover workflow checklist and a try-it TTS box. Spec §8.
- **`/prerequisites`:** Docker and Kokoro status cards with ✅ / ❌ on load, a note that both must be ready for the extension, and links to `/kokoro`.
- **API:** `GET /api/prereq-status` (Docker, Kokoro container found by name or image, health, voices), `POST /api/kokoro/speak` (TTS proxy). `POST /api/scripts` now returns `storage` `{ where, host, bytes }` and `total`.
- **Save confidence (`public/assets/save-status.js`):** animated send → accept → write → read-back verify → ✅ panel, an unsaved/saved pill, ⌘S, and an unsaved-changes guard. Wired into `/inspiration`. Spec §9.
- **Spec:** added §8 Local services, §9 Save confidence UX, §10 Definition of done, §11 Spec iteration protocol. README.md and AGENTS.md added.

## 3.27.0 · Render v4 with real web captures & updated EDL gaps

- **Real Captures in Render v4 (`skool-intro-v4.mp4`):** Captured and integrated live screenshots of `github.com/rifaterdemsahin` (S2), `skool.com/delivery-pilot-8938` (S2), Skool Roadmap (S5), `gateway.deliverypilot.net` (S6), and community photography (`S10-community.jpg` in S7 & S9).
- **Updated `/player`, `/review`, and `/critic`:** Pointed default player and review to `skool-intro-v4.mp4`, updated resolved capture gaps on `/critic`, and bumped EDL next-version target to `v3.28.0 (Render v5)`.

## 3.26.0 · Critic & EDL page, red gap indicators & HyperFrames v3 render

- **Critic & EDL (`/critic`):** Added a 3-stage (Pre-Prod, Prod, Post-Prod) Edit Decision List & Critic page highlighting all Voiceover, Face-Cam A-Roll, and Screen-Capture gaps in red.
- **Red Gaps on `/review`:** Highlighted missing Voiceover & A-Roll gaps visually in red on the `/review` expected panel.
- **HyperFrames v3 (`skool-intro-v3.mp4`):** Word-by-word white/red karaoke subtitles with drop shadows, emojis across scenes, voice-timed components, 5 enterprise company logos + 600+ GitHub repos card in S2, `UNKNOWN > KNOWN` math notation + Autocratic vs Pilots + Self-Learning in S3, and `Note:` + Dramatic Change footage card in S11.

## 3.25.0 · HyperFrames v2 render, animated subtitles & 28-point review feedback

- **Animated subtitles:** Replaced the static bottom caption box with timed, animated subtitles across all 11 scenes.
- **Motion graphics & lower-thirds:** Added concept lower-thirds (`Delivery Pilot`, `Ikigai`, `Forward Deployed Engineer`, Rifat + LinkedIn) and scene-specific animated graphics (4-step hook, Build→Fix→Adapt, AI J-curve, `UNKNOWN → KNOWN`, Gattaca freedom/pilots, Employee vs 1-Person Company, Ikigai Venn, Secure/Adapt/Train + Skool Classroom, Udemy/LinkedIn/HUD/`gateway.deliverypilot.net`, Onsite/Sunday `REC`, and CTA).
- **Render v2:** Rendered `public/video/renders/skool-intro-v2.mp4` and wired it into `/player` and `/review`.
- **Reusable `spec/` & grouped menu:** Moved `docs/` and `skills/` into `spec/` and grouped top navigation into 4 logical dropdowns.

## 3.24.0 · Delivery Pilots meaning, HyperFrames player, Workflow & Sanity

- **Script v14:** S3 now explains why we call them **Delivery Pilots**—as AI takes over continuous integration and routine admin, humans focus on delivering value, bringing resources across vast distances to create abundance. Also includes S1 Skool hook, S2 classroom/skills-gap visual, S5, S6, S7 (`$10,000/month`), and S11 feedback.
- **Previs Kokoro autoplay:** Added Kokoro VO MP3 assets (`S1`–`S11`) and auto-play on `/previs`.
- **HyperFrames + `/player`:** Added `public/video/` HyperFrames composition, `/player` interactive player, and `skool-intro-v1.mp4` render.
- **New pages:** `/workflow` (UML diagrams), `/sanity` (automated asset & pacing check + editorial review), and updated `/prerequisites` (Kokoro + Docker, DeepInfra, local `mflux`).

## 3.23.0 · Tools page and Kokoro set-up

- **Tools page** (menu: 🧰 Tools) explains where everything is installed, how to start and stop Docker and Kokoro, how to test, and troubleshooting.
- **Kokoro text-to-speech** runs in Docker on port 8880, with the model, images and VM disk on the Samsung drive. Scripts in `tools/kokoro/`: `start.sh`, `stop.sh`, `test.sh`, `env.sh`.
- **Docker** runs through Colima. Docker Desktop was not installed, because it needs an admin password.

## 3.22.0 · PDF storyboard sheets

- **⬇ PDF: this frame** prints the frame you are on (for example `/previs#S5`) as one landscape page. **⬇ PDF: all frames** prints one page per frame.
- Each page has four sections: 1 picture, 2 script (voice-over and on-screen text), 3 look and feel (feeling, sound, motion, visual), 4 feedback (your scene notes and general notes).
- The PDF is made by the browser print dialog. Choose **Save as PDF** as the destination.

## 3.21.0 · Music as inspiration only

- **Music card** no longer has a player. It shows each frame's mood, and links to free libraries to browse for inspiration: YouTube Audio Library, Incompetech, Pixabay, Mixkit, Free Music Archive, Freesound. Nothing is played, downloaded or stored.

## 3.20.0 · Notes beside the frame in full screen

- **Full screen** now shows a tall notes column on the left: scene notes, general notes, and **Copy all feedback**. Notes stay in sync with the notes below the player.

## 3.19.0 · Vision line, version in top menu

- **Script v13:** S3 vision adds that humans advance and reach abundance while AI and robotics take on the admin, and that people become more creative and focus on delivering value.
- **Top menu:** two version pills next to the logo, **Script v…** (latest saved script) and **App v…** (deployed app). They use the accent colour so they stand out.

## 3.18.0 · Shareable previs frames, copy animation, script v12

- **Previs URL:** the address changes to the frame you are on (for example `/previs#S8`). Open it to land on that frame. **🔗 Copy link to this frame** copies it.
- **Copy animation:** the copy buttons flash "✓ Copied!" for a moment.
- **Script v12:** feedback from the previs page applied. S8 "the more pilots there are, the less authoritarian the system becomes" (check the wording). S9 records and shares onsite meetings. S10 real-time strategy game analogy. S11 "see you in the community".

## 3.17.0 · Script v11, friendly tone

- **Script v11:** every voice-over line rewritten in a friendly, warm tone. Facts, claims and scene order are the same as v10. Length is about 291 s (728 words), which is under the 7-minute maximum. The S3 and S6 claims are kept as you wrote them.

## 3.16.0 · Previs feedback, full screen and music slots

- **Feedback per scene** with a notes box, saved in the browser. **Copy all feedback** copies every scene note and the general note as one block.
- **Full screen** button shows the mood frame on its own. Arrow keys still work.
- **Music per scene:** each frame shows its mood and sound direction, search links to free libraries (Pixabay, Free Music Archive), and a player for `public/previs/music/<id>.mp3`. No music is bundled: add a track you have checked for licence and credit.

## 3.15.1 · Sample presenter picture on previs

- **Previs page** presenter column now shows `public/assets/presenter-1.png` on every frame except the end card. It is a sample image, not a confirmed photo of you. Replace the file with your own photo when you have one.

## 3.15.0 · Screenplay download

- **Download screenplay** button on the script page. It saves a plain-text `.txt` in screenplay layout: title block, a heading for each scene with its id and timing, action lines (visual, framing, on-screen text), character cues with dialogue, and your review notes in brackets.
- The file is built from the scenes on the page, so it includes unsaved edits. Save a version first to keep a record.

## 3.14.0 · Mood boards focused on feeling

- **Feeling, audio and motion** for every scene: what the viewer should feel, the audio that carries it, and the motion. Shown on the previs page.
- **Six mood-board frames generated** (S1, S3, S4, S5, S6, S9) with DeepInfra FLUX-1-schnell, at 1280×720 PNG, in `public/previs/generated/`. Estimated spend $0.06 (planning estimate; check the DeepInfra dashboard for the real charge).
- **Footage** S8, S10 and S11 are existing footage stills. S2 and S7 still need your footage.
- **Generator fix:** images save as PNG at the scene path.

## 3.13.0 · Previs player and frame plan

- **Previs page** (menu: 🎬 Previs): one frame per scene in the format layout, with its script line, back and forward buttons, play, keyboard keys, and a scene strip.
- **Footage first:** S8, S10 and S11 use existing footage frames from video.mp4. The Monday VIP frame is left out because it conflicts with the Wednesday onsite schedule. The v7 and CTA samples are not used: they have the old deliverypilot.net link and an unconfirmed presenter.
- **Generation:** `skills/claude-duet-video/src/previs.py` generates the six scenes that have no usable footage (S1, S3, S4, S5, S6, S9). It reads `DEEPINFRA_API_KEY` from the environment, with a $2 cap and a 20-image limit. Nothing is generated until a key is provided.

## 3.12.1 · 7-minute target and claims

- **Target:** the video is 7 minutes. Sanity check now targets 6.5–7.5 min (390–450 s).
- **Script v10:** S3 uses the AI jobs and resources claim as Rifat wrote it. S6 uses the recruiter-call claims: about 30k LinkedIn network, about 1% of contractors globally, 40+ contracts delivered.
- **Open:** these are Rifat’s own claims. Keep the numbers accurate before publishing.

## 3.12.0 · Script v9 and storyboard page v1.1

- **Script v9:** storyboard feedback applied to S1 and S3–S11. S7 is now “No hard sales” (no proof scene). Timings are recalculated from word counts. Claims that need evidence are marked [CONFIRM].
- **Length:** v9 is 709 words, about 284 s at 150 wpm. The target is 100–120 s; trimming is the next decision.
- **Storyboard page v1.1:** version label on the page, and the banner shows the latest saved script.

## 3.11.0 · Format layout from the S1 sketch

- **Layout:** stage band on top; title full width under it (y 21–34%); your picture as a tall column bottom-left (x 2–25%, y 43–97%); visual beside it (x 28–95%, y 37–89%); caption under the visual.
- **Source:** the S1 drawing feedback (pen, box and note marks) from the format drawing tool.

## 3.10.0 · Format drawing tool

- **Drawing tool** on the format page: pen, box and numbered notes over the 1920×1080 frame, with undo and clear. Each scene keeps its own drawing in this browser.
- **Collect feedback:** copies every scene’s marks and notes as one block. Positions are % of the frame, from top-left.

## 3.9.0 · Format page

- **Format page** (menu: 🖼️ Format): the 1920×1080 layout every scene follows. Stage at the top, then the title, then the visual content. Your picture sits bottom-left. Pick any scene to preview it from the latest script.
- **Presenter photo slot:** add `public/media/presenter.jpg`. Until then a placeholder shows.
- Layout rules and spec table on the page.

## 3.8.1 · Storyboard shows the latest script

- **Storyboard banner:** shows the newest saved script version, its save time, scene count, word count and runtime, with a link to the script workshop.

## 3.8.0 · Competitor page and readable script

- **Competitor page** (menu: 🆚 Competitor, second item): AI Systems Society's pitch as a readable spoken script, with each scene's on-screen line and our answer, plus their links (skool.com/aisystems and the About page).
- **Script rewritten:** the earlier beat sheet is replaced. Lines are in our own words, not their wording or testimonials.
- **Script page:** the competitor panel now shows “Our answer” instead of “Gap for us”.

## 3.7.1 · AI Systems Society named

- The competitor is named AI Systems Society (skool.com/aisystems) in the sanity checks, the review and the script page headings.

## 3.7.0 · Sanity check and AI review

- **Sanity check** on the script page: runtime against the 60–120 s target, long scenes, missing fields, duplicate ids, open placeholders, unsourced rates/claims, must-have mentions, and the competitor gap checklist. It runs live on the editor.
- **AI review and ideas** on the script page, from `docs/reviews/script-review-v3.md`: the numbers, the quality review, the competitor comparison, and the decisions needed from you.
- **Finding:** v3 is about 435 words, about 174 s at 150 wpm. The earlier “about 100 s” was wrong. Target 100–120 s.

## 3.6.1 · Visual/shot changes in versions

- **Save records changes:** saving a version lists every field changed against the selected version, including the new visual/shot text, in the version notes.
- **Activity shows the text:** visual/shot and other edits in the activity log include the new text.

## 3.6.0 · Automatic version stamp and activity log

- **Version stamp is automatic:** the server fills `{{APP_VERSION}}` into every page. Asset links carry `?v=<version>`, so each release loads fresh files.
- **Your updates are logged:** edits to scenes, feedback notes, added/moved/deleted scenes, copies, version opens and saves appear under *Your updates on this page* on the script page. Edits are batched every 2.5 seconds, and flushed before a save.
- **Activity API:** `GET /api/activity` (latest 150) and `POST /api/activity` (`{action, detail}`). Stored with the script versions, capped at 300 entries.

## 3.5.1 · Fix stale script page

- **Script page:** static files now revalidate on every load (`no-cache`), so a browser no longer runs an old `script.js` after a deploy. This fixes `Cannot read properties of null (reading 'value')`.

## 3.5.0 · OKRs updated from script content

- **OKR menu:** OKRs is now the first menu item.
- **Statuses:** O1.KR1, O2.KR1, O2.KR2, O3.KR2, O4.KR1 and O4.KR2 are In progress, because script v3 already covers the mission, onsite cities, roadmap and free courses. Footage (O1.KR2) and publishing (O1.KR4) stay Not started.
- **OKR page v1.3:** status storage moved to `dp-okr-status-v3`, so the new seeded statuses apply.
- **Copy cleanup:** the About page and skill checklist no longer say Monday; the schedule is weekly on Eventbrite, mostly Wednesdays, dates to confirm.

## 3.4.0 · Script workshop split view

- **Split view:** our editable script on the left, the competitor reference on the right (read only, sticky, with its own version selector).
- **Copy feedback:** per-scene feedback notes and general notes, copied as one block with the script version.
- **Versioning:** a version selector at the top of the script page, plus the history list below.

## 3.3.0 · OKR page v1.2: collect and clear

- **OKR page v1.2:** "Collect feedback" copies all notes as one block, then clears them. Notes stay if the copy fails.
- **Feedback rounds:** the page counts rounds collected in this browser.
- **Statuses updated:** O1.KR1 (script v3 exists) and O3.KR2 (script versions saved) are In progress. Everything else stays Not started until footage is shot.
- **Round 1 applied:** the Round 1 notes are now in script v3, and the old v1 notes are removed from the browser.
- **Menu badge:** counts the notes waiting to be collected.

## 3.2.0 · Start board, feedback loop, OKRs

- **Prerequisites** page: live checks, setup checklist, tabbed commands, tool matrix (menu: ✅).
- **Storyboard** page: visual start board with one card per scene and a reference frame; Full / Path A / Path B cut selector.
- **Feedback notes** on the storyboard: per-scene and general notes, one-click bulk copy for review.
- **OKRs** page (menu: 🎯): what we understood, open questions, key results with status and feedback. Items with feedback show ✓, and the menu shows the count.
- **Script v3**: feedback applied. Proof scene (Sude, Marianna pending permission), weekly onsite on Eventbrite (mostly Wednesdays), Sunday live, rates vary by locale, free courses for students.
- Version shown in the menu, reported by `/healthz`.

## 3.1.0 · Two paths and own face-cam format

- Script v2: Delivery Pilot (business owners) and Forward Deployed Engineer paths.
- Landscape 1920×1080, own face and voice, teleprompter view.
- Onsite cities: Cambridge, London, Reading, Oxford. Community members as partners.
- Mission and vision on the About page; walkthrough reference and transcript.

## 3.0.0 · Pivot to the Skool intro video

- Removed the Cloudflare Worker, journey, push and permissions pages.
- Script workshop with versioned store, storyboard, sample videos, master spec v3, skill folder.
- Deployed to Fly.io (`claude-duet-video`) with a persistent volume.
