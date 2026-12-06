# Export, formats, safe areas, light and grain

## Platform presets (`apply_cuts.py --platform`)

| preset | size | use for |
|---|---|---|
| `reels` (default) / `tiktok` / `stories` | 1080×1920 (9:16) | Instagram Reels and Stories, TikTok |
| `square` | 1080×1080 | Instagram feed post, only if asked |

A horizontal 1080p recording cropped to 9:16 is only 607 px wide and gets scaled up to 1080:
say so, and suggest filming vertically (or in 4K) next time.

## Quality (what "highest quality" means here)

- Video: H.264 High profile, `-crf 17 -preset slow`, `yuv420p`, source frame rate (constant).
  CRF 17 looks lossless; TikTok and Instagram re-compress anyway, so a cleaner upload survives
  better. HEVC (`--codec hevc`) only if the director asks.
- Audio: AAC 320 kb/s, 48 kHz, stereo.
- `-movflags +faststart` so it starts playing immediately.
- Loudness: −14 LUFS integrated, −1 dBTP true peak (`level.py`).

## Cropping a horizontal video to 9:16

The crop is `ih*9/16` wide. `--focus-x` places it: 0.0 = left edge, 0.5 = centre, 1.0 = right.
Grab one frame first (`ffmpeg -ss 5 -i in.mp4 -frames:v 1 f.png`), look where the face is, and
pick the value so the eyes sit around the upper third. If the speaker moves across the frame a
lot, split it into parts with different `--focus-x`, or say a static crop won't follow them.

## Safe areas for 9:16 (1080×1920)

- Top ~250 px: platform UI (username, search). Keep text out.
- Bottom ~380 px: caption/description, music ticker. Keep text out.
- Right ~140 px: like/comment/share buttons.
- Captions: centred, lower-middle, baseline around y = 1250–1400. `make_captions.py` does this.

## Light and grain (`apply_cuts.py --vf "..."`)

Measure first: `probe.json` → `yavg` (average brightness 0–255) and `noise` (rough).

| problem | filter (start here, then adjust while looking at frames) |
|---|---|
| slightly dark (YAVG 60–90) | `eq=gamma=1.25:contrast=1.05:saturation=1.05` |
| dark (YAVG 45–60) | `eq=gamma=1.45:contrast=1.08:brightness=0.02:saturation=1.08` |
| very dark (< 45) | as above plus `curves=preset=lighter`; **recommend a reshoot** |
| light grain | `hqdn3d=2:1.5:3:3` |
| heavy grain | `nlmeans=s=3:p=7:r=15` (slow; test on a 5 s piece first) |
| flat / grey | `eq=contrast=1.1:saturation=1.1` |
| colour cast | `colorbalance=rs=-0.05:bs=0.05` (adjust per frame) |

## Colour grade presets (`--vf`)

Tested on real phone footage: deeper blacks, richer skin, warm shadows, no plastic look. Apply after
any denoise/brightening. Always compare a before and after frame.

| preset | filter |
|---|---|
| **warm rich** (the reference ad look: warm skin, red-tinted blacks, strong contrast) | `eq=contrast=1.10:saturation=1.18:gamma=0.97,colorbalance=rs=0.05:gs=-0.01:bs=-0.03:rm=0.02:bm=-0.02,curves=all='0/0 0.12/0.08 0.5/0.52 0.9/0.93 1/0.98'` |
| warm rich, subtle | `eq=contrast=1.06:saturation=1.10:gamma=0.98,colorbalance=rs=0.03:bs=-0.02,curves=all='0/0 0.12/0.09 0.5/0.51 1/0.99'` |
| clean neutral | `eq=contrast=1.05:saturation=1.05` |

If the skin goes orange or the blacks crush (the darkest 5% below about 4), halve the colourbalance
numbers and lift the curve's first point (`0.12/0.08` to `0.12/0.10`).

Put the denoise **before** brightening (`hqdn3d=...,eq=...`), or the grain gets lifted too.
Compare a before and after frame side by side and be honest about the result.

## Reshoot advice (say it plainly when it applies)

A reshoot looks clearly better when: YAVG < 45; faces are noisy or smeared after denoising;
highlights are blown (a window behind them); the image is out of focus; or the audio is
echoey or clipped. Tip to pass on: face a window or a lamp, camera at eye level, phone mic
close, a quiet soft room.
