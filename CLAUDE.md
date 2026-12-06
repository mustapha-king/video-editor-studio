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
3. A link to the video on any site (download it with curl). Never ask them to put footage in this public repo.
Never edit the original: `prepare.py` copies it into `~/VideoWork/<name>/`.

## Handing the video back (straight to the phone)
**This repository is PUBLIC. Never commit or push any video, audio or footage to it.** (`.gitignore` blocks them.)
- Save the finished file in `outputs/` with a clear name, e.g. `outputs/2026-12-06_resin-clock_reels_edit.mp4`.
- Deliver it as a **download link the director taps on the phone**:
  1. If the app offers the file for download in the chat or session view, use that.
  2. Otherwise, if a Google Drive tool is available, upload it to their Drive and give the link.
  3. Otherwise upload it to Litterbox (temporary, deleted after 72 hours, no account):
     `curl -s -F "reqtype=fileupload" -F "time=72h" -F "fileToUpload=@<file>" https://litterbox.catbox.moe/resources/internals/api.php`
     and give the returned link. Keep the file under 1 GB.
- Tell them: "Tap the link, then Download (on iPhone: Share → Save Video) to put it in your gallery."
  Say that anyone with the link can open it until it expires.

## Limits on the phone
- The fast edit (cuts, retakes, noise, voice, grade, brand captions, picture slides with `add_overlays.py`)
  works here.
- The full motion edit (HyperFrames) needs Node and a headless browser and is slow on a cloud machine.
  Try it only if the director asks; otherwise say it is best done on the PC.
- Nothing is ever posted. The director watches it once before posting.
