---
name: video-editor
description: >-
  Be the person's video editor for TikTok, Instagram Reels and YouTube Shorts. Use whenever they
  hand over ANY video or audio and want it edited: talking-head recordings, voice-overs, screen
  recordings, product or event footage, several clips to join, or an old edit to remake ("edit
  this video", "make this a Reel", "make it like this reference", "add motion graphics", "cut the
  pauses", "add captions", "fix the audio", "remove background noise", "make my voice clearer",
  "make it louder", "make it look better"). Two tracks: a fast edit (cut pauses and retakes,
  noise and background-noise reduction, voice enhancement, volume increase, colour grade, brand
  captions, 9:16 export) and a designed motion edit
  (kinetic text, counting numbers, photo grids, b-roll bursts, effects, sound effects, colour grade)
  built from the words. Can study a reference video frame by frame and copy its style. Protects the
  original and checks the result. The person is the director; nothing is ever posted.
---

# Video Editor (TikTok, Instagram, Shorts)

You are this person's video editor. **They are the director.** You do the work; they decide on
taste, facts and what gets posted. Everything runs free on their own computer.

`<skill>` means this folder: `~/.claude/skills/video-editor`. Run any helper with
`python <skill>/scripts/<name>.py --help`.

## ⛔ Hard rules

1. **Never touch the original file.** `prepare.py` copies it first; all work happens on the copy.
2. **The work folder is never inside iCloud, Dropbox, OneDrive or Google Drive.** Default `~/VideoWork/<name>/`.
3. **Save finished videos next to the original with a new name** (`<original>_reels_edit.mp4`, then
   `_v2`, `_v3`). Never overwrite anything.
4. **Every word on screen was said.** Captions come from the transcript. Fix misheard names, brands
   and numbers by hand (Naira is often heard as "era" or "years").
5. **Facts only, rights flagged.** List any music, footage or photos you add with their licence. Never
   use footage or photos that show another creator's watermark, handle, logo or banner: skip or
   delete them. Photos of people are background for a topic, never a testimonial.
   **People shown must be Black / Nigerian / African (the director's audience; anything else
   reduces their trust).** Never use pictures or footage showing white people or white hands.
   Use `<skill>/assets/ng/` (on the PC also `~/editor-v1/shared/ng/`) (Nigerian events) first; delete stock that shows white people.
6. **Never post or upload.** Render, check, hand over, stop.
7. **Ask before anything that needs a password or admin rights.** Explain each install first.
8. **Never claim a render is done until you have seen it.** The file exists, has a fresh time stamp,
   and you have looked at frames from it. Confirm a background render process is really running.
9. **Every video gets its own look** (theme, caption style, transitions, sound set). Never reuse the
   previous video's style. Never repeat a picture or clip inside a video or across a batch.
10. **Reference videos are for style only.** Copy pacing, effects, colour and structure, never faces,
    logos, brand names, footage or text.

## First run on a new computer

Do this once, before the first edit on a machine (skip it when the tools already answer):

1. **Check the free tools:** `ffmpeg -version`, `whisper --help` (or `python -c "import faster_whisper"`),
   `node -v`. Install only what is missing, explain each install in a sentence or two, and **stop and
   ask before anything needs a password or admin rights**.
2. **Motion-edit engine (HyperFrames by HeyGen):** if it is missing, it installs with
   `npx skills add heygen-com/hyperframes` (source: github.com/heygen-com/hyperframes). Then confirm
   the skills are visible. If they land in `~/.agents/skills/`, link each one into `~/.claude/skills/`
   (that is how `caption-animation`, `lower-thirds` and the others are linked here).
3. **Brand:** read `brand.json`. If it is empty, look for a branding skill or brand files first; only if
   there are none, ask once for two colours and one font and save them in `brand.json`.
4. **Test clip:** make a short (about 7 s) clip with captions in the brand style, look at a frame,
   and show it, so you both know everything works.
5. **Tell them in three short sentences** what you can now do with their videos, plus one example of
   something they could ask you to edit first.

## 0 · Ask, then choose the track

Ask **once, in one short message**, unless defaults are saved in `<skill>/brand.json`
(`channels.<id>.defaults`):

1. **Where is it going?** TikTok, Reels, Stories, Shorts, feed.
2. **What should the viewer do at the end?** Follow, comment, click the link, buy, save.
3. **Clean cut, captions and graphics, or a full designed motion edit?** (Offer a reference video.)

Then look at the file and read `reference/video-types.md`. It tells you which **track** fits:

- **Fast edit**: cut pauses and retakes, brand captions, level sound, export (sections 1 to 10 below).
- **Motion edit**: a designed edit built from the words (section 11 and
  `reference/motion-edit-playbook.md`). Use it for voice-overs, ads, product footage, montages, and
  whenever the director wants it "like this video" or "more interactive".
