"""Brand-styled word-by-word captions (.ass) from re-timed words.

usage: python make_captions.py <work> [--words cuts_words.json] [--platform reels]
         [--channel ID] [--primary #FFFFFF] [--accent #FFD400] [--font "Inter"]
         [--words-per-line 3] [--upper] [--out captions.ass]

The active word is drawn in the accent colour and slightly larger; the rest in the primary.
Use the words file that matches the timeline you burn onto (cuts_words.json after plan_cuts).
"""
import argparse
import re

from common import brand, die, load_json, work_dir

SIZES = {"reels": (1080, 1920), "tiktok": (1080, 1920), "stories": (1080, 1920),
         "square": (1080, 1080)}


MONEY = re.compile(r"[₦$€£]|\d|\b(naira|dollars?|pounds?|euros?|k|million|thousand|price|free)\b", re.I)


def ass_color(hexstr):
    h = hexstr.lstrip("#")
    if len(h) != 6:
        die(f"bad colour {hexstr}")
    r, g, b = h[0:2], h[2:4], h[4:6]
    return f"&H00{b}{g}{r}".upper()


def ts(t):
    t = max(t, 0)
    h = int(t // 3600)
    m = int(t % 3600 // 60)
    s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def esc(t):
    return t.replace("\\", "").replace("{", "(").replace("}", ")")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("work")
    ap.add_argument("--words", default="cuts_words.json")
    ap.add_argument("--platform", default="reels")
    ap.add_argument("--size", help="WxH, overrides --platform")
    ap.add_argument("--channel")
    ap.add_argument("--primary")
    ap.add_argument("--accent")
    ap.add_argument("--font")
    ap.add_argument("--words-per-line", type=int, default=3)
    ap.add_argument("--box", help="caption box colour, e.g. #1E6BFF (default: brand caption_box)")
    ap.add_argument("--no-box", action="store_true")
    ap.add_argument("--upper", action="store_true")
    ap.add_argument("--out", default="captions.ass")
    a = ap.parse_args()

    w = work_dir(a.work)
    words = load_json(w / a.words)["words"]
    _, ch = brand(a.channel)
    ch = ch or {}
    colors = ch.get("colors", {})
    primary = a.primary or colors.get("primary") or "#FFFFFF"
    accent = a.accent or colors.get("accent") or "#FFD400"
    font = a.font or ch.get("font") or "Arial"
    box = None if a.no_box else (a.box or colors.get("caption_box"))  # box behind each line
    heavy = re.search(r"black|heavy|bold|extra", font, re.I) is not None  # no fake bold on top

    if a.size:
        W, H = (int(x) for x in a.size.lower().split("x"))
    else:
        W, H = SIZES.get(a.platform, (1080, 1920))
    vertical = H > W
    size = round(W * 0.075) if vertical else round(H * 0.062)
    margin_v = round(H * 0.30) if vertical else round(H * 0.09)  # 9:16: above the bottom UI zone

    groups, cur = [], []
    for i, x in enumerate(words):
        if cur and (len(cur) >= a.words_per_line or x["start"] - cur[-1]["end"] > 0.3
                    or re.search(r"[.?!,;:]$", cur[-1]["w"])):
            groups.append(cur)
            cur = []
        cur.append(x)
    if cur:
        groups.append(cur)

    pc, ac = ass_color(primary), ass_color(accent)
    out = [
        "[Script Info]", "ScriptType: v4.00+", f"PlayResX: {W}", f"PlayResY: {H}",
        "WrapStyle: 2", "ScaledBorderAndShadow: yes", "",
        "[V4+ Styles]",
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, "
        "Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, "
        "Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
        (f"Style: Cap,{font},{size},{pc},{ac},{ass_color(box)},&H00000000,{0 if heavy else -1},0,0,0,100,100,0,0,3,"
         f"{max(8, size // 5)},0,2,{round(W*0.08)},{round(W*0.13 if vertical else W*0.08)},{margin_v},1")
        if box else
        (f"Style: Cap,{font},{size},{pc},{ac},&H00000000,&H80000000,{0 if heavy else -1},0,0,0,100,100,0,0,1,"
         f"{max(3, size // 14)},{max(1, size // 30)},2,{round(W*0.08)},{round(W*0.13 if vertical else W*0.08)},{margin_v},1"),
        "", "[Events]",
        "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text",
    ]
    for gi, g in enumerate(groups):
        g_end = g[-1]["end"]
        nxt = groups[gi + 1][0]["start"] if gi + 1 < len(groups) else g_end + 0.4
        g_end = min(max(g_end + 0.15, g_end), nxt)
        for k, x in enumerate(g):
            s = x["start"]
            e = g[k + 1]["start"] if k + 1 < len(g) else g_end
            parts = []
            for m, y in enumerate(g):
                t = esc(y["w"].upper() if a.upper else y["w"])
                if m == k and box:  # with a box, colour only: scaling makes the box bulge
                    parts.append(r"{\c" + ac + r"&}" + t + r"{\c" + pc + r"&}")
                elif m == k:
                    parts.append(r"{\c" + ac + r"&\fscx112\fscy112}" + t + r"{\c" + pc + r"&\fscx100\fscy100}")
                elif MONEY.search(y["w"]):  # money and numbers stay in the accent colour
                    parts.append(r"{\c" + ac + r"&}" + t + r"{\c" + pc + r"&}")
                else:
                    parts.append(t)
            pop = r"{\fad(0,0)}" if k else r"{\fscx85\fscy85\t(0,90,\fscx100\fscy100)}"
            out.append(f"Dialogue: 0,{ts(s)},{ts(e)},Cap,,0,0,0,,{pop}{' '.join(parts)}")
    (w / a.out).write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"{len(groups)} caption lines, font {font}, primary {primary}, accent {accent}, {W}x{H} -> {a.out}")


if __name__ == "__main__":
    main()
