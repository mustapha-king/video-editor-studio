"""Cut, reframe, grade, caption, level and export; saves next to the original with a new name.

usage: python apply_cuts.py <work> [--cuts cuts.json] [--platform reels|tiktok|stories|square]
         [--focus-x 0.5] [--captions captions.ass] [--vf "eq=gamma=1.2"] [--crf 17] [--codec h264|hevc]
         [--level -14 | --no-level] [--voice-segments "ai:0-10,real:10-40"] [--suffix edit]
         [--dest DIR] [--part N]
         [--denoise off|light|standard|strong] [--voice off|natural|bright] [--gain-db 0]
         [--video-denoise light|heavy] [--grade warm|subtle|neutral]

Sound: --denoise (background noise), --voice (clarity, de-ess, even loudness), --gain-db (manual
volume increase), --level (final loudness; -14 default, -12 louder). Picture: --video-denoise
(grain), --grade (colour). See enhance_audio.py and reference/export.md.

--voice-segments use the NEW (cut) timeline. Without --cuts the whole file is used.
"""
import argparse
from pathlib import Path

import shutil

from common import SKILL_DIR, brand, die, ffprobe_json, load_json, need, next_free, run, work_dir
from level import level
from enhance_audio import audio_chain, stats

GRADES = {
    "warm": "eq=contrast=1.10:saturation=1.18:gamma=0.97,colorbalance=rs=0.05:gs=-0.01:bs=-0.03:rm=0.02:bm=-0.02,curves=all='0/0 0.12/0.08 0.5/0.52 0.9/0.93 1/0.98'",
    "subtle": "eq=contrast=1.06:saturation=1.10:gamma=0.98,colorbalance=rs=0.03:bs=-0.02,curves=all='0/0 0.12/0.09 0.5/0.51 1/0.99'",
    "neutral": "eq=contrast=1.05:saturation=1.05",
}
VDENOISE = {"light": "hqdn3d=2:1.5:3:3", "heavy": "nlmeans=s=3:p=7:r=15"}

