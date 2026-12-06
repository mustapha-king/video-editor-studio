"""Shared helpers for the video-editor scripts."""
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
CLOUD_MARKERS = ("icloud", "iclouddrive", "dropbox", "onedrive", "google drive", "googledrive", "box sync")
WORK_ROOT = Path.home() / "VideoWork"


def die(msg):
    print(f"ERROR: {msg}", file=sys.stderr)
    sys.exit(1)


def need(tool):
    if not shutil.which(tool):
        die(f"{tool} is not on PATH. Install it first (see the video-editor skill).")


def is_cloud_path(p):
    s = str(Path(p).resolve()).lower().replace("\\", "/")
    return any(m in s for m in CLOUD_MARKERS)


def run(cmd, cwd=None, quiet=False):
    if not quiet:
        print("+ " + " ".join(str(c) for c in cmd), flush=True)
    r = subprocess.run([str(c) for c in cmd], cwd=cwd, capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    if r.returncode != 0:
        print(r.stderr[-4000:], file=sys.stderr)
        die(f"command failed ({r.returncode}): {cmd[0]}")
    return r


def ffprobe_json(path):
    need("ffprobe")
    r = run(["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", path], quiet=True)
    return json.loads(r.stdout)


def load_json(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def save_json(p, data):
    with open(p, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def work_dir(arg):
    w = Path(arg).expanduser().resolve()
    if not (w / "job.json").exists():
        die(f"{w} is not a work folder (no job.json). Run prepare.py first.")
    return w


def next_free(path):
    """Never overwrite: name.mp4 -> name_v2.mp4 -> name_v3.mp4 ..."""
    path = Path(path)
    if not path.exists():
        return path
    i = 2
    while True:
        cand = path.with_name(f"{path.stem}_v{i}{path.suffix}")
        if not cand.exists():
            return cand
        i += 1


def brand(channel=None):
    b = load_json(SKILL_DIR / "brand.json")
    cid = channel or b.get("active")
    ch = b.get("channels", {}).get(cid) if cid else None
    return cid, ch