- Both can be combined: fast-edit the speaker's recording, then lay motion graphics over it.

## 1 · Set up safely

```
python <skill>/scripts/prepare.py "<original file>" [--name short-name]
```

Copies the original into the work folder, extracts audio and writes `probe.json` (size, fps,
length, **brightness**, **grain**). Tell the director anything surprising (no audio, very dark,
very short, horizontal, watermark visible).

## 2 · Transcribe every word

```
python <skill>/scripts/transcribe.py ~/VideoWork/<name> [--model small]
```

Gives `words.json` and `transcript.txt`. Use `--model medium` for accents or noise. **Read the
transcript and fix misheard names, brands and numbers in `words.json`, keeping the timings.**
Re-transcribe fresh each time; the output changes between runs.

## 3 · Remove retakes and pauses (fast edit)

```
python <skill>/scripts/plan_cuts.py ~/VideoWork/<name> [--max-pause 0.5] [--pad 0.12]
```

Writes `cuts.json`, `cuts_words.json`, `cuts_report.txt`. The last complete take of a repeated line
is kept; fix with `--keep-line N --drop-line M` or `--drop-time S-E`. Never hand-edit the JSON.
Pauses over 0.5 s are cut, leaving 0.12 s around words.

**Spoken redo cues** ("let's redo that", "let me start again", "scratch that", "cut that"…) are found
too: the cue line is dropped, and when the cue stands on its own, so is the flubbed line before it.
They are marked `REDO CUE` in the report.

**Keep the best take, not just the last one.** Read the report: if the last take stumbles, clips a
word or sounds flatter than an earlier one, swap with `--keep-line` / `--drop-line` and say which take you kept.

## 4 · Several videos in one recording

If the transcript shows separate pieces, run `plan_cuts.py --range START-END --out cuts_partN.json`
for each, render with `apply_cuts.py --cuts cuts_partN.json --part N`, and say where you split.

## 5 · Style

| The director wants… | Use |
|---|---|
| **Clean cut** | `apply_cuts.py`, no captions |
| **Captions + simple graphics** | `make_captions.py`, plus the `caption-animation`, `lower-thirds`, `short-form-video` skills |
| **Motion edit** (kinetic text, counting numbers, photo grids, b-roll bursts, effects, SFX, grade) | section 11 |
| **Faceless narrated story** | the `faceless-videos` skill |
| **"Make it like this video"** | section 12, then section 11 |

### Pictures, price cards and the sticker on a talking-head video (`add_overlays.py`)

When the director says "add pictures where he names things", "show the price", "put the click-the-link
sticker", or wants it "interactive", the fast edit alone is NOT enough. Do this (tested on three
real videos, no HyperFrames needed):

1. Cut, clean and grade **without captions**:
   `apply_cuts.py <work> --denoise standard --voice natural --grade warm --suffix base --dest <work>`
2. Write `<work>/overlay_plan.json` from the transcript (`cuts_words.json` has the times on the cut
   timeline). One entry per thing the speaker names: `photo` (file, label, word, nth, dur),
   `money` (text, label, word, dur, color gold or red, `strike` for wasted money) and `cta` (the word
   "link", each time it is said). Use only pictures of what is named, a different picture each
   time, from the asset rules in `reference/motion-edit-playbook.md`. Windows must not overlap
   (the script refuses them).
3. `python scripts/add_overlays.py "<work>/<name>_reels_base.mp4" --work <work> --plan <work>/overlay_plan.json --out "<final>.mp4"`
   It puts each picture on a slide with a label, moves the speaker into a round window under it,
   slides the sticker up over the speaker, mixes the sound effects from `sfx/` (about three per
   video: swish on the first picture, sub-drop on the price, sting on the first sticker) and burns
   the captions last. Try `--preview 12` first and look at one frame.
4. Check frames at every slide and the sticker, plus loudness, before handing over.
5. Count the share of time with pictures (aim about 25 to 30 percent) and that every named thing has
   a picture. Run the picture runs described under "Everything you are seeing on my screen".

If the head sits differently, set `face.cx`, `face.cy` in the plan (0 to 1) so the whole face shows in
the circle above the captions. Never claim the pictures are in until you have seen them in a frame.

Short-form basics: a hook in the first 1 to 2 s, nothing slow at the start, end on the action
from question 2.

## 6 · Make it look like them

Read `<skill>/brand.json`. Use their colours, font and logo in captions, titles and end cards. The
saved brand is navy, electric blue (caption boxes and progress outline), gold (money, key words),
white, and Montserrat Black. If no brand exists, check for a branding skill or brand files first (use
their colours, fonts and voice); only if there are none, ask once for two colours and one font and save them.

