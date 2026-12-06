"""Clean and strengthen a voice: noise reduction, background-noise reduction, voice enhancement,
volume increase. Works on its own or inside apply_cuts.py (`--denoise`, `--voice`, `--gain-db`).

usage: python enhance_audio.py <in.mp4|wav> [--out out.mp4] [--denoise off|light|standard|strong]
         [--voice off|natural|bright] [--gain-db 0] [--level -14] [--no-level] [--report]

What each option does (all free FFmpeg filters, nothing is uploaded):

--denoise   steady hiss, fan, AC, traffic hum and room tone are reduced; speech is kept.
            light     : rumble + hiss trimmed (high-pass 80 Hz, gentle FFT denoise)
            standard  : FFT denoise with noise tracking + noise gate between phrases  (default pick)
            strong    : standard + non-local-means denoise + tighter gate (can sound slightly processed)
--voice     natural   : remove low mud, add presence and air, de-ess, even out loudness
            bright    : natural + a little more presence for dull phone mics
--gain-db   extra manual gain in dB before levelling (quiet recording: try 6)
--level     final loudness target (LUFS); -14 is the platform standard, -12 is louder (risk of distortion)

Order is always: rumble filter -> denoise -> voice EQ/de-ess/compress -> manual gain -> limiter -> levelling.
--report prints the noise floor (quiet-moment level) and speech level before and after, so the
result is measured, not guessed. It cannot replace listening once: ask the director to listen.
"""
import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import die, ffprobe_json, need, next_free, run  # noqa: E402

DENOISE = {   # (highpass Hz, [denoise passes as nr dB], gate range or None)
    "off": (None, [], None),
    "light": (80, [10], None),
    "standard": (80, [16], 0.25),
    "strong": (90, [22, 12], 0.10),
}
VOICE = {
    "off": [],
    "natural": ["equalizer=f=220:t=q:w=1.0:g=-2.0",       # clear low-mid mud
                "equalizer=f=3200:t=q:w=1.2:g=2.5",       # presence / clarity
                "highshelf=f=9000:g=1.2",                 # air
                "deesser=i=0.35:m=0.5:f=0.5",
                "acompressor=threshold=0.12:ratio=2:attack=10:release=200:knee=6"],
    "bright": ["equalizer=f=200:t=q:w=1.0:g=-2.5",
               "equalizer=f=3000:t=q:w=1.2:g=3.5",
               "equalizer=f=5500:t=q:w=1.0:g=1.5",
               "highshelf=f=9000:g=1.8",
               "deesser=i=0.4:m=0.5:f=0.5",
               "acompressor=threshold=0.12:ratio=2.2:attack=10:release=200:knee=6"],
}


def audio_chain(denoise="off", voice="off", gain_db=0.0, floor_db=None):
    """One ffmpeg audio filter string ('' if nothing to do).

    Order matters (tested): rumble + denoise, voice EQ + de-ess + gentle compression, THEN the gate
    (the compressor lifts quiet noise, so the gate must come after it), manual gain, limiter.
    floor_db = measured noise floor of the source; the gate opens about 9 dB above it, so a quiet
    speaker is never clipped.
    """
    hp, passes, gate_range = DENOISE[denoise]
    fl = -48.0 if floor_db is None else floor_db
    nf = int(min(max(fl - 4, -80), -20))       # tell the denoiser how loud this room really is
    pre = ([f"highpass=f={hp}"] if hp else []) + [f"afftdn=nr={nr}:nf={nf}:tn=1" for nr in passes]
    f = list(pre) + list(VOICE[voice])
    if gate_range:
        thr = min(max(10 ** ((fl + 9.0) / 20), 0.002), 0.05)
        f.append(f"agate=threshold={thr:.4f}:ratio=3:attack=5:release=180:range={gate_range}")
    if gain_db:
        f.append(f"volume={gain_db:.1f}dB")
    if f:
        f.append("alimiter=limit=0.95:attack=3:release=60:level=false")
    return ",".join(f)


def stats(path):
    """Noise floor (median of the quietest 20% of 50 ms blocks), speech level (loudest 20%), in dBFS."""
    import numpy as np
    import subprocess
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
                         capture_output=True).stdout
    x = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768
    if len(x) < 16000:
        return None
    blk = 800
    n = len(x) // blk
    rms = np.sqrt((x[:n * blk].reshape(n, blk) ** 2).mean(axis=1) + 1e-12)
    db = np.sort(20 * np.log10(rms))
    k = max(n // 5, 1)
    floor, speech = float(np.median(db[:k])), float(np.median(db[-k:]))
    # high-frequency hiss: share of energy above 6 kHz in the quiet blocks
    return dict(noise_floor_db=round(floor, 1), speech_db=round(speech, 1), snr_db=round(speech - floor, 1))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("--out")
    ap.add_argument("--denoise", default="standard", choices=list(DENOISE))
    ap.add_argument("--voice", default="natural", choices=list(VOICE))
    ap.add_argument("--gain-db", type=float, default=0.0)
    ap.add_argument("--level", type=float, default=-14.0)
    ap.add_argument("--no-level", action="store_true")
    ap.add_argument("--report", action="store_true")
    a = ap.parse_args()
    need("ffmpeg")
    src = Path(a.src).expanduser().resolve()
    if not src.exists():
        die(f"not found: {src}")
    info = ffprobe_json(str(src))
    if not any(s["codec_type"] == "audio" for s in info["streams"]):
        die("the file has no audio")
    has_video = any(s["codec_type"] == "video" for s in info["streams"])
    out = Path(a.out) if a.out else next_free(src.with_name(src.stem + "_clean" + (src.suffix if has_video else ".wav")))
    if out.resolve() == src:
        die("refusing to overwrite the input")
    before = stats(src)
    chain = audio_chain(a.denoise, a.voice, a.gain_db, before["noise_floor_db"] if before else None)
    tmp = out if a.no_level else out.with_name(out.stem + "_pre" + out.suffix)
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(src)]
    if has_video:
        cmd += ["-map", "0:v:0", "-c:v", "copy"]
    cmd += ["-map", "0:a:0"]
    if chain:
        cmd += ["-af", chain]
    cmd += ["-c:a", "aac", "-b:a", "320k", "-ar", "48000", "-ac", "2", "-movflags", "+faststart", str(tmp)] if out.suffix.lower() != ".wav" \
        else ["-ar", "48000", str(tmp)]
    print(f"Filter chain: {chain or '(none)'}")
    run(cmd)
    if not a.no_level and out.suffix.lower() != ".wav":
        from level import level
        level(tmp, out, a.level, -1.0)
        tmp.unlink(missing_ok=True)
    if a.report:
        b, f = before, stats(out)
        print("\nMeasured (dBFS; the quiet floor should drop, speech should stay):")
        print(f"  before: {b}")
        print(f"  after : {f}")
    print(f"\nSaved: {out}")


if __name__ == "__main__":
    main()