TARGETS = {"reels": (1080, 1920), "tiktok": (1080, 1920), "stories": (1080, 1920),
           "square": (1080, 1080)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("work")
    ap.add_argument("--cuts", default="cuts.json")
    ap.add_argument("--platform", default="reels", choices=sorted(TARGETS) + ["source"])
    ap.add_argument("--focus-x", type=float, default=0.5)
    ap.add_argument("--captions")
    ap.add_argument("--vf")
    ap.add_argument("--crf", type=int, default=17)
    ap.add_argument("--codec", default="h264", choices=["h264", "hevc"])
    ap.add_argument("--level", type=float, default=-14.0)
    ap.add_argument("--no-level", action="store_true")
    ap.add_argument("--voice-segments")
    ap.add_argument("--suffix", default="edit")
    ap.add_argument("--dest")
    ap.add_argument("--part", type=int)
    ap.add_argument("--denoise", default="off", choices=["off", "light", "standard", "strong"])
    ap.add_argument("--voice", default="off", choices=["off", "natural", "bright"])
    ap.add_argument("--gain-db", type=float, default=0.0)
    ap.add_argument("--video-denoise", choices=list(VDENOISE))
    ap.add_argument("--grade", choices=list(GRADES))
    a = ap.parse_args()
    need("ffmpeg")

    w = work_dir(a.work)
    job = load_json(w / "job.json")
    probe = load_json(w / "probe.json")
    src = job["source"]
    cuts_path = w / a.cuts
    keep = load_json(cuts_path)["keep"] if cuts_path.exists() else [[0.0, probe["duration"]]]
    if not cuts_path.exists():
        print(f"(no {a.cuts}: using the whole file)")
    has_audio = "audio_codec" in probe
    fps = probe.get("fps") or 30
    if fps > 61:
        fps = 60

    chains, cat_in = [], []
    for i, (s, e) in enumerate(keep):
        chains.append(f"[0:v]trim=start={s:.3f}:end={e:.3f},setpts=PTS-STARTPTS[v{i}]")
        cat_in.append(f"[v{i}]")
        if has_audio:
            d = e - s
            fd = min(0.008, d / 4)
            chains.append(f"[0:a]atrim=start={s:.3f}:end={e:.3f},asetpts=PTS-STARTPTS,"
                          f"afade=t=in:d={fd:.3f},afade=t=out:st={d - fd:.3f}:d={fd:.3f}[a{i}]")
            cat_in.append(f"[a{i}]")
    n = len(keep)
    chains.append("".join(cat_in) + f"concat=n={n}:v=1:a={1 if has_audio else 0}[vc]" + ("[ac]" if has_audio else ""))
    amap = "[ac]"
    if has_audio and (a.denoise != "off" or a.voice != "off" or a.gain_db):
        sst = stats(src)
        floor = sst["noise_floor_db"] if sst else None
        ach = audio_chain(a.denoise, a.voice, a.gain_db, floor)
        chains.append(f"[ac]{ach}[acx]")
        amap = "[acx]"
        print(f"Sound clean-up: denoise={a.denoise}, voice={a.voice}, gain={a.gain_db} dB (source noise floor {floor} dB)")

    post = [f"fps={fps}"]
    if a.video_denoise:
        post.append(VDENOISE[a.video_denoise])
    if a.grade:
        post.append(GRADES[a.grade])
    if a.vf:
        post.append(a.vf)
    W0, H0 = probe["width"], probe["height"]
    warn = []
    if a.platform in TARGETS:
        W, H = TARGETS[a.platform]
        fx = min(max(a.focus_x, 0.0), 1.0)
        if W0 / H0 > W / H + 0.01:      # too wide: crop width
            post.append(f"crop=trunc(ih*{W}/{H}/2)*2:ih:(iw-trunc(ih*{W}/{H}/2)*2)*{fx}:0")
            eff = (H0 * W / H, H0)
        elif W0 / H0 < W / H - 0.01:    # too tall: crop height, keep the top-third area
            post.append(f"crop=iw:trunc(iw*{H}/{W}/2)*2:0:(ih-trunc(iw*{H}/{W}/2)*2)*0.3")
            eff = (W0, W0 * H / W)
        else:
            eff = (W0, H0)
        if eff[0] < W * 0.95:
            warn.append(f"upscaling {int(eff[0])}x{int(eff[1])} to {W}x{H}: softer than a native recording")
        post.append(f"scale={W}:{H}:flags=lanczos,setsar=1")
    else:
        W, H = W0, H0
    sub_cwd = None
    if a.captions:
        cap = (w / a.captions)
        if not cap.exists():
            die(f"captions file not found: {cap}")
        sub = f"subtitles=filename='{cap.name}'"
        _, ch = brand()
        fdir = (ch or {}).get("fontsdir")
        if fdir:
            fdir = Path(fdir).expanduser()
            if not fdir.is_absolute():
                fdir = SKILL_DIR / fdir
            if fdir.is_dir():  # copy brand fonts next to the captions: relative path, no escaping
                local = cap.parent / "fonts"
                local.mkdir(exist_ok=True)
                for f in fdir.iterdir():
                    if f.suffix.lower() in (".ttf", ".otf"):
                        shutil.copy2(f, local / f.name)
                sub += ":fontsdir=fonts"
            else:
                warn.append(f"brand fontsdir not found: {fdir} (captions fall back to a system font)")
        post.append(sub)
        sub_cwd = str(cap.parent)  # relative filename avoids Windows drive-letter escaping
    post.append("format=yuv420p")
    chains.append("[vc]" + ",".join(post) + "[vout]")

    graph = w / "filter_graph.txt"
    graph.write_text(";\n".join(chains), encoding="utf-8")
    render = w / "render.mp4"
    vcodec = ["-c:v", "libx264", "-profile:v", "high"] if a.codec == "h264" else ["-c:v", "libx265", "-tag:v", "hvc1"]
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-stats", "-y", "-i", src,
           "-/filter_complex", str(graph), "-map", "[vout]"]
    if has_audio:
        cmd += ["-map", amap, "-c:a", "aac", "-b:a", "320k", "-ar", "48000"]
    cmd += vcodec + ["-crf", str(a.crf), "-preset", "slow", "-movflags", "+faststart", str(render)]
    print(f"Rendering {n} pieces at {W}x{H}, {fps} fps, CRF {a.crf}...")
    run(cmd, cwd=sub_cwd)

    orig = Path(job["original"])
    dest_dir = Path(a.dest).expanduser() if a.dest else orig.parent
    tag = a.platform if a.platform != "source" else "clean"
    part = f"_part{a.part}" if a.part else ""
    final = next_free(dest_dir / f"{orig.stem}_{tag}{part}_{a.suffix}.mp4")
    if final.resolve() == orig.resolve():
        die("refusing to overwrite the original")
    if has_audio and not a.no_level:
        level(render, final, a.level, -1.0, a.voice_segments)
    else:
        shutil.copy2(render, final)
    info = ffprobe_json(str(final))
    v = next(s for s in info["streams"] if s["codec_type"] == "video")
    print(f"\nSaved: {final}\n  {v['width']}x{v['height']}, {float(info['format']['duration']):.2f}s")
    for m in warn:
        print(f"  WARNING: {m}")


if __name__ == "__main__":
    main()
