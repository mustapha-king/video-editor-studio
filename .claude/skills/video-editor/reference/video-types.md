# What kind of video is it? Pick the track

Look at the file first (`prepare.py` and one frame), then choose. Say which track you chose and why.

| Source | What it is | Track | Notes |
|---|---|---|---|
| **Voice-over only** (face never shown, or a still/black picture) | Audio is the whole story | **Motion edit** | Build every visual from the words: numbers, lists, photos, clips. See `motion-edit-playbook.md`. |
| **Talking head / A-roll** (a person speaking to camera) | The speaker is the story | **Fast edit** for a clean cut, **Motion edit (A-roll)** for an ad or explainer | Keep the speaker visible most of the time. Cut to pictures only for what they name. See "A-roll recipe". |
| **Screen recording / tutorial** | Cursor, apps, slides | **Fast edit** + zooms | Cut dead air, punch in on what the cursor does (scale 1.25 to 1.5 for 2 to 4 s), captions small, never cover the interface. |
| **Product, event or b-roll footage with no voice** | Pictures only | **Motion edit** | Needs a script or a music cue sheet. Ask for the message first. Cut to the beat. |
| **Several clips to join** | Montage | **Motion edit** | Use the burst rhythm below. One idea per shot. |
| **A finished edit to remake or improve** | Someone's earlier cut | **Study first**, then redo | Run `analyze_reference.py` on the old cut to learn its rhythm, then rebuild better. Never reuse another creator's footage or logo. |
| **Horizontal footage for vertical** | 16:9 to 9:16 | Either | Crop with `--focus-x`, or place the picture in a rounded card over a blurred copy of itself. |

If the director gives a **reference video** ("make it like this"), run:

```
python <skill>/scripts/analyze_reference.py "<reference.mp4>" --sheets
```

then read the report, look at the contact sheets, and write down: pacing, effects, transitions,
fonts, colours, grade, sound. `reference/reference-style-analysis.md` is a finished example. Use the
reference for style only. Never copy its faces, logos, brand names or footage.

## A-roll recipe (speaker on camera, ad or explainer)

Learned from a 103 s TikTok ad (see `reference-style-analysis.md`):

1. **0 to 8 s: hook, almost no cuts.** The speaker states the promise. Words appear one at a time,
   big, on the beat. One punchy effect (colour-split glitch or flash) to mark the end of the hook.
2. **Graphic layout (about 8 to 35 s).** Pale grid background. Speaker in a soft-edged **circle in the
   lower third**. Headline kinetic type in the top half. Pictures arrive on the words that name them.
3. **Burst 1 (about 5 s).** One picture per 0.3 s (about 10 frames). Cover the top half only, the
   speaker stays in the circle.
4. **Calm explaining stretch.** Full-screen speaker, shallow depth, small captions, an overlay that
   changes every 1 to 3 s (text, price card, chat bubbles, calendar, button). No hard cuts.
5. **Burst 2 for the payoff (about 2 to 3 s).** One picture per 0.15 s (4 to 5 frames): prizes, results.
6. **Close.** Step back, dark bottom gradient for readability, price card, how-to-join pills (link,
   bank, handle), date, then fade to black. End on the action asked for in question 2.

Always: two caption layers at most (big headline at the top, small subtitle at the bottom), only
words that were said, one bright accent per word or number, one sound effect per big moment.

## Short-form rhythm rules (any source)

- A change on screen about every 1 to 3 s. Pictures change every 0.3 to 4 s depending on the beat.
- The hook is 5 to 8 s with a single calm shot, then a burst.
- A fast burst is 8 to 17 cuts in 5 s. Use at most two per video, never back to back.
- Sound effects: 8 to 9 per 90 s. Silence between them is part of the style.
- Every video gets its own look (theme). Never reuse the previous video's style.
