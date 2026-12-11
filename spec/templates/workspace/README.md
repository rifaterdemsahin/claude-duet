# {{APP_NAME}}

Video workspace for a **{{VIDEO_TITLE}}** release breakdown, built from the source transcript of
[Anthropic Just Dropped their AI Assistant (HUGE UPDATE)]({{SOURCE_URL}}).

## What's here

| Path | What |
|---|---|
| `transcripts/` | Source video transcript: `script.md` (readable), `script.txt`, and the timed `.en.srt` |
| `spec/` | Reusable video production kit, cloned from `{{GITHUB_OWNER}}/local-ai-versus-apo` and adapted to this repo |
| `spec/MASTER_SPEC.md` | Architecture, pipeline, script/visual rules, QA gate |
| `spec/workflow.json` | Production stages and tasks for this video |
| `spec/skills/{{APP_NAME}}-video/` | Operating procedure, setup, previs, prompts, and the 13-scene seed script |
| `spec/templates/` | Template capture + `new-video` generator, with this repo's identity in `tokens.json` |

## Script

- Full transcript: [`transcripts/script.md`](transcripts/script.md)
- Scene-by-scene production script: [`spec/skills/{{APP_NAME}}-video/example/script-ours.json`](spec/skills/{{APP_NAME}}-video/example/script-ours.json)
- Structure-only reference beat sheet: [`spec/skills/{{APP_NAME}}-video/example/script-competitor.json`](spec/skills/{{APP_NAME}}-video/example/script-competitor.json)

The transcript is machine-generated and noisy (`Claw Duet` = {{VIDEO_TITLE}}, `Grogbot` = Grok bot,
`Chad GBT dots` = ChatGPT Dots). Every price, plan, country count and date is a `[CONFIRM]` until it is
checked against Anthropic's docs on publish day.

## Quick start

```bash
npm start                                   # http://localhost:8080 (once server.mjs exists here)
python3 spec/skills/{{APP_NAME}}-video/src/previs.py --manifest-only
```

See [`spec/README.md`](spec/README.md) for the full pipeline and [`spec/skills/{{APP_NAME}}-video/SETUP.md`](spec/skills/{{APP_NAME}}-video/SETUP.md) for local and Fly.io setup.
