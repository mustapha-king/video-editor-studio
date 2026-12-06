"""Add picture slides, price cards and the call-to-action sticker to a talking-head video, mix a few
sound effects, and put the captions back on top. No HyperFrames needed: pure FFmpeg + Pillow.

usage: python add_overlays.py <base.mp4> --work <work folder> --plan plan.json [--assets DIR]
                              [--out FILE] [--crf 18] [--preview SECONDS]

<base.mp4> is the cleaned, cut video WITHOUT captions (run apply_cuts.py without --captions).
Captions come from <work>/captions.ass and are burned last so they sit on top of everything.

While a picture or a price card is on screen, the speaker steps into a round window under it
(the "A-roll recipe" in reference/video-types.md). The call-to-action sticker slides up over the
speaker. Times come from the spoken words (<work>/cuts_words.json), never from guesses.

plan.json
{
  "face":  {"cx": 0.54, "cy": 0.37, "size": 1080},        # where the head is in the frame (0-1), crop size in px
  "captions": "captions.ass",
  "items": [
    {"type": "photo", "file": "hotel.jpg", "label": "HOTELS", "word": "hotels", "nth": 1, "dur": 2.0},
    {"type": "money", "text": "₦3,000", "label": "EACH", "word": "₦3,000", "dur": 2.4, "color": "gold"},
    {"type": "money", "text": "₦ MILLIONS", "label": "", "word": "millions", "dur": 3.0, "color": "red", "strike": true},
    {"type": "cta",   "word": "link", "nth": 1, "dur": 1.8}
  ],
  "sfx": [ {"item": 0, "name": "whoosh", "gain": 0.30}, {"item": 1, "name": "subdrop", "gain": 0.30},
           {"item": 3, "name": "sting",  "gain": 0.22} ]
}
Quick picture runs ("everything you are seeing on my screen"): several photo items one after another,
each with "dur" 0.8-1.0, "anim": false after the first, and "lead" = -(k*dur - 0.08) so each starts
where the last ended. Give an item an "id" and point a sound effect at it with "item": "<id>".
Rules: picture/money windows must not overlap (the script checks). Keep to the director's wishes:
only pictures for things that are named, about three sound effects, no sound on key words.
"""
import argparse
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import SKILL_DIR, brand, die, ffprobe_json, load_json, need, next_free, run  # noqa: E402

W, H = 1080, 1920
CIRCLE_D, CIRCLE_CX, CIRCLE_CY = 380, 540, 1105
BOX = (70, 110, 1010, 840)           # picture / card box on the slide
FONT = SKILL_DIR / "fonts" / "Montserrat-Black.ttf"


def hexrgb(h, a=255):
    h = h.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)


def font(size):
    return ImageFont.truetype(str(FONT), size)


def fit_font(draw, text, max_w, start, minimum=40):
    s = start
    while s > minimum and draw.textlength(text, font=font(s)) > max_w:
        s -= 4
    return font(s)


def rounded_cover(img, size, radius):
    w, h = size
    img = img.convert("RGB")
    sc = max(w / img.width, h / img.height)
    img = img.resize((int(img.width * sc) + 1, int(img.height * sc) + 1), Image.LANCZOS)
    x, y = (img.width - w) // 2, (img.height - h) // 3          # keep the upper part (faces, tops)
    img = img.crop((x, y, x + w, y + h)).convert("RGBA")
    m = Image.new("L", (w * 2, h * 2), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, w * 2 - 1, h * 2 - 1), radius * 2, fill=255)
    img.putalpha(m.resize((w, h), Image.LANCZOS))
    return img


def background(col_top, col_bot):
    bg = Image.new("RGBA", (W, H))
    px = bg.load()
    d = ImageDraw.Draw(bg)
    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)], fill=tuple(int(col_top[i] * (1 - t) + col_bot[i] * t) for i in range(3)) + (255,))
    grid = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    g = ImageDraw.Draw(grid)
    for x in range(0, W, 60):
        g.line([(x, 0), (x, H)], fill=(255, 255, 255, 14), width=2)
    for y in range(0, H, 60):
        g.line([(0, y), (W, y)], fill=(255, 255, 255, 14), width=2)
    return Image.alpha_composite(bg, grid)