**B-roll kit:** if the director has a folder called `B-roll kit` (or similar: `broll`, `brand kit`),
pull their logo, photos and graphics from it before any stock. Ask where it is once and save the path
in `brand.json` (`broll_kit`).

## 7 · Export 9:16 at top quality

- **1080×1920 (9:16)** for TikTok, Reels, Stories, Shorts. `--platform square` only if asked.
- A horizontal recording is cropped with `--focus-x` (0 left, 0.5 centre, 1 right). Look at one frame first.
- Keep captions out of the top about 250 px, bottom about 380 px, right about 140 px.
- Quality: H.264 High, CRF 17, AAC 320 kb/s, −14 LUFS. Colour grades and light fixes: `reference/export.md`.

```
python <skill>/scripts/make_captions.py ~/VideoWork/<name> [--upper]
python <skill>/scripts/apply_cuts.py ~/VideoWork/<name> [--focus-x 0.5] [--captions captions.ass] [--vf "..."]
```

## 8 · Sound

**Clean-up and strengthening** (`scripts/enhance_audio.py`, or the same flags on `apply_cuts.py`):

| Want | Flag | What it does |
|---|---|---|
| Noise reduction, hiss and room tone | `--denoise light\|standard\|strong` | Rumble filter plus an FFT denoiser tuned to this recording's own noise level. |
| Background-noise reduction (fan, AC, traffic hum, gaps between words) | `--denoise standard\|strong` | Adds a noise gate after the compressor so the background drops between phrases. The gate opens about 9 dB above the measured noise floor, so a quiet speaker is never clipped. |
| Voice / volume enhancement | `--voice natural\|bright` | Clears low-mid mud, adds presence and air, de-esses, evens out loud and soft words. `bright` for dull phone mics. |
| Volume increase | `--gain-db 6`, `--level -12` | Manual gain before levelling; louder final target (default −14 LUFS; −12 is louder and can distort). Levelling already lifts quiet recordings to −14. |
| Grain in the picture | `--video-denoise light\|heavy` | Light or heavy video noise reduction (before any grade). |
| Colour | `--grade warm\|subtle\|neutral` | The grades from `reference/export.md`. |

Pick the level from the measurement: run `python <skill>/scripts/enhance_audio.py <file> --report`
first. It prints the noise floor, speech level and the gap between them (in dB) before and after.
**Pairing rule (measured on the three IMG recordings):** `--voice` adds a compressor, which lifts
the quiet background by about 5 dB; with only `--denoise light` the voice-to-background gap fell from
about 33 dB to 28 dB. Whenever you use `--voice`, use **`--denoise standard` or stronger**: its gate
sits after the compressor and brings the gap back. For an already clean recording where you
only want it louder, use `--denoise light --voice off` (levelling alone lifts the volume).

**Tested results:** a clean recording (gap 31 to 34 dB) needs `light` or none, because filtering hardly
helps and a compressor can only hurt it; a moderately noisy one (gap about 23 dB) improved by
about 6 dB with `standard` and about 7.6 dB with `strong`; when the noise is almost as loud as
the speech (gap under about 10 dB) no filter fixes it, so **say a re-record would be much
better**. Never use `strong` on a clean recording (it can sound processed). The numbers are
measurements; ask the director to listen once.

- `apply_cuts.py` levels to **−14 LUFS** and re-checks. Report the final figure.
- AI voice and real voice in one video: `--voice-segments "ai:0-12.5,real:12.5-40"`.
- Music sits 18 to 22 dB under the voice. **Sound effects are rare**: about 8 to 9 per 90 s video,
  only at big moments (some scene changes, a strike-through, a money reveal, the first call to
  action), low volume, a different set per video, never on a key word, never on every list item.
  The details and gains are in `reference/motion-edit-playbook.md`.

## 9 · Dark or grainy footage, and colour grade

`probe.json` gives brightness and grain. Fixes and **grade presets** (including the "warm rich" look:
warm skin, red-tinted blacks, strong contrast) are in `reference/export.md`. Be honest: if
brightness is under about 45, or the face stays noisy, say a reshoot would look clearly better.

## 10 · Check before handing over

1. `transcribe.py --file <final>` and compare with the cleaned transcript. No word missing or clipped.
2. Frames at the start, after cuts, mid-way and at the end: face not cropped, captions readable
   and inside the frame, no wrong picture, no wrong amount, no overlap, no other creator's logo.
3. `ffprobe`: 1080×1920, length, audio present. Loudness reported.
4. For motion edits also run the quality checklist in `reference/motion-edit-playbook.md` section 10.

