"""Two-pass loudness levelling, optionally per voice segment.

usage: python level.py <in.mp4> [--out out.mp4] [--target -14] [--tp -1]
         [--segments "ai:0-12.5,real:12.5-48"]

With --segments, every listed piece is levelled on its own to the same target (so a real voice
is never quieter than an AI voice next to it); gaps between pieces are levelled as "other".
The video stream is copied untouched.
"""
import argparse
import json
import re
from pathlib import Path

from common import die, ffprobe_json, need, next_free, run


def measure(src, s, e, target, tp):
    r = run(["ffmpeg", "-hide_banner", "-ss", f"{s:.3f}", "-to", f"{e:.3f}", "-i", src, "-vn",
             "-af", f"loudnorm=I={target}:TP={tp}:LRA=11:print_format=json", "-f", "null", "-"], quiet=True)
    m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", r.stderr, re.S)
    if not m:
        die("could not read loudness measurement")
    return json.loads(m.group(0))


def parse_segments(spec, dur):
    segs = []
    for part in spec.split(","):
        label, rng = part.split(":")
        s, e = (float(x) for x in rng.split("-"))
        segs.append((label.strip(), max(0, s), min(e, dur)))
    segs.sort(key=lambda x: x[1])
    full, t = [], 0.0
    for label, s, e in segs:
        if s > t + 0.05:
            full.append(("other", t, s))
        full.append((label, max(s, t), e))
        t = e
    if t < dur - 0.05:
        full.append(("other", t, dur))
    return [x for x in full if x[2] - x[1] > 0.05]


def _chain(m, target, tp, extra):
    gain = target - float(m["input_i"]) + extra
    if float(m["input_i"]) < -60:  # near-silence: don't pump it up
        return "volume=1"
    if float(m["input_tp"]) + gain <= tp - 0.3:
        return f"volume={gain:.2f}dB"  # clean gain, no processing
    # Gain alone would clip: gentle speech compressor, then gain, then a peak limiter under the
    # ceiling. Correction passes below fix the loudness the compressor takes away.
    lim = 10 ** ((tp - 0.5) / 20)
    return (f"acompressor=threshold=0.125:ratio=3:attack=5:release=120:knee=4,"
            f"volume={gain + 3:.2f}dB,alimiter=limit={lim:.4f}:attack=2:release=60:level=false")


def level(src, out, target=-14.0, tp=-1.0, segments=None, passes=5):
    need("ffmpeg")
    info = ffprobe_json(str(src))
    dur = float(info["format"]["duration"])
    has_video = any(s["codec_type"] == "video" for s in info["streams"])
    segs = parse_segments(segments, dur) if segments else [("all", 0.0, dur)]
    meas = []
    for label, s, e in segs:
        m = measure(str(src), s, e, target, tp)
        meas.append(m)
        print(f"  {label:>6} {s:7.2f}-{e:7.2f}s  measured {m['input_i']} LUFS -> {target}")
    extra = [0.0] * len(segs)
    for p in range(passes):
        chains, labels = [], []
        for n, (label, s, e) in enumerate(segs):
            chains.append(f"[0:a]atrim=start={s:.3f}:end={e:.3f},asetpts=PTS-STARTPTS,"
                          f"{_chain(meas[n], target, tp, extra[n])},aresample=48000[a{n}]")
            labels.append(f"[a{n}]")
        if len(segs) > 1:
            chains.append("".join(labels) + f"concat=n={len(segs)}:v=0:a=1[aout]")
        else:
            chains[0] = chains[0].replace("[a0]", "[aout]")
        cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", src,
               "-filter_complex", ";".join(chains), "-map", "[aout]"]
        if has_video:
            cmd += ["-map", "0:v:0", "-c:v", "copy"]
        cmd += ["-c:a", "aac", "-b:a", "320k", "-ar", "48000", "-ac", "2", "-movflags", "+faststart", out]
        run(cmd, quiet=p > 0)
        worst = 0.0
        for n, (label, s, e) in enumerate(segs):
            if float(meas[n]["input_i"]) < -60:
                continue
            got = float(measure(str(out), s, e, target, tp)["input_i"])
            extra[n] += target - got
            worst = max(worst, abs(target - got))
            print(f"    pass {p + 1}: {label:>6} now {got:.1f} LUFS")
        if worst <= 0.5:
            break
    f = measure(str(out), 0, dur, target, tp)
    print(f"Result: {f['input_i']} LUFS integrated, true peak {f['input_tp']} dBTP -> {out}")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("--out")
    ap.add_argument("--target", type=float, default=-14.0)
    ap.add_argument("--tp", type=float, default=-1.0)
    ap.add_argument("--segments")
    a = ap.parse_args()
    src = Path(a.src).expanduser().resolve()
    out = Path(a.out) if a.out else next_free(src.with_name(src.stem + "_level" + src.suffix))
    if out.resolve() == src:
        die("refusing to overwrite the input")
    level(src, out, a.target, a.tp, a.segments)


if __name__ == "__main__":
    main()
