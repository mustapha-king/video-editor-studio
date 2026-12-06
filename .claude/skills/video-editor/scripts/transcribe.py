"""Whisper word-level transcription.

usage: python transcribe.py <work folder> [--model small] [--language en]
       python transcribe.py --file <any video/audio> [--out words.json]   (e.g. to verify a final)
"""
import argparse
import os
import tempfile
from pathlib import Path

from common import die, need, run, save_json, work_dir


def transcribe(audio, model_name, language):
    try:
        import whisper
    except ImportError:
        die("openai-whisper is not installed: python -m pip install -U openai-whisper")
    print(f"Loading Whisper '{model_name}' (first run downloads it)...", flush=True)
    model = whisper.load_model(model_name)
    res = model.transcribe(str(audio), word_timestamps=True, language=language,
                           condition_on_previous_text=False, fp16=False, verbose=False)
    words, segments = [], []
    for s in res["segments"]:
        segments.append({"start": round(s["start"], 3), "end": round(s["end"], 3), "text": s["text"].strip()})
        for w in s.get("words", []):
            t = w["word"].strip()
            if t:
                words.append({"w": t, "start": round(w["start"], 3), "end": round(w["end"], 3),
                              "p": round(w.get("probability", 1.0), 3)})
    return {"language": res.get("language"), "words": words, "segments": segments}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("work", nargs="?")
    ap.add_argument("--file")
    ap.add_argument("--out")
    ap.add_argument("--model", default="small")
    ap.add_argument("--language", default=None)
    a = ap.parse_args()

    if a.file:
        need("ffmpeg")
        src = Path(a.file).expanduser().resolve()
        tmp = Path(tempfile.mkdtemp()) / "a16k.wav"
        run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", src, "-vn", "-ac", "1", "-ar", "16000", tmp], quiet=True)
        data = transcribe(tmp, a.model, a.language)
        out = Path(a.out) if a.out else src.with_suffix(".words.json")
        save_json(out, data)
        print(f"{len(data['words'])} words -> {out}")
        print(" ".join(w["w"] for w in data["words"]))
        os.remove(tmp)
        return

    if not a.work:
        die("give a work folder or --file")
    w = work_dir(a.work)
    audio = w / "audio16k.wav"
    if not audio.exists():
        die("no audio16k.wav in the work folder")
    data = transcribe(audio, a.model, a.language)
    save_json(w / "words.json", data)
    with open(w / "transcript.txt", "w", encoding="utf-8") as f:
        for s in data["segments"]:
            f.write(f"[{s['start']:7.2f} - {s['end']:7.2f}] {s['text']}\n")
    low = [x for x in data["words"] if x["p"] < 0.4]
    print(f"{len(data['words'])} words, language {data['language']} -> words.json, transcript.txt")
    if low:
        print("Low-confidence words (check names/numbers by hand):")
        print("  " + ", ".join(f"{x['w']}@{x['start']:.1f}s" for x in low[:40]))


if __name__ == "__main__":
    main()