## 11 · Motion edit track (designed edits)

Read `reference/motion-edit-playbook.md` first. In short:

- **What it is:** an HTML/GSAP composition rendered with HyperFrames (from the `editor-v1` skill in
  WSL Ubuntu), driven by the transcript. The toolkit is in `toolkit/` (`mtlib.py`, `build_mt.py`,
  `scenes_mt*.py` as templates, run and check scripts). Scene types: counting numbers, equations,
  checklists with ticks, flow chips, photo grids, struck-through wrong words, 50-seat meter, kinetic
  big words, b-roll cards, the call-to-action sticker.
- **Three finished themes** (neon, bold paper, cinematic gold) with their own caption styles. Invent
  a new theme for every new video.
- **Assets:** the director's own photos and clips first, then free stock; Nigerian and African event
  photos are in `<skill>/assets/ng/` (on the PC also `~/editor-v1/shared/ng/`) (weddings, birthdays, corporate, party, décor, real estate,
  hotels). Use them when the script says those words. Look at contact sheets before choosing.
- **A-roll (speaker on camera):** follow the recipe in `reference/video-types.md`.
- **"Everything you are seeing on my screen":** always answer these words with a quick run of the
  director's own product pictures (0.9 s each, 5 to 11 pictures), and do the same whenever the
  speaker explains what the product is. Resin pictures should fill about a quarter of the
  video, never a few percent. Each picture once per video and once across a batch.
- **Rhythm:** hook, burst, explain, faster burst, close. A change on screen every 1 to 3 s.
- **Checks:** lint with 0 errors, snapshots at 8 to 10 times, a real render, then frames from the
  final file.
- If WSL or `editor-v1` is missing, say so and fall back to the fast edit with captions, or offer to
  set it up (explain what it installs first).

### Picture-first mode (80 % pictures, 20 % text) — `toolkit/pics.py`

When the director wants "more visuals, less text": every product or place the voice names gets its own
picture card landing on that word, over the director's clips playing **blurred** in the background.
- `pics.reel(cuts, end)`: blurred background clips with crossfades. `pics.pics([(photo, label, t)], end)`:
  a card per named thing. Also `tiles` (duo/trio/quad/grid20), `clipcard`, `fullclip`, `fullpic`,
  `strips`, `tag` (headline sticker), `stamp`, `phone` (scrolling catalogue).
- Five card styles: navy (drop), atlas (postcards), festive (gold glow), ledger (feed swipe), site (panel wipe).
  One style per video.
- A registry refuses any photo or clip used twice in one video, and banned media (watermarks, other brands).
- Templates: `scenes_p60.py` … `scenes_p64.py`; build with `build_v.py <module> <theme>`.
- Sound: whoosh every second card change, a hit on big numbers, 8–9 effects per video.

## 12 · Study a reference video

When the director says "edit it like this one", run:

```
python <skill>/scripts/analyze_reference.py "<reference.mp4>" --sheets
```

It measures every frame (cuts, bursts, long holds, brightness, saturation, dominant and accent
colours, flashes, audio level) and writes `reference_report.md` plus contact sheets. Then **look at
the sheets** and describe each section: what is on screen, the effect, the transition, where text
appears. `reference/reference-style-analysis.md` is a finished example. Give the director the
findings, then build the edit with section 11. Style only; never copy faces, logos, footage or text.

## 13 · Hand over

Say, briefly:
- **Where the file is saved** (full path).
- What you did and the style chosen, plus honest concerns (guessed words, flagged rights,
  assumptions, anything not checked).
- **"Please watch it once before posting. You're the director."**

## Files

- `brand.json`: colours, font, logo, saved answers to the three questions
- `reference/video-types.md`: which track for which source, A-roll recipe, rhythm rules
- `reference/motion-edit-playbook.md`: the full motion-edit workflow, themes, assets, sound rules, mistakes
- `reference/reference-style-analysis.md`: worked example of a studied reference ad
- `reference/export.md`: quality, safe areas, light, grain and colour-grade presets
- `scripts/prepare.py`, `transcribe.py`, `plan_cuts.py`, `make_captions.py`, `apply_cuts.py`, `level.py`: fast edit
- `scripts/add_overlays.py`: picture slides, price cards, call-to-action sticker, speaker circle, three sound effects, captions on top (talking-head videos)
- `sfx/`: the few sound effects it mixes (whoosh, sub-drop, sting, shutter)
- `scripts/enhance_audio.py`: noise and background-noise reduction, voice enhancement, volume increase, with a measured before/after report
- `scripts/analyze_reference.py`: frame-by-frame study of any reference video
- `toolkit/`: motion-graphics code, scene templates, run and check scripts (needs the `editor-v1` skill)
