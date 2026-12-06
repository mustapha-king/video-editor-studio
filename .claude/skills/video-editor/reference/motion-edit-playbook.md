# Editing Playbook: how the Resin Mastery Academy edits were made

Give this whole file to a new chat or skill. It explains the workflow, the style system, where every asset lives, how sound effects are used, the mistakes already made, and how to check the result. Everything here was done for real in the sessions that produced `MTVideo_1/2/3_edit.mp4` and the earlier `resin-7220/7221/7222-editor-v1.mp4`.

---

## 0. The rules that never change

1. Everything is free and local. No paid tools, nothing uploaded, nothing posted. Only the user posts.
2. Never overwrite or change the user's original files. Work on copies.
3. Never say a render is done until the file exists, has a fresh timestamp, and you have looked at frames from it.
4. Never claim "better than X" as fact. Say what was done and let the user judge.
5. Report problems honestly (guessed words, other creators' logos, a failed render).
6. The user's own words win over any default in this document.

---

## 1. The user and what they like

- Nigerian resin-art business owner selling a course (Resin Mastery Academy). Videos are vertical 9:16 ads for TikTok and Reels.
- Money is shown as Naira with the ₦ sign. Wasted or wrong money is red with a strike line.
- The ad always asks people to "click the link below". Show a sticker with the words CLICK THE LINK BELOW and a down arrow every time it is said.
- Words to get right: Rema (the program name), Oblea (not "Owambe"), ₦3,000 (not 30,000), resin (not "resident"), Naira (speech-to-text often hears "era" or "years").
- Feedback received so far:
  - Too many sound effects and too many pictures where not needed: cut both hard.
  - Pictures should appear exactly when the speaker names the thing (floor, wall, POP ceiling, money).
  - Wants edits as interactive as the reference video: https://youtu.be/S5Y3Hp2P740 (speaker card beside visuals, crossed-out logos, concept images behind keywords, checklist cards, big numbers).
  - Each video must have its own style. Do not repeat a style.
  - Do not repeat pictures or clips inside a video or across videos. The user owns over 100 pictures and clips.
  - Captions must never leave the frame.
  - Captions should have more "vibe".
  - Video 1 specifically: bright blue caption box (not pink) and a progress bar that runs around the whole screen edge.

---

## 2. Where everything is (user's PC and WSL)

User's PC (Windows):

| What | Path |
|---|---|
| Source voice-over ads | `C:\Users\EMPEROR\Downloads\MTVideo.mp4`, `MTVideo (1).mp4`, `MTVideo (2).mp4` |
| Reference video | `C:\Users\EMPEROR\Downloads\YTDown.com_YouTube_Media_zke3bTtvmLo_How-to-Make-Viral-Motion-Graphics-With-AI-...mp4` |
| Resin clips (28 mp4) | `C:\Users\EMPEROR\Downloads\Bro No 1 videos\` |
| Extra photos (65) | `C:\Users\EMPEROR\Downloads\Bro No 1 videos\_extras (duplicates and photos)\` |
| Resin photos (68 jpg) | `C:\Users\EMPEROR\Downloads\Bro No 1 photos\` |
| Sound effects and b-roll | `C:\Users\EMPEROR\Downloads\for tube\` |
| Finished edits | `C:\Users\EMPEROR\Videos\editor-v1-resin-mastery\` |
| Earlier talking-head job | `C:\Users\EMPEROR\Videos\editor-v1-resin\` |
| This toolkit (copy of scripts) | `C:\Users\EMPEROR\Videos\editor-v1-resin-mastery\toolkit\` |

Inside WSL Ubuntu (`~` = `/home/EMPEROR`):

| What | Path |
|---|---|
| Skill | `~/.claude/skills/editor-v1/` (run `source ~/.claude/skills/editor-v1/scripts/env.sh` first; it sets `$EV1_PY` and `hf`) |
| Projects | `~/editor-v1/videos/mt0`, `mt1`, `mt2` (one per ad) |
| Normalized clips | `~/editor-v1/mt/clips/c01..c28.mp4` and `b_*.mp4` (1080x1920, 30 fps, no audio) |
| Clip index | `~/editor-v1/mt/clips_index.txt` (id, length, original file name) |
| Extra photos resized | `~/editor-v1/mt/ext/x001..x065.jpg` |
| Stock photos | `~/editor-v1/shared/stock/` (ceiling_, floor_, hotel_, house_, party_ 0-9) |
| Sound effects | `~/editor-v1/shared/sfx_user/SFX_*.mp3` |
| Voice tracks | `~/editor-v1/mt/audio/vo0.wav` etc. (normalized to -16 LUFS) |

Rules for using the folders: only touch `~/.claude/skills/editor-v1`, `~/editor-v1`, `~/.cache/editor-v1`, and the user's Videos output folder.

Inside each project: `assets/clips` (hard-linked clips), `assets/img` (all photos: `pNNN` = Bro No 1 photos, `xNNN` = extras, `st_<name>` = stock), `assets/media/vo.wav`, `work/tx/words.json`, `index.html`, `sfx-cues.txt`, `out/`.

---

## 3. The pipeline, step by step

1. **Voice track.** Extract mono 48 kHz wav from the source ad. Normalize to -16 LUFS (`loudnorm=I=-16:TP=-1.5:LRA=9`). That wav is the audio of the final edit. Nothing else carries speech.
2. **Transcribe** with Parakeet (`npx hyperframes transcribe ... --json`). Output is word-level timestamps.
3. **Fix the words** in `mt_words.py` (see section 6). Save to `work/tx/words.json` as `[{w, s, e}]`.
4. **Plan scenes** against the transcript: for each phrase decide what picture, number or card shows. Write one `scenes_mtN.py`.
5. **Build**: `build_mt.py N` reads `words.json`, creates the composition, calls the scene file, then captions, then the finishing overlay. Output is `index.html` plus `sfx-cues.txt`.
6. **Lint**: `hf lint .` must report 0 errors.
7. **Snapshot**: `hf snapshot . --at "3,12,22,..." --no-end -o out/snaps` and look at the contact sheet. Check captions, overflow, wrong pictures, wrong words.
8. **Render**: `hf render . -q standard -f 30 -o out/render.mp4` (about 25 minutes per 90 s video).
9. **Finish**: `finish.sh` mixes the voice and the sound-effect cue sheet into `out/final.mp4`.
10. **Copy** to the user's Videos folder, then **verify** (section 10).

`run_mt.sh N` does 5, 8, 9 and the copy. `run_mt_02.sh` is an example loop script.

---

## 4. Technical facts about the engine

- Engine is HyperFrames: an HTML page animated with GSAP timelines, rendered to MP4 with headless Chrome. Canvas is 1080 x 1920 at 30 fps.
- Every visual is a clip with `data-start` and `data-duration`. Videos must be top-level clips. Give every clip an explicit `z-index`.
- Do not set a CSS `transform` on an element that GSAP also animates (lint error). Use `gsap.set` for starting values (for example `scaleX:0` on a strike line).
- Text is centred with flex so GSAP can own the transforms.
- Scene transitions are clip-path reveals (circle, wipe up/down/left/right) or zoom-ins. Each new scene enters on top of the previous one, so every scene change is itself a motion.
- Count-up numbers are driven by a GSAP `onUpdate` that rewrites the text.
- Progress outline: an SVG `rect` with `stroke-dasharray` and `stroke-dashoffset` set to the real perimeter in pixels (`5890`), tweened to 0. Do not use `pathLength` (it jumped).
- Ambient backgrounds: gradient plus glow orbs or paper dots plus drifting dust. No photo mosaic (it repeated pictures).
- Everything that is text auto-fits: size = min(wanted size, 940 / (longest line characters x 0.7)) for letters and 0.62 for digits. Captions use a width limit of 900 px. This is why nothing leaves the frame.

---

## 5. The three style themes (never reuse one for two videos)

| | Video 1: Neon | Video 2: Bold paper | Video 3: Cinematic gold |
|---|---|---|---|
| Background | Deep violet gradient, perspective grid, pink and cyan glow orbs | Cream dotted paper with big outlined shapes | Near-black gold gradient with a soft light cone and gold dust |
| Accent | Pink numbers; bright blue `#1F6BFF` caption box and outline | Orange `#FF5A1F` | Gold `#F4C95D` |
| Cards | Dark violet, cyan outline, glow | White, thick black border, hard offset shadow | Dark glass, thin gold outline |
| Scene reveals | Wipes and zooms (left, right, up) | Wipes (down, right, left) and zoom | Circle, wipe up, circle, wipe left |
| Frame overlay | Glowing blue-to-cyan outline that fills clockwise around the whole screen | Black 16 px sticker frame | Black letterbox bars (70 px top and bottom) |
| Captions | White text, the spoken word gets a bright blue rounded box and pops with a small random tilt, key words yellow `#FFE66D` | Black rounded bar with white text and orange offset shadow, key words orange serif italic, spoken word flashes orange | Karaoke: words start dim (38 percent) and light up as spoken, key words bigger gold serif italic, gold line draws under each phrase |
| CTA sticker | Pink pill, cyan outline, glow | Orange pill, black outline | Yellow pill, black outline |
| Sound set | whoosh, shutter, sub-drop | shutter, whoosh, gavel | riser, whoosh, sub-drop |

For a new video, invent a fourth distinct theme. Change at least: background treatment, card style, transition set, caption behaviour, frame overlay, CTA colours, sound set.

Brand recommendation given to the user (not yet applied): navy `#0A1330`, electric blue `#1F6BFF`, cyan `#2EE6FF`, gold `#F4C95D`, white. Caption font Montserrat Black, big titles Bebas Neue.

---

## 6. Words and timing

- Every on-screen element is anchored to the time a spoken word starts: `T('word')` returns the first onset. Repeated words need an `after` value (`T('You', 69)` means the first "You" at or after 69 s). Ambiguous anchors were the most common bug: scenes appeared in the wrong place. Always check by snapshot.
- Scene start is usually `T(word) - 0.1`; the picture or number should appear on or just before the word, never after it.
- Fix speech-to-text errors in `mt_words.py` before building. Known fixes:
  - mt0: era to Naira, drop "sweet", 2025 to 25, resident to resin.
  - mt1: era to Naira, 2500 and 250 to 250,000, "semiinarian" to "10 million Naira", years to Naira, and drop the unclear aside from 53.8 s to 57.0 s.
  - mt2: years to Naira, "was 10" to "worth 10", flow to floor, advertis to advertising, master to Mastery, innovation to renovation.
  - Always re-read a fresh transcript. Parakeet output changes between runs.
- Emphasis words (numbers, money, floor, wall, link, below, Resin, Mastery, Academy) get the theme's key-word style.

---

## 7. Scene toolkit (`mtlib.py`)

Each function takes start and end times from word anchors.

| Function | What it shows |
|---|---|
| `grid(t0,t1,[(photo,label,t_on)...],cols,top,cell)` | Photos pop in one by one on the word that names them, with a label chip |
| `listcards(t0,t1,[(label,t_on)...],bg_clip,thumbs)` | Rows slide in on each word with a drawn tick, optional small photo thumb |
| `flow(t0,t1,[(label,t_on)...],bg_clip,title)` | Chips joined by arrows (steps in a process) |
| `stat(t0,t1,[dict(pre,v,label,t,d,size,y)...])` | Giant number that counts up with a label |
| `equation(t0,t1,A,B,C)` | A x B = C, each number counts up, the result lands big |
| `strike_pair(t0,t1,wrong,right,t_wrong,t_strike,t_right)` | Wrong word in red with a white strike line, then the right word. Used for PROFIT to REVENUE, SMALL RESIN CRAFTS |
| `seats(t0,t1,t_fill,d)` | 50 dots that fill gold while the number counts to 50 |
| `bigword(t0,t1,"LINE ONE|LINE TWO",size)` | Kinetic big text over footage, alternates white and accent; `light=True` for light backgrounds |
| `card(t0,t1,clip,ms)` | Blurred clip background with a sharp rounded card of the same clip |
| `photo_card(t0,t1,photo)` | Tilted photo card sliding in with a slow push-in |
| `photo_full(t0,t1,photo)` | Full-screen photo with slow zoom |
| `full(t0,t1,clip,ms,kind)` | Full-screen footage with a reveal |
| `cta(t0,t1)` | CLICK THE LINK BELOW pill with a bouncing arrow |
| `captions_mt(words,...)` and `finish_mt(...)` | Captions and the frame overlay |

Pace: a new visual about every 3 to 6 seconds. Never leave the same visual for more than about 8 seconds. The speaker's words decide, not a timer.

What to show for which words:
- A number or money word: `stat` or `equation` (count up), with ₦.
- Wrong thing versus right thing: `strike_pair`.
- A list of items said one after another: `listcards`.
- Steps or a process: `flow`.
- Named products or places (wedding, hotel, floor, wall, POP ceiling, table, mirror): `grid` or `photo_card` with the matching picture.
- "Only 50 people": `seats`.
- "Click the link below": `cta`, every time.

---

## 8. Finding and choosing pictures and clips

**People rule (director's decision): every person shown must be Black, Nigerian or African. Never use pictures or footage with white
people or white hands; it reduces the audience's trust. Prefer the `ng_` photos. Check every new stock picture before use and delete
any that shows white people.**


Sources, in order:
1. The user's own photos and clips (section 2).
2. `_extras` photos for variety.
3. Stock photos already in `~/editor-v1/shared/stock/` for hotels, weddings, houses and floors.
4. b-roll from `for tube`: only clips without people (documentsfilesdesk_01, flowershop, manhattannight). The director
   had the b-roll that showed white people or white hands deleted on 2026-11-25. Do not use crime, court, funeral or car-fire clips.

5. **Nigerian and African event photos** (free Pexels licence), in `~/editor-v1/shared/ng/` and a copy at `C:\Users\EMPEROR\Videos\editor-v1-resin-mastery\nigeria-events\`. File names are `wedding_01..`, `birthday_01..`, `corporate_01..` (business conferences, trade shows, speakers), `party_01..` (guests, cultural events), `decor_01..`, `realestate_01..` (Lagos buildings), `hotel_01..`. `manifest.csv` lists the Pexels page for every photo. Use these when a script says weddings, birthdays, corporate events, conferences, event planners, real estate or hotels. They show real Nigerian and African people, so they suit the audience better than the generic stock photos.
   - Pexels licence: free for commercial use, no credit needed. But do not use a photo so that an identifiable person looks like they endorse the course. Use them as background illustration for the topic, quickly and not as a "testimonial".
   - NEVER use, and delete from every folder, any photo that shows another company's or organisation's banner, logo or brand name. Three such photos (`corporate_04`, `corporate_06`, `corporate_07`, a "GESTRATECH" banner) were already deleted, so `corporate` numbering has gaps. If a deletion is impossible, add the file name to a do-not-use list and skip it in every scene. Check every new photo for third-party logos before using it.
   - The Nigerian coat of arms (`corporate_14`) may be used. The user is Nigerian and decided it is fine.
   - How they were found: open pexels.com in a normal browser, search, read the photo IDs, download `https://images.pexels.com/photos/<id>/pexels-photo-<id>.jpeg?auto=compress&cs=tinysrgb&w=1500`. Decline the cookie banner. Unsplash and plain scripted requests to Pexels are blocked by anti-bot checks. Do not try to get around those checks.

Rules:
- Match the picture to the spoken word. Keychains for keychain talk, tables and clocks for catalog talk, floors and lobbies for hotel talk.
- Never repeat a picture or clip inside a video, and do not share any between the three videos.
- Before choosing, build labelled contact sheets of the photos and clips and look at them. Do not guess from file names.
- Avoid clips with another creator's watermark or handle (c10 "Resin_bloom24" and c25 "K&R Expertise" were removed). Tell the user some media may belong to other creators and rights must be checked before posting.
- Photos are resized to a long side of 1500 px. Clips are normalized to 1080x1920, 30 fps, no audio, H.264, key frame every 30.
- Clips are used as a blurred full background plus a sharp card, or full-screen with a push-in.
- Never use the clips of the speaker's face for the ads unless the user asks. The MTVideo ads are voice-over only.

---

## 9. Sound effects: how to use them

Files in `~/editor-v1/shared/sfx_user/` (from the user's `for tube` folder): celldoor 1.8 s, gavel 2.5 s, heartbeat 45 s, impact 7.9 s, phonering 7.4 s, riser 2.6 s, shutter 0.46 s, sting 4.7 s, subdrop 3.0 s, typewriter 24 s, whoosh 1.3 s.

Do not use the horror music in `for tube` (MUSIC_*). Do not add a music bed unless asked.

Rules that came from direct user feedback:
- Very few. 8 to 9 sound effects in a 90 to 100 second video. The first version had about 60 and the user called it boring and repetitive.
- Only at big moments: some scene changes, a strike-through or big money reveal, the first CTA sticker. Never on every list item, caption, number or photo pop.
- Only about every third scene change gets a swish. Alternate between two different samples.
- Use a different sound set per video (section 5).
- Volume low: whoosh and shutter about 0.26, sub-drop 0.3 to 0.38, sting 0.24. The voice must stay clear. Final loudness about -17 LUFS, peak about -3 dBFS.
- Start a swish about 0.18 s before the scene change so it lands with the motion. Start a riser about 2.2 s before.
- After mixing, listen or re-transcribe the final audio to make sure no word is covered.

Mixing: write cues to `sfx-cues.txt` (time, file, gain). `finish.sh` calls `mix-sfx.py` to build `out/final.mp4`.

---

## 10. Quality checklist before saying "done"

1. `hf lint .` shows 0 errors.
2. Snapshots at 8 to 10 times across the video. Look for: text cut off, wrong picture, wrong ₦ amount, overlapping text, a blank scene, captions on top of cards.
3. Render finishes and `out/render.mp4` exists and is not empty.
4. `finish.sh` prints the length, loudness and peak.
5. Output file in the Videos folder has a fresh timestamp and the right size.
6. `ffprobe`: 1080x1920, audio present, length equals the voice-over plus about 1 second.
7. Extract 4 frames from the final mp4 and look at them.
8. Optionally re-transcribe the final audio and compare with the script.
9. Tell the user the exact file names and be honest about what was and was not checked.

---

## 11. Mistakes already made (do not repeat)

- A render failed silently because `/tmp` is a 1.9 GB RAM disk. Fix: `export TMPDIR=$HOME/.cache/editor-v1/tmp`, delete old `out/render.mp4` before rendering, abort if the new file is missing. Old files were once copied to the Videos folder and the user saw the old edit.
- Shell quoting between Windows and WSL loses `$` variables. Put commands in script files and run `MSYS_NO_PATHCONV=1 wsl.exe -d Ubuntu -- bash /mnt/c/.../script.sh`. A loop in an inline `bash -c` produced a run with an empty number and rendered nothing while I told the user it was rendering. Always confirm that the render process exists and that the output file changed.
- `python3` in Windows Git Bash is a Store alias that does nothing. Use `python`.
- `pkill -f` on your own pattern can kill your shell.
- Heredocs with many quotes broke the shell tool. Write patch scripts with the file-write tool, then run them.
- Ambiguous word anchors put scenes in the wrong place.
- Caption words overlapped (needs a gap of about 46 px) and some captions overflowed the frame (needs auto-fit).
- A watermarked clip was used. Always look at the clip first.
- The WSL VM once failed to start; a Windows reboot fixed it.
- The PC was shut down mid-render once. Renders are not resumable; rerun the script.
- Do not tell the user something is "rendering" without having checked the process.

---

## 12. Earlier talking-head job (IMG_7220/7221/7222)

Different workflow, also from the editor-v1 skill: speaker cut out with a matte (RVM) and placed over graphics, a vertical plate built from the original, picture cards on keywords ("what you see on my screen"), ₦ money cards (red with strike for wasted money), CTA sticker with a down arrow on every "click the link below", word fixes (₦3,000, Oblea, Rema). Scripts: `build916.py`, `plans_v3.py`, `prep_pip.py`, `prepare_take.py`, `run_take.sh`. Same rules about pictures, SFX and checking apply.

---

## 13. Starting a new edit from scratch (short recipe)

1. Ask which file, which look (or choose a new theme), and what the main call to action is.
2. Copy the voice, normalize, transcribe, fix words.
3. Contact-sheet the pictures and clips, assign unique media to each scene.
4. Write the scene file from the toolkit; anchor everything to words.
5. Build, lint, snapshot, fix, repeat until clean.
6. Render in the background with a script file; confirm the process is alive.
7. Verify the output, then report: file names, what each style does, anything guessed, any rights concern.

Inside the video-editor skill the toolkit scripts are in `../toolkit/` (a copy is also at `C:\Users\EMPEROR\Videos\editor-v1-resin-mastery\toolkit\`). Read `mtlib.py` first, then `build_mt.py`, then one `scenes_mt*.py` as a template.
