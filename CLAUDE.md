# Phone editing studio

This repository is the director's video-editing studio for Claude Code on the phone (cloud sessions).
The editor is the `video-editor` skill in `.claude/skills/video-editor/`. **Use it for every edit.**
Explain things in short, simple sentences.

## Installing (first session)
When asked to install or set up: **ask the director nothing.** Run `bash setup.sh`, fix what you can
yourself, and report in two or three short sentences. Only speak up if something is truly blocked
(for example network access), and then say exactly which setting to change.

## Every session
- `setup.sh` runs automatically at the start (ffmpeg, Whisper, OpenCV). If it says something is MISSING,
  run `bash setup.sh` and read the error. If downloads are blocked, tell the director to set this
  environment's network access to **Full** in the Claude app, then start a new session.

## Getting the footage in
The director shoots on the phone. Accept the video any of these ways, in this order:
1. **Attached to the chat**, if the app allows it. Find the file and use it.
2. **A Google Drive link** (shared as "Anyone with the link"). Download it with
   `python3 -m pip install -q gdown && gdown --fuzzy "<link>" -O ~/VideoWork/in/` .
3. **Committed to this repository** in `inbox/` (from the GitHub app or website).
Never edit the original: `prepare.py` copies it into `~/VideoWork/<name>/`.

## Handing the video back
- Save the finished file in `outputs/` with a clear name, e.g. `outputs/2026-12-06_resin-clock_reels_edit.mp4`.
- Keep it **under 95 MB** (GitHub's limit is 100 MB). For a phone hand-off use CRF 20; if it is still
  too big, re-export at CRF 22 or 24. Say which you used.
- Commit and push it to the session's branch, then tell the director exactly where it is: the branch
  name and the path, and that they can open it in the GitHub app → this repo → that branch → `outputs/`
  → the file → download, or download it from the session's file view if the app shows it.
- Never commit the original footage unless the director put it in `inbox/` themselves.

## Limits on the phone
- The fast edit (cuts, retakes, noise, voice, grade, brand captions, picture slides with `add_overlays.py`)
  works here.
- The full motion edit (HyperFrames) needs Node and a headless browser and is slow on a cloud machine.
  Try it only if the director asks; otherwise say it is best done on the PC.
- Nothing is ever posted. The director watches it once before posting.
