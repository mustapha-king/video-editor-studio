# Reference style analysis: a talking-head academy ad (worked example)

Source: a 103 s vertical TikTok ad for an online cooking academy (464x848, 30 fps). All 3,101 frames
were measured with `scripts/analyze_reference.py`; about 200 frames were looked at by eye (every
0.17 s in fast bursts). Hex values are measured but approximate (low-resolution source).

## Pacing

- 47 cuts. Mean shot 2.15 s, median 0.3 s: two kinds of rhythm, long holds and short bursts.
- **0-8 s hook:** 2 cuts. Speaker to camera, words appear one at a time. A colour-split glitch at 5.3 s.
  A white flash at 8.0 s cuts to the graphic layout.
- **15-20 s burst 1:** 16 cuts, about 0.32 s (10 frames) each. Food footage fills the top half.
- **20-32 s:** kinetic type scenes, 3 to 6 s each ("The list is endless", "8 Plating Styles",
  "COSTING and PRICING", "To build a sustainable and profitable FOOD BUSINESS").
- **37.5-40 s burst 2:** 17 cuts, about 0.15 s (4 to 5 frames) each. Product boxes and a car (prizes).
- **40-50 s:** the picture shrinks into a black frame (42 s), a camera "REC" viewfinder (battery, 4K 60FPS,
  mic meter) appears, a globe replaces the background (47 s), a zoom into a banknote (48 s).
- **50-93 s long hold:** no real cuts for 19 s and 31 s. Something changes every 1 to 3 s: "Expert
  facilitators" title, pink and teal chat bubbles, a sign-up card with date tag and price, link pill,
  bank-account pill, handle pill, calendar flip to "08", yellow "9".
- **93-98 s:** fade to black. **99-103 s:** platform end card.

## Effects used

Kinetic word-by-word type (blur in/out) as the main effect. Two caption layers (big top headline,
small bottom subtitle). Speaker in a soft-edged circle. Pop stickers that overshoot then settle
(yellow "?" and "9"). Colour-split glitch, white flash, green glitch bar, shrink-into-black. Camera
UI overlay. Background swap (globe). 3D-tilted screenshot. Lower-third pills. Calendar flip digits.
Chat bubbles popping in. Loader bar on the end card.

## Type

Heavy rounded geometric sans (looks like Poppins ExtraBold) for headlines; an elegant tall serif
(Didone style) for key words such as "COSTING" and "PRICING"; small white sans subtitles.

## Colour and grade

- Average brightness 111/255, saturation 79/255, contrast (std) 58.
- **Footage:** warm skin, deep blacks (darkest 5% sits at 6 to 25), shadows tinted red-brown
  (about `#1C1112`) instead of neutral, cool blue-grey highlights (about `#A1B3BE`), blurred
  background. Brand-red clothing glows against it. A dark gradient along the bottom from 62 s on
  holds the overlays.
- **Graphics:** off-white `#EDEBEC` with a faint grid (not pure white), black headlines.
- **Brand red** `#B22029` to `#AF161B`. **One bright accent per word or number:** yellow `#F6CC08`,
  orange `#DF4706`, green `#0AA911`, teal `#31C3C0`, pink `#DF46A4`.
- Rebuild the grade with the `warm rich` preset in `export.md`.

## Audio

No loud music bed (quietest 10% at about -46 dB; about 11% near-silence). Speech-forward. 140 loud
moments, mostly speech; effects could not be separated, so listen before copying.

## What to take from it

1. Hook, then burst, then explain, then a faster burst, then close.
2. Something changes every 1 to 3 s, but not always with a cut.
3. Pale grid graphics for explaining, full-screen footage for emotion.
4. One accent colour per idea, off-white instead of white, red-tinted blacks.
5. Show the action (link, bank, handle, date) as pills, then say it, then end.
