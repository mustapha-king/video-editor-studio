"""Copy the original into a work folder (never touching it), probe it, extract audio for Whisper.

usage: python prepare.py "<original>" [--name NAME] [--work-root DIR]
"""
import argparse
import datetime
import re
import shutil
from pathlib import Path

from common import (WORK_ROOT, die, ffprobe_json, is_cloud_path, need, run, save_json)


def brightness_and_noise(src, duration):
    """Average luma (0-255) and a rough temporal-noise figure over ~10 sampled frames."""
    step = max(duration / 10.0, 0.5)
    r = run(["ffmpeg", "-hide_banner", "-i", src, "-vf",
             f"fps=1/{step:.3f},scale=320:-2,signalstats,metadata=print:file=-",
             "-an", "-f", "null", "-"], quiet=True)
    yavg = [float(m.group(1)) for m in re.finditer(r"signalstats\.YAVG=([\d.]+)", r.stdout)]
    # Noise: mean absolute difference between a frame and a lightly blurred copy, on 2 s of
    # consecutive frames from the middle. ~<2 clean, 2-4 some grain, >4 grainy.
    mid = max(duration / 2 - 1, 0)
    r2 = run(["ffmpeg", "-hide_banner", "-ss", f"{mid:.2f}", "-t", "2", "-i", src, "-filter_complex",
              "[0:v]scale=640:-2,format=gray,split[a][b];[b]gblur=sigma=1.2[bb];"
              "[a][bb]blend=all_mode=difference,signalstats,metadata=print:file=-",
              "-an", "-f", "null", "-"], quiet=True)
    noise = [float(m.group(1)) for m in re.finditer(r"signalstats\.YAVG=([\d.]+)", r2.stdout)]
    avg = lambda xs: round(sum(xs) / len(xs), 2) if xs else None
    return avg(yavg), avg(noise)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("original")
    ap.add_argument("--name")
    ap.add_argument("--work-root", default=str(WORK_ROOT))
    a = ap.parse_args()
    need("ffmpeg")

    orig = Path(a.original).expanduser().resolve()
    if not orig.is_file():
        die(f"not found: {orig}")
    root = Path(a.work_root).expanduser().resolve()
    if is_cloud_path(root):
        die(f"work folder {root} is inside a cloud-synced folder. Pick one outside iCloud/Dropbox/OneDrive.")

    name = a.name or re.sub(r"[^\w-]+", "-", orig.stem).strip("-").lower()
    work = root / f"{name}-{datetime.date.today():%Y%m%d}"
    i = 2
    while work.exists():
        work = root / f"{name}-{datetime.date.today():%Y%m%d}-{i}"
        i += 1
    (work / "source").mkdir(parents=True)

    copy = work / "source" / orig.name
    shutil.copy2(orig, copy)  # read-only use of the original; all work happens on the copy
    if copy.stat().st_size != orig.stat().st_size:
        die("copy size mismatch")

    info = ffprobe_json(str(copy))
    v = next((s for s in info["streams"] if s["codec_type"] == "video"), None)
    au = next((s for s in info["streams"] if s["codec_type"] == "audio"), None)
    dur = float(info["format"].get("duration", 0))
    probe = {"duration": round(dur, 3), "size_mb": round(copy.stat().st_size / 1e6, 1)}
    warnings = []
    if v:
        num, den = (v.get("avg_frame_rate") or "0/1").split("/")
        fps = float(num) / float(den) if float(den) else 0
        rnum, rden = (v.get("r_frame_rate") or "0/1").split("/")
        rfps = float(rnum) / float(rden) if float(rden) else 0
        rot = 0
        for sd in v.get("side_data_list", []) or []:
            if "rotation" in sd:
                rot = int(sd["rotation"])
        w, h = v["width"], v["height"]
        if abs(rot) in (90, 270):
            w, h = h, w
        probe.update(width=w, height=h, fps=round(fps, 3), codec=v.get("codec_name"),
                     pix_fmt=v.get("pix_fmt"), rotation=rot)
        if rfps and fps and abs(rfps - fps) > 0.5:
            warnings.append("variable frame rate (phone recording?): export will be made constant")
        yavg, tout = brightness_and_noise(str(copy), dur)
        probe.update(yavg=yavg, noise=tout)
        if yavg is not None and yavg < 60:
            warnings.append(f"dark footage (YAVG {yavg}); see reference/export.md light recipes"
                            + ("; consider recommending a reshoot" if yavg < 45 else ""))
    else:
        warnings.append("no video stream")
    if au:
        probe.update(audio_codec=au.get("codec_name"), sample_rate=int(au.get("sample_rate", 0)),
                     channels=au.get("channels"))
        run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", copy, "-vn", "-ac", "1",
             "-ar", "16000", work / "audio16k.wav"], quiet=True)
    else:
        warnings.append("no audio stream: nothing to transcribe")

    probe["warnings"] = warnings
    save_json(work / "probe.json", probe)
    save_json(work / "job.json", {"original": str(orig), "source": str(copy),
                                  "original_dir": str(orig.parent), "name": name,
                                  "original_in_cloud": is_cloud_path(orig)})
    print(f"\nWork folder: {work}")
    for k, val in probe.items():
        if k != "warnings":
            print(f"  {k}: {val}")
    for wmsg in warnings:
        print(f"  WARNING: {wmsg}")
    print(f"\nOriginal left untouched: {orig}")


if __name__ == "__main__":
    main()
