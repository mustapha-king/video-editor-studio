#!/usr/bin/env python
"""Study a reference video frame by frame and write a plain-language style report.

    python analyze_reference.py "<video>" [--out DIR] [--sheets]

Measures EVERY frame (cuts, motion, brightness, saturation, colour) plus the audio, then writes
`<out>/reference_report.md`, `<out>/reference_report.json` and (with --sheets) labelled contact
sheets you can open and look at. The numbers are the evidence; the look at the frames is the
judgement. Always do both (see reference/reference-style-analysis.md for an example result).

Needs only ffmpeg, numpy and opencv (already installed for this skill).
"""
import argparse
import json
import subprocess
import sys
import wave
from pathlib import Path

import cv2
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import die, need, work_dir  # noqa: E402


def kmeans_colors(px, k=5):
    px = px.astype(np.float32)
    if len(px) < 50:
        return []
    k = min(k, max(1, len(px) // 20))
    crit = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 20, 1.0)
    _, lab, cen = cv2.kmeans(px, k, None, crit, 3, cv2.KMEANS_PP_CENTERS)
    cnt = np.bincount(lab.flatten(), minlength=k) / len(lab)
    return [("#%02X%02X%02X" % tuple(int(c) for c in cen[j][::-1]), round(float(cnt[j]) * 100)) for j in np.argsort(-cnt)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--out", help="output folder (default ~/VideoWork/reference_<name>)")
    ap.add_argument("--sheets", action="store_true", help="also write labelled contact sheets")
    ap.add_argument("--cut-hist", type=float, default=0.28, help="histogram jump that counts as a cut")
    a = ap.parse_args()
    need("ffmpeg")
    v = Path(a.video)
    if not v.exists():
        die(f"not found: {v}")
    out = Path(a.out) if a.out else work_dir("reference_" + v.stem[:24])
    out.mkdir(parents=True, exist_ok=True)

    cap = cv2.VideoCapture(str(v))
    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    W, H = int(cap.get(3)), int(cap.get(4))
    rows, small, prev, prevh, i = [], [], None, None, 0
    while True:
        ok, fr = cap.read()
        if not ok:
            break
        sm = cv2.resize(fr, (116, int(116 * H / W)), interpolation=cv2.INTER_AREA)
        hsv = cv2.cvtColor(sm, cv2.COLOR_BGR2HSV)
        g = cv2.cvtColor(sm, cv2.COLOR_BGR2GRAY)
        h = cv2.calcHist([hsv], [0, 1], None, [18, 8], [0, 180, 0, 256]).flatten()
        h /= h.sum()
        mo = float(np.abs(g.astype(np.int16) - prev.astype(np.int16)).mean()) if prev is not None else 0.0
        hd = float(0.5 * np.abs(h - prevh).sum()) if prevh is not None else 0.0
        rows.append(dict(t=i / fps, luma=float(g.mean()), sat=float(hsv[:, :, 1].mean()), motion=mo, hd=hd,
                         p5=float(np.percentile(g, 5)), p95=float(np.percentile(g, 95)), std=float(g.std())))
        prev, prevh = g, h
        if i % 3 == 0:
            small.append(sm)
        i += 1
    cap.release()
    if not rows:
        die("no frames could be read")
    n = len(rows)
    dur = n / fps
    m = np.array([r["motion"] for r in rows])
    hd = np.array([r["hd"] for r in rows])
    cuts = []
    for k in range(1, n):
        if (hd[k] > a.cut_hist and m[k] > 8) or m[k] > 28:
            if not cuts or k - cuts[-1] > 3:
                cuts.append(k)
    ct = [c / fps for c in cuts]
    shots = np.diff([0] + ct + [dur])
    L = lambda k: np.array([r[k] for r in rows])

    lines = [f"# Reference report: {v.name}", "",
             f"- Size {W}x{H}, {fps:.2f} fps, {n} frames, {dur:.1f} s. Every frame measured.",
             f"- Cuts detected: **{len(cuts)}**. Shot length mean {shots.mean():.2f} s, median {np.median(shots):.2f} s, "
             f"shortest {shots.min():.2f} s, longest {shots.max():.2f} s.",
             f"- Frame-rate of cutting: {len(cuts) / dur * 10:.1f} cuts per 10 s on average.", "",
             "## Pacing by 10 s", "", "| window | cuts | brightness | saturation | motion | black pt | white pt |", "|---|---|---|---|---|---|---|"]
    for s0 in range(0, int(dur) + 1, 10):
        seg = [r for r in rows if s0 <= r["t"] < s0 + 10]
        if seg:
            c = sum(1 for x in ct if s0 <= x < s0 + 10)
            lines.append(f"| {s0}-{min(s0 + 10, int(dur) + 1)} s | {c} | {np.mean([q['luma'] for q in seg]):.0f} | "
                         f"{np.mean([q['sat'] for q in seg]):.0f} | {np.mean([q['motion'] for q in seg]):.1f} | "
                         f"{np.mean([q['p5'] for q in seg]):.0f} | {np.mean([q['p95'] for q in seg]):.0f} |")
    # bursts: 5 s windows with the most cuts
    bursts = []
    for s0 in np.arange(0, max(dur - 5, 0.1), 0.5):
        c = [x for x in ct if s0 <= x < s0 + 5]
        if len(c) >= 8:
            if not bursts or s0 - bursts[-1][1] > 5:
                bursts.append([float(s0), float(s0 + 5), len(c)])
            else:
                bursts[-1][1] = float(s0 + 5)
    lines += ["", "## Fast bursts (8+ cuts inside 5 s)", ""]
    if bursts:
        for b0, b1, _ in bursts:
            cc = [x for x in ct if b0 <= x <= b1]
            d = np.diff(cc) if len(cc) > 1 else [0]
            lines.append(f"- {b0:.1f}-{b1:.1f} s: {len(cc)} cuts, average shot {np.mean(d):.2f} s ({np.mean(d) * fps:.1f} frames)")
    else:
        lines.append("- none")
    holds = [(ct[k], ct[k + 1]) for k in range(len(ct) - 1) if ct[k + 1] - ct[k] > 8]
    lines += ["", "## Long holds (more than 8 s without a cut)", ""] + [f"- {x:.1f}-{y:.1f} s ({y - x:.0f} s)" for x, y in holds]
    lines += ["", "## Cut times (s)", "", ", ".join(f"{x:.2f}" for x in ct)]

    lines += ["", "## Grade", "",
              f"- Average brightness {L('luma').mean():.0f}/255, saturation {L('sat').mean():.0f}/255, contrast (std) {L('std').mean():.0f}.",
              f"- Black point (darkest 5%) averages {L('p5').mean():.0f}; white point (brightest 5%) averages {L('p95').mean():.0f}.",
              f"- Near-black frames: {100 * (L('luma') < 25).mean():.1f} %. Near-white frames: {100 * (L('luma') > 230).mean():.1f} %."]
    px = np.concatenate([f.reshape(-1, 3) for f in small[::2]])[::7]
    dom = kmeans_colors(px, 8)
    lines += ["", "Dominant colours (whole video): " + ", ".join(f"`{c}` {p}%" for c, p in dom)]
    lines += ["", "| window | dominant colours |", "|---|---|"]
    for s0 in range(0, int(dur), 10):
        fs = [small[j] for j in range(len(small)) if s0 <= j * 3 / fps < s0 + 10]
        if fs:
            cols = kmeans_colors(np.concatenate([f.reshape(-1, 3) for f in fs])[::7], 5)
            lines.append(f"| {s0}-{s0 + 10} s | " + ", ".join(f"`{c}` {p}%" for c, p in cols) + " |")
    # saturated accent colours across the video
    acc = []
    for f in small[::4]:
        hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV)
        mk = (hsv[:, :, 1] > 140) & (hsv[:, :, 2] > 110)
        if mk.sum() > 40:
            acc.append(f[mk])
    if acc:
        lines += ["", "Bright accent colours (saturated pixels only): " +
                  ", ".join(f"`{c}` {p}%" for c, p in kmeans_colors(np.concatenate(acc)[::5], 6))]

    # flashes / dips
    d = np.abs(np.diff(L("luma")))
    fl = [(k + 1) / fps for k in range(len(d)) if d[k] > 25 and hd[k + 1] < a.cut_hist]
    lines += ["", "## Flashes, dips and glitches (brightness jumps without a cut)", "", ", ".join(f"{x:.2f} s" for x in fl) or "none"]

    # audio
    wav = out / "ref_audio.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(v), "-vn", "-ac", "1", "-ar", "16000", str(wav)])
    if wav.exists() and wav.stat().st_size > 1000:
        with wave.open(str(wav)) as w:
            x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
        hop = 160
        rms = np.array([np.sqrt((x[k:k + 480] ** 2).mean() + 1e-12) for k in range(0, len(x) - 480, hop)])
        db = 20 * np.log10(rms + 1e-9)
        lines += ["", "## Audio", "",
                  f"- Level: mean {db.mean():.1f} dB, quietest 10 % {np.percentile(db, 10):.1f} dB, loudest 10 % {np.percentile(db, 90):.1f} dB.",
                  f"- Near-silence (below -45 dB): {100 * (db < -45).mean():.1f} % of the time.",
                  "- A constant music bed shows as a high quiet-floor (quietest 10 % above about -35 dB). Sound effects are short "
                  "loud jumps; speech syllables look the same, so listen to confirm.",
                  ]
        wav.unlink()
    lines += ["", "## Next step", "",
              "Open the contact sheets (`--sheets`) and describe, for each section: what is on screen, which effect is used, "
              "which transition joins it to the next shot, and where text appears. Then fill in the style notes."]
    (out / "reference_report.md").write_text("\n".join(lines), encoding="utf-8")
    (out / "reference_report.json").write_text(json.dumps(dict(file=str(v), fps=fps, frames=n, cuts=ct, bursts=bursts), indent=1), encoding="utf-8")

    if a.sheets:
        want = {}
        step = max(int(fps / 3), 1)
        cap = cv2.VideoCapture(str(v))
        # denser sampling inside bursts
        dense = set()
        for b0, b1, _ in bursts:
            dense.update(range(int(b0 * fps), int(b1 * fps), 4))
        base = set(range(0, n, int(fps * 1.0) if not bursts else int(fps / 3)))
        pick = sorted(base | dense)
        i = 0
        frames = {}
        while True:
            ok, fr = cap.read()
            if not ok:
                break
            if i in pick:
                frames[i] = cv2.resize(fr, (232, int(232 * H / W)))
            i += 1
        cap.release()
        idx = sorted(frames)
        for s in range(0, len(idx), 24):
            cells = []
            for f in idx[s:s + 24]:
                im = frames[f].copy()
                cv2.rectangle(im, (0, 0), (92, 20), (0, 0, 0), -1)
                cv2.putText(im, "%.2fs" % (f / fps), (3, 15), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 1)
                cells.append(im)
            while len(cells) % 6:
                cells.append(np.zeros_like(cells[0]))
            img = np.vstack([np.hstack(cells[r:r + 6]) for r in range(0, len(cells), 6)])
            cv2.imwrite(str(out / f"sheet_{s // 24 + 1:02d}.jpg"), img, [cv2.IMWRITE_JPEG_QUALITY, 82])
    print(f"Report: {out / 'reference_report.md'}")


if __name__ == "__main__":
    main()