def shadow(base, box, radius, blur=26, off=(0, 18), alpha=140):
    sh = Image.new("RGBA", base.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((box[0] + off[0], box[1] + off[1], box[2] + off[0], box[3] + off[1]), radius, fill=(0, 0, 0, alpha))
    return Image.alpha_composite(base, sh.filter(ImageFilter.GaussianBlur(blur)))


def pill(img, text, cy, fill, color=(255, 255, 255, 255), size=58):
    d = ImageDraw.Draw(img)
    f = fit_font(d, text, 800, size)
    tw = d.textlength(text, font=f)
    ph = 96
    x0, x1 = (W - tw) / 2 - 46, (W + tw) / 2 + 46
    d.rounded_rectangle((x0, cy - ph / 2, x1, cy + ph / 2), 48, fill=fill)
    d.text((W / 2, cy), text, font=f, fill=color, anchor="mm")


def make_photo_plate(path, item, colors):
    top, bot = hexrgb(colors["background"]), hexrgb(colors["background"])
    bg = background((20, 52, 118), (6, 16, 46))
    bx = BOX
    bg = shadow(bg, bx, 48)
    border = Image.new("RGBA", bg.size, (0, 0, 0, 0))
    ImageDraw.Draw(border).rounded_rectangle((bx[0] - 9, bx[1] - 9, bx[2] + 9, bx[3] + 9), 56, fill=(255, 255, 255, 255))
    bg = Image.alpha_composite(bg, border)
    card = rounded_cover(Image.open(item["_file"]), (bx[2] - bx[0], bx[3] - bx[1]), 48)
    bg.alpha_composite(card, (bx[0], bx[1]))
    if item.get("label"):
        pill(bg, item["label"].upper(), bx[3] + 6, hexrgb(colors["caption_box"]))
    bg.save(path)


def make_money_plate(path, item, colors):
    bg = background((20, 52, 118), (6, 16, 46))
    bx = BOX
    bg = shadow(bg, bx, 48)
    d = ImageDraw.Draw(bg)
    red = item.get("color") == "red"
    ink = (255, 77, 77, 255) if red else hexrgb(colors["accent"])
    d.rounded_rectangle(bx, 48, fill=(10, 26, 63, 255), outline=ink, width=8)
    text = item["text"]
    f = fit_font(d, text, bx[2] - bx[0] - 100, 230, 70)
    cy = (bx[1] + bx[3]) / 2 - (30 if item.get("label") else 0)
    d.text((W / 2, cy), text, font=f, fill=ink, anchor="mm")
    if item.get("strike"):
        tw = d.textlength(text, font=f)
        d.rounded_rectangle((W / 2 - tw / 2 - 16, cy - 9, W / 2 + tw / 2 + 16, cy + 9), 9, fill=(255, 255, 255, 255))
    if item.get("label"):
        lf = fit_font(d, item["label"].upper(), 700, 64)
        d.text((W / 2, bx[3] - 120), item["label"].upper(), font=lf, fill=(255, 255, 255, 255), anchor="mm")
    bg.save(path)


def make_circle_assets(mask_path, ring_path):
    s = 4
    m = Image.new("L", (CIRCLE_D * s, CIRCLE_D * s), 0)
    ImageDraw.Draw(m).ellipse((0, 0, CIRCLE_D * s - 1, CIRCLE_D * s - 1), fill=255)
    m.resize((CIRCLE_D, CIRCLE_D), Image.LANCZOS).save(mask_path)
    pad = 30
    ring = Image.new("RGBA", (CIRCLE_D + pad * 2, CIRCLE_D + pad * 2), (0, 0, 0, 0))
    glow = Image.new("RGBA", ring.size, (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse((pad - 4, pad - 4, pad + CIRCLE_D + 4, pad + CIRCLE_D + 4), outline=(30, 107, 255, 255), width=14)
    ring = Image.alpha_composite(ring, glow.filter(ImageFilter.GaussianBlur(9)))
    rs = Image.new("RGBA", (ring.width * s, ring.height * s), (0, 0, 0, 0))
    ImageDraw.Draw(rs).ellipse((pad * s, pad * s, (pad + CIRCLE_D) * s, (pad + CIRCLE_D) * s), outline=(255, 255, 255, 255), width=8 * s)
    ring = Image.alpha_composite(ring, rs.resize(ring.size, Image.LANCZOS))
    ring.save(ring_path)
    return pad


def make_cta(path):
    f = font(54)
    text = "CLICK THE LINK BELOW"
    tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    tw = tmp.textlength(text, font=f)
    pw, ph, pad = int(tw) + 76, 104, 14
    img = Image.new("RGBA", (pw + pad * 2, ph + 220 + pad * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((pad + 0, pad + 10, pad + pw, pad + ph + 10), 32, fill=(17, 17, 17, 255))          # hard shadow
    d.rounded_rectangle((pad, pad, pad + pw, pad + ph), 32, fill=(255, 212, 0, 255), outline=(17, 17, 17, 255), width=7)
    d.text((pad + pw / 2, pad + ph / 2 + 2), text, font=f, fill=(17, 17, 17, 255), anchor="mm")
    cx, top = img.width / 2, pad + ph + 26
    arrow = [(cx - 28, top), (cx + 28, top), (cx + 28, top + 70), (cx + 62, top + 70), (cx, top + 150), (cx - 62, top + 70), (cx - 28, top + 70)]
    d.polygon(arrow, fill=(255, 212, 0, 255), outline=(17, 17, 17, 255), width=7)
    img.save(path)
    return img.size


def norm(w):
    return re.sub(r"^[^\w₦]+|[^\w]+$", "", w.lower())


def find_time(words, word, nth=1):
    c = 0
    for w in words:
        if norm(w["w"]) == norm(word):
            c += 1
            if c == nth:
                return w.get("start", w.get("s")), w.get("end", w.get("e"))
    die(f"word not found in the transcript: '{word}' (occurrence {nth})")


def ease_in(var, t0, dur, start, end="0"):
    """expression: eased slide from `start` px offset to 0 over dur seconds"""
    p = f"min(1,max(0,(t-{t0:.3f})/{dur}))"
    return f"({start})*pow(1-{p},2)"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("base")
    ap.add_argument("--work", required=True)
    ap.add_argument("--plan", required=True)
    ap.add_argument("--assets", default=str(Path.home() / "VideoWork" / "overlay_assets"))
    ap.add_argument("--out")
    ap.add_argument("--crf", type=int, default=18)
    ap.add_argument("--preview", type=float, help="render only the first N seconds (quick look)")
    a = ap.parse_args()
    need("ffmpeg")
    base = Path(a.base).resolve()
    work = Path(a.work).expanduser().resolve()
    plan = load_json(a.plan)
    assets = Path(a.assets)
    info = ffprobe_json(str(base))
    vs = next(s for s in info["streams"] if s["codec_type"] == "video")
    if (int(vs["width"]), int(vs["height"])) != (W, H):
        die(f"base video must be {W}x{H}, got {vs['width']}x{vs['height']}")
    dur = float(info["format"]["duration"])
    words = load_json(work / "cuts_words.json")
    words = words["words"] if isinstance(words, dict) else words
    _, ch = brand()
    colors = (ch or {}).get("colors", {})
    for k, v in dict(background="#0A1A3F", caption_box="#1E6BFF", accent="#F2B705", primary="#FFFFFF").items():
        colors.setdefault(k, v)

    tmp = Path(tempfile.mkdtemp(prefix="overlay_", dir=work))
    items = plan["items"]
    # resolve times
    wins = []
    for i, it in enumerate(items):
        s, e = find_time(words, it["word"], it.get("nth", 1))
        t0 = max(0.0, s - it.get("lead", 0.08))
        t1 = min(dur - 0.05, t0 + it.get("dur", 2.0))
        it["_t0"], it["_t1"] = t0, t1
        if it["type"] in ("photo", "money"):
            wins.append((t0, t1, i))
            if it["type"] == "photo":
                f = Path(it["file"])
                f = f if f.is_absolute() else assets / f
                if not f.exists():
                    die(f"picture not found: {f}")
                it["_file"] = str(f)
    wins.sort()
    for (a0, a1, _), (b0, b1, _) in zip(wins, wins[1:]):
        if b0 < a1 - 0.02:
            die(f"two slides overlap ({a0:.1f}-{a1:.1f} and {b0:.1f}-{b1:.1f}); shorten 'dur' or move one")

    inputs = ["-i", str(base)]
    chains, n_in = [], 1
    plate_idx = {}
    for i, it in enumerate(items):
        if it["type"] == "photo":
            p = tmp / f"plate{i}.png"
            make_photo_plate(p, it, colors)
        elif it["type"] == "money":
            p = tmp / f"plate{i}.png"
            make_money_plate(p, it, colors)
        else:
            continue
        inputs += ["-loop", "1", "-framerate", "30", "-i", str(p)]
        plate_idx[i] = n_in
        n_in += 1
    mask, ring = tmp / "mask.png", tmp / "ring.png"
    pad = make_circle_assets(mask, ring)
    inputs += ["-loop", "1", "-framerate", "30", "-i", str(mask)]
    mask_i = n_in; n_in += 1
    inputs += ["-loop", "1", "-framerate", "30", "-i", str(ring)]
    ring_i = n_in; n_in += 1
    cta_p = tmp / "cta.png"
    cw, chh = make_cta(cta_p)
    cta_i = None
    if any(it["type"] == "cta" for it in items):
        inputs += ["-loop", "1", "-framerate", "30", "-i", str(cta_p)]
        cta_i = n_in; n_in += 1

    face = plan.get("face", {})
    S = int(face.get("size", 1080))
    cx, cy = face.get("cx", 0.54), face.get("cy", 0.37)
    fx = int(min(max(cx * W - S / 2, 0), W - S))
    fy = int(min(max(cy * H - S / 2, 0), H - S))

    cur = "v0"
    chains.append("[0:v]format=yuv420p,split=2[vbase][vface]")
    cur = "vbase"
    # one circle stream, gated by all picture windows
    enable_all = "+".join(f"between(t,{t0:.3f},{t1:.3f})" for t0, t1, _ in wins) or "0"
    chains.append(f"[vface]crop={S}:{S}:{fx}:{fy},scale={CIRCLE_D}:{CIRCLE_D}:flags=lanczos,format=rgba[fc]")
    chains.append(f"[{mask_i}:v]format=gray[mk]")
    chains.append("[fc][mk]alphamerge[circ]")
    n = 0
    for t0, t1, i in wins:
        out = f"s{n}"
        yexp = ease_in("p", t0, 0.24, "-1920") if items[i].get("anim", True) else "0"
        chains.append(f"[{cur}][{plate_idx[i]}:v]overlay=x=0:y='{yexp}':enable='between(t,{t0:.3f},{t1:.3f})':eof_action=pass[{out}]")
        cur = out
        n += 1
    # circle + ring with a pop-up slide that follows each window
    cy0 = CIRCLE_CY - CIRCLE_D // 2
    yc = "0"
    for t0, t1, i_ in reversed(wins):
        mv = ease_in('p', t0, 0.28, '600') if items[i_].get("anim", True) else "0"
        yc = f"if(between(t,{t0:.3f},{t1:.3f}),{cy0}+{mv},{yc})"
    chains.append(f"[{cur}][circ]overlay=x={CIRCLE_CX - CIRCLE_D // 2}:y='{yc}':enable='{enable_all}':eof_action=pass[sc]")
    cur = "sc"
    yr = "0"
    for t0, t1, i_ in reversed(wins):
        mv = ease_in('p', t0, 0.28, '600') if items[i_].get("anim", True) else "0"
        yr = f"if(between(t,{t0:.3f},{t1:.3f}),{cy0 - pad}+{mv},{yr})"
    chains.append(f"[{cur}][{ring_i}:v]overlay=x={CIRCLE_CX - CIRCLE_D // 2 - pad}:y='{yr}':enable='{enable_all}':eof_action=pass[sr]")
    cur = "sr"
    n = 0
    for i, it in enumerate(items):
        if it["type"] != "cta":
            continue
        t0, t1 = it["_t0"], it["_t1"]
        y_final = 1490
        yexp = (f"if(lt(t-{t0:.3f},0.26),{y_final}+{ease_in('p', t0, 0.26, '430')},{y_final}+26*abs(sin(7*(t-{t0:.3f}))))")
        out = f"c{n}"
        chains.append(f"[{cur}][{cta_i}:v]overlay=x='(W-w)/2':y='{yexp}':enable='between(t,{t0:.3f},{t1:.3f})':eof_action=pass[{out}]")
        cur = out
        n += 1
    cap = plan.get("captions", "captions.ass")
    sub_cwd = None
    if cap and (work / cap).exists():
        chains.append(f"[{cur}]subtitles=filename='{cap}':fontsdir=fonts,format=yuv420p[vout]")
        sub_cwd = str(work)
    else:
        chains.append(f"[{cur}]format=yuv420p[vout]")

    # sound effects
    sfx_dir = SKILL_DIR / "sfx"
    sfx = plan.get("sfx", [])
    amap = ["-map", "0:a"]
    has_audio = any(s["codec_type"] == "audio" for s in info["streams"])
    if has_audio and sfx:
        labels = ["[0:a]"]
        for k, s in enumerate(sfx):
            f = sfx_dir / f"SFX_{s['name']}.mp3"
            if not f.exists():
                die(f"sound effect not found: {f}")
            inputs += ["-i", str(f)]
            ix = s["item"]
            if isinstance(ix, str):
                ix = next(j for j, it in enumerate(items) if it.get("id") == ix)
            t = items[ix]["_t0"] - (0.18 if s["name"] == "whoosh" else 0.0)
            ms = max(0, int(t * 1000))
            chains.append(f"[{n_in}:a]volume={s.get('gain', 0.3)},adelay={ms}|{ms},aresample=48000[x{k}]")
            labels.append(f"[x{k}]")
            n_in += 1
        chains.append("".join(labels) + f"amix=inputs={len(labels)}:normalize=0:duration=first,alimiter=limit=0.95:attack=3:release=60:level=false[aout]")
        amap = ["-map", "[aout]"]
    out_path = Path(a.out) if a.out else next_free(base.with_name(base.stem.replace("_base", "") + "_overlays.mp4"))
    graph = work / "overlay_graph.txt"
    graph.write_text(";\n".join(chains), encoding="utf-8")
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-stats", "-y"] + inputs + ["-/filter_complex", str(graph), "-map", "[vout]"] + amap
    t_total = a.preview if a.preview else dur
    cmd += ["-t", f"{t_total:.3f}", "-c:v", "libx264", "-profile:v", "high", "-crf", str(a.crf), "-preset", "medium", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "320k", "-ar", "48000", "-movflags", "+faststart", str(out_path)]
    print(f"Adding {len(wins)} slides, {sum(1 for i in items if i['type'] == 'cta')} sticker(s), {len(sfx)} sound effects...")
    run(cmd, cwd=sub_cwd)
    print(f"\nSaved: {out_path}")
    print("Slides at: " + ", ".join(f"{t0:.1f}-{t1:.1f}s ({items[i].get('label') or items[i].get('text')})" for t0, t1, i in wins))


if __name__ == "__main__":
    main()
