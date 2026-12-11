# claude-duet

Video workspace for a **Claude Duet** release breakdown, built from the source transcript of
[Anthropic Just Dropped their AI Assistant (HUGE UPDATE)](https://youtu.be/7chPHR49EA0).

## What's here

| Path | What |
|---|---|
| `transcripts/` | Source video transcript: `script.md` (readable), `script.txt`, and the timed `.en.srt` |
| `spec/` | Reusable video production kit, cloned from `rifaterdemsahin/local-ai-versus-apo` and adapted to this repo |
| `spec/MASTER_SPEC.md` | Architecture, pipeline, script/visual rules, QA gate |
| `spec/workflow.json` | Production stages and tasks for this video |
| `spec/skills/claude-duet-video/` | Operating procedure, setup, previs, prompts, and the 13-scene seed script |
| `spec/templates/` | Template capture + `new-video` generator, with this repo's identity in `tokens.json` |

## Script

- Full transcript: [`transcripts/script.md`](transcripts/script.md)
- Scene-by-scene production script: [`spec/skills/claude-duet-video/example/script-ours.json`](spec/skills/claude-duet-video/example/script-ours.json)
- Structure-only reference beat sheet: [`spec/skills/claude-duet-video/example/script-competitor.json`](spec/skills/claude-duet-video/example/script-competitor.json)

The transcript is machine-generated and noisy (`Claw Duet` = Claude Duet, `Grogbot` = Grok bot,
`Chad GBT dots` = ChatGPT Dots). Every price, plan, country count and date is a `[CONFIRM]` until it is
checked against Anthropic's docs on publish day.

## Quick start

```bash
npm start                                   # http://localhost:8080 (once server.mjs exists here)
python3 spec/skills/claude-duet-video/src/previs.py --manifest-only
```

See [`spec/README.md`](spec/README.md) for the full pipeline and [`spec/skills/claude-duet-video/SETUP.md`](spec/skills/claude-duet-video/SETUP.md) for local and Fly.io setup.
