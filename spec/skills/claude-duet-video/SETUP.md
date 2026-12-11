# SETUP: claude-duet-video

## 1. Run the workspace locally

Requirements: Node 20+ (no npm packages needed).

```bash
cd claude-duet
npm start            # http://localhost:8080
```

Script versions are written to `data/scripts.json` (git-ignored). Delete that file to reset to the seed in `spec/skills/claude-duet-video/example/`.

## 2. Capture the app (your own account)

Record the phone walkthrough and the setup flow yourself, 1080 wide, with personal data blurred.

```bash
# Frames for the storyboard, one every 4.5 s
ffmpeg -i ~/Movies/claude-duet-walkthrough.mov -vf "fps=1/4.5,scale=360:-2" -q:v 4 public/storyboard/duet_%02d.jpg

# Web copy of the capture
ffmpeg -i ~/Movies/claude-duet-walkthrough.mov -c:v libx264 -crf 28 -preset slow -vf scale=540:960 -c:a aac -b:a 96k -movflags +faststart public/media/claude-duet-walkthrough.mp4
```

## 3. Transcripts and captions

The source transcript is already in the repo:

- `transcripts/script.md` (readable), `transcripts/script.txt` (plain), `transcripts/*.en.srt` (timed).
- The captions are automatic and noisy; see `spec/skills/claude-duet-video/example/transcripts.md` for the correction table.

To re-transcribe a new video:

```bash
python3 ~/.claude/skills/video-transcribe/transcribe_video.py "<URL>" --language en
```

## 4. Face cam and own voice

Record each scene yourself, 1920x1080 landscape, 30 fps. Use the same mic for every take, 20–30 cm from your mouth. Name files by scene id (`S1_take2.mov`). Read from `/script`, teleprompter view, one scene at a time. No text-to-speech.

## 5. Deploy to Fly.io

The app needs a persistent volume so script versions survive redeploys.

```bash
fly auth whoami
fly apps create claude-duet                      # skip if it exists
fly volumes create duet_data --size 1 --region ams -a claude-duet
fly deploy -a claude-duet
fly status -a claude-duet
```

Check: `https://claude-duet.fly.dev/healthz` returns `{"ok":true}`.

If the app name is taken, pick another and update `app` in `fly.toml` and the links in `README.md`.

## 6. Verify before publishing

Every number in the script has a `[CONFIRM]` marker until it is checked against Anthropic's docs on publish day: prices, plan names, country count, the EU/Switzerland/Norway/Iceland caveat, the model names, and the extra-reset expiry date. Update `example/script-ours.json` and the final cut together.
