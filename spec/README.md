# `spec/` — Reusable Video Production Spec & Skill Kit (Claude Duet workspace)

This `spec/` folder is the reusable release-breakdown video kit. It was cloned from `rifaterdemsahin/local-ai-versus-apo` and adapted to this repo: a Claude Duet release explainer built from the source video transcript.

## Contents

- [`MASTER_SPEC.md`](MASTER_SPEC.md) — Architecture, pipeline, script rules, visual rules, QA gate, and HyperFrames player spec.
- [`CHANGELOG.md`](CHANGELOG.md) — Version history for the workspace.
- [`workflow.json`](workflow.json) — Production stages, tasks, live checks, and the after-every-change list.
- [`skills/claude-duet-video/SKILL.md`](skills/claude-duet-video/SKILL.md) — Step-by-step operating procedure for producing the video.
- [`skills/claude-duet-video/SETUP.md`](skills/claude-duet-video/SETUP.md) — Local macOS & Fly.io setup.
- [`skills/claude-duet-video/src/previs.py`](skills/claude-duet-video/src/previs.py) — Generates `public/previs/manifest.json` and mood boards.
- [`skills/claude-duet-video/example/`](skills/claude-duet-video/example/) — `script-ours.json` (13 scenes from the transcript), `script-competitor.json` (structure-only beat sheet), `draft-initial.md`, `transcripts.md`.
- [`skills/claude-duet-video/prompts/shot-prompts.md`](skills/claude-duet-video/prompts/shot-prompts.md) — Prompt templates for background plates and B-roll.
- [`reference/MASTER_SPEC_v2.md`](reference/MASTER_SPEC_v2.md) — Earlier chart-paper explainer spec reference.
- [`templates/`](templates/README.md) — Template capture and `new-video` generator, with this repo's identity in `tokens.json`.
- `reviews/` — Editorial and script reviews.

## Source material

- Video: <https://youtu.be/7chPHR49EA0> — "Anthropic Just Dropped their AI Assistant (HUGE UPDATE)".
- Repo transcripts: `transcripts/script.md`, `transcripts/script.txt`, `transcripts/*.en.srt` (auto captions, noisy — see the correction table in `skills/claude-duet-video/example/transcripts.md`).

## How to reuse for a new video

1. Copy `spec/` (plus `server.mjs`, `public/`, `tools/`) into the new video repo.
2. Replace `spec/skills/claude-duet-video/example/script-ours.json` with the new video's scenes, timing, and `vo` lines.
3. Update `PROMPTS` and `FEELING` in `spec/skills/claude-duet-video/src/previs.py` and run:
   ```bash
   python3 spec/skills/claude-duet-video/src/previs.py --manifest-only
   ```
4. Generate local Flux mood boards (`mflux-generate-flux2 --model flux2-klein-4b --quantize 4`) or DeepInfra frames (`DEEPINFRA_API_KEY=... python3 spec/skills/claude-duet-video/src/previs.py`).
5. Start Kokoro (`bash tools/kokoro/start.sh`) and synthesize all scene voiceovers:
   ```bash
   node tools/kokoro/generate-previs.mjs
   ```
6. Build & render with HyperFrames:
   ```bash
   node tools/hyperframes/build-composition.mjs
   cd public/video && npx hyperframes render --quality draft -o renders/duet-v1.mp4
   ```
7. Review on `/previs`, `/player`, `/review`, and `/sanity`, then deploy with `fly deploy -a claude-duet`.

## Adaptation notes

- Skill folder renamed `skool-intro-video` → `claude-duet-video`; every reference in the kit now points at it.
- Seed script replaced with the Claude Duet 13-scene script derived from the transcript.
- `workflow.json` stages now describe a release breakdown (verify docs, capture the app, compare, publish to YouTube).
- `templates/tokens.json` carries this repo's identity (`claude-duet`, `Claude Duet`, the source URL). The captured `templates/workspace/` is still a snapshot of the source repo's pages, and `manifest.json` lists the story lines that must be rewritten when the live workspace pages are built here.
