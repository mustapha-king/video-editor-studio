"""Find retakes and long pauses; write the keep-list and the re-timed words.

usage: python plan_cuts.py <work> [--max-pause 0.5] [--pad 0.12] [--range S-E]
         [--keep-line N] [--drop-line N] [--drop-time S-E] [--no-retakes] [--out cuts.json]

Writes <out> (keep ranges), <out stem>_words.json (words on the NEW timeline, for captions)
and <out stem>_report.txt (every line with its id, retakes marked). Re-run with --keep-line /
--drop-line / --drop-time to override; never hand-edit the JSON (the word timings must match).
"""
import argparse
import difflib
import re

from common import die, load_json, save_json, work_dir


def norm(t):
    return re.sub(r"[^\w']+", "", t.lower().replace("’", "'"))


def span(s):
    a, b = s.split("-")
    return float(a), float(b)


def build_lines(words, gap=0.35):
    lines, cur = [], []
    for i, w in enumerate(words):
        if cur and (w["start"] - words[i - 1]["end"] > gap or re.search(r"[.?!]$", words[i - 1]["w"])):
            lines.append(cur)
            cur = []
        cur.append(i)
    if cur:
        lines.append(cur)
    return lines


def find_retakes(words, lines, window=45.0):
    toks = [[norm(words[i]["w"]) for i in ln if norm(words[i]["w"])] for ln in lines]
    drop = {}
    for i in range(len(lines)):
        a = toks[i]
        if len(a) < 2:
            continue
        t_end = words[lines[i][-1]]["end"]
        for j in range(i + 1, len(lines)):
            if words[lines[j][0]]["start"] - t_end > window:
                break
            b = toks[j]
            if len(b) < 2:
                continue
            same_start = len(a) >= 3 and len(b) >= 3 and a[:3] == b[:3]
            sim = difflib.SequenceMatcher(None, a[:8], b[:8]).ratio() if len(a) >= 4 else 0
            prefix = len(a) < len(b) and b[:len(a)] == a  # a was abandoned half way
            if same_start or prefix or sim >= 0.75:
                drop[i] = j
                break
    return drop


REDO_CUES = [
    "let's redo that", "lets redo that", "let me redo that", "let me redo", "redo that",
    "let me start again", "let me start over", "let's start again", "let's start over",
    "start again", "start over", "let me try that again", "let me say that again",
    "scratch that", "cut that", "take two",
]


def find_redo_cues(words, lines):
    """Spoken retake cues ('let's redo that'): drop the cue line and the flubbed line before it."""
    drop = {}
    for li, ln in enumerate(lines):
        text = " " + " ".join(norm(words[i]["w"]) for i in ln) + " "
        cue = next((c for c in REDO_CUES if f" {c} " in text), None)
        if not cue:
            continue
        drop[li] = f'says "{cue}"'
        if li > 0 and len(ln) <= len(cue.split()) + 4:  # the cue stands alone: the line before is the bad take
            drop.setdefault(li - 1, f'flubbed take before "{cue}" (line {li})')
    return drop


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("work")
    ap.add_argument("--max-pause", type=float, default=0.5)
    ap.add_argument("--pad", type=float, default=0.12)
    ap.add_argument("--range")
    ap.add_argument("--keep-line", type=int, action="append", default=[])
    ap.add_argument("--drop-line", type=int, action="append", default=[])
    ap.add_argument("--drop-time", action="append", default=[])
    ap.add_argument("--no-retakes", action="store_true")
    ap.add_argument("--out", default="cuts.json")
    a = ap.parse_args()

    w = work_dir(a.work)
    data = load_json(w / "words.json")
    probe = load_json(w / "probe.json")
    dur = probe["duration"]
    words = data["words"]
    if a.range:
        s, e = span(a.range)
        words = [x for x in words if x["start"] >= s and x["end"] <= e]
    if not words:
        die("no words in range")

    lines = build_lines(words)
    retakes = {} if a.no_retakes else find_retakes(words, lines)
    cues = {} if a.no_retakes else find_redo_cues(words, lines)
    for n in a.keep_line:
        retakes.pop(n, None)
        cues.pop(n, None)
    dropped_lines = set(retakes) | set(cues) | set(a.drop_line)
    drop_times = [span(x) for x in a.drop_time]

    keep_idx = []
    for li, ln in enumerate(lines):
        if li in dropped_lines:
            continue
        for i in ln:
            mid = (words[i]["start"] + words[i]["end"]) / 2
            if any(s <= mid <= e for s, e in drop_times):
                continue
            keep_idx.append(i)
    if not keep_idx:
        die("everything was dropped")

    # Group kept words into ranges: a new range when a pause is too long or words were removed between.
    groups, cur = [], [keep_idx[0]]
    for prev, i in zip(keep_idx, keep_idx[1:]):
        if i != prev + 1 or words[i]["start"] - words[prev]["end"] > a.max_pause:
            groups.append(cur)
            cur = [i]
        else:
            cur.append(i)
    groups.append(cur)

    keep = []
    for g in groups:
        first, last = g[0], g[-1]
        lo = words[first - 1]["end"] if first > 0 else 0.0
        hi = words[last + 1]["start"] if last + 1 < len(words) else dur
        s = max(words[first]["start"] - a.pad, lo, 0.0)
        e = min(words[last]["end"] + a.pad, hi, dur)
        if keep and s <= keep[-1][1]:
            keep[-1][1] = e
        else:
            keep.append([round(s, 3), round(e, 3)])

    # Re-time kept words onto the new timeline.
    new_words, offset_map, t = [], [], 0.0
    for s, e in keep:
        offset_map.append((s, e, t))
        t += e - s
    for i in keep_idx:
        x = words[i]
        for s, e, base in offset_map:
            if s - 1e-6 <= x["start"] <= e + 1e-6:
                new_words.append({**x, "start": round(base + x["start"] - s, 3),
                                  "end": round(min(base + x["end"] - s, base + e - s), 3)})
                break

    out = w / a.out
    stem = out.stem
    save_json(out, {"keep": keep, "duration_before": dur, "duration_after": round(t, 3),
                    "params": vars(a), "dropped_lines": sorted(dropped_lines)})
    save_json(w / f"{stem}_words.json", {"words": new_words})

    rep = [f"Before {dur:.1f}s  ->  after {t:.1f}s  ({len(keep)} pieces, max pause {a.max_pause}s, pad {a.pad}s)", ""]
    for li, ln in enumerate(lines):
        text = " ".join(words[i]["w"] for i in ln)
        tag = ""
        if li in retakes:
            tag = f"  <-- RETAKE, dropped (redone in line {retakes[li]}; keep it with --keep-line {li})"
        elif li in cues:
            tag = f"  <-- REDO CUE, dropped ({cues[li]}; keep it with --keep-line {li})"
        elif li in a.drop_line:
            tag = "  <-- dropped by --drop-line"
        rep.append(f"[{li:3d}] {words[ln[0]]['start']:7.2f}s  {text}{tag}")
    (w / f"{stem}_report.txt").write_text("\n".join(rep) + "\n", encoding="utf-8")
    print("\n".join(rep[:1]))
    print(f"Retakes dropped: {len(retakes)}  -> {out.name}, {stem}_words.json, {stem}_report.txt")
    for li, j in retakes.items():
        print(f"  line {li} -> kept line {j}: " + " ".join(words[i]['w'] for i in lines[li]))
    print(f"Redo cues dropped: {len(cues)}")
    for li, why in sorted(cues.items()):
        print(f"  line {li} ({why}): " + " ".join(words[i]['w'] for i in lines[li]))


if __name__ == "__main__":
    main()
