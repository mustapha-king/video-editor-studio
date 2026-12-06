"""pics.py: picture-first scenes (about 80% visuals, 20% text).
- reel(): the user's resin clips play blurred behind everything (with the style's colour veil on top).
- pics(): a big photo card lands on the exact word that names it; each style has its own card and motion.
- tiles(): 2-4 (or 20) photos at once; clipcard(): a sharp clip in a card; fullpic()/fullclip(): full screen.
- tag(): a short headline sticker (money, key line) over the visuals.
Every photo and clip goes through use(): the same picture (or a duplicate copy of it) can never appear twice in one video.
Import after mtlib and themes2."""
import os
import mtlib as L
import themes2 as T2
from mtlib import fr, esc

# ------------------------------------------------------------------ media registry
CLIPLEN = {'b_countingmoney_01': 18.43, 'b_documentsfilesdesk_01': 12.8, 'b_documentsfilesdesk_02': 23.4,
           'b_flowershop_01': 5.96, 'b_manhattannight_01': 10.63, 'b_manhattannight_02': 15.26}
try:
    for ln in open(os.path.expanduser('~/editor-v1/mt/clips_index.txt'), encoding='utf-8'):
        a = ln.split(' ', 2)
        CLIPLEN[a[0]] = float(a[1])
except OSError:
    pass

# watermarked / letterboxed clips, a payment screenshot, photos with other companies' names or signs
BANNED = {'c10', 'c25', 'c20', 'p068', 'p053', 'p037', 'p038', 'p039', 'p046', 'p048'}
USED = {}


def canon(k):
    """duplicate files collapse to one key (the extras folder repeats many of the main photos)"""
    if k[0] == 'x' and k[1:].isdigit():
        n = int(k[1:])
        if 8 <= n <= 30:
            return f'p{56 - n:03d}'
        m = {31: 'p025', 32: 'p025', 33: 'p024', 34: 'p024', 35: 'p023', 36: 'p022', 49: 'x048', 50: 'x048',
             51: 'x048', 52: 'x048', 58: 'p028', 60: 'p064'}
        if n in m:
            return m[n]
    return k


def use(k, where=''):
    ck = canon(k)
    if ck in BANNED:
        raise ValueError(f'{k} is on the do-not-use list ({where})')
    if ck in USED:
        raise ValueError(f'{k} (= {ck}) used twice in this video: {USED[ck]} and {where}')
    USED[ck] = where or k
    return k


def _cliplen(clip, ms, t0, t1, where):
    avail = CLIPLEN.get(clip, 999) - ms
    if fr(t1) - fr(t0) > avail + 0.05:
        raise ValueError(f'{clip} too short for {where}: needs {fr(t1) - fr(t0):.2f}s from {ms}, has {avail:.2f}s')


# ------------------------------------------------------------------ per-style look
def S():
    n = T2.nm()
    return {
        'navy': dict(w=900, h=1420, top=160, rad=30, frame='background:#0A1A3F;border:6px solid #F2B705',
                     shadow='0 0 0 10px rgba(30,107,255,.35),0 30px 80px rgba(0,0,0,.6)', enter='drop', pad=0,
                     veil='linear-gradient(180deg,rgba(10,26,63,.50) 0%,rgba(10,26,63,.35) 45%,rgba(5,13,34,.78) 100%)'),
        'atlas': dict(w=880, h=1440, top=140, rad=10, frame='background:#FFF4E0', pad=22, padb=120,
                      shadow='0 30px 70px rgba(0,0,0,.6)', enter='postcard',
                      veil='linear-gradient(180deg,rgba(7,26,43,.50) 0%,rgba(7,26,43,.35) 45%,rgba(4,14,24,.80) 100%)'),
        'festive': dict(w=900, h=1410, top=165, rad=26, frame='background:#2A0716;border:5px solid #E9B949;outline:3px solid rgba(233,185,73,.45);outline-offset:12px',
                        shadow='0 0 60px rgba(233,185,73,.45),0 30px 70px rgba(0,0,0,.6)', enter='glow', pad=0,
                        veil='linear-gradient(180deg,rgba(42,7,22,.48) 0%,rgba(42,7,22,.30) 45%,rgba(18,3,10,.80) 100%)'),
        'ledger': dict(w=960, h=1430, top=150, rad=44, frame='background:#fff;border:10px solid #fff',
                       shadow='0 34px 80px rgba(15,23,42,.30)', enter='feed', pad=0,
                       veil='linear-gradient(180deg,rgba(248,250,252,.62) 0%,rgba(248,250,252,.45) 45%,rgba(238,242,247,.82) 100%)'),
        'site': dict(w=980, h=1430, top=150, rad=4, frame='background:#111;border:6px solid #FFC400',
                     shadow='14px 14px 0 rgba(0,0,0,.55)', enter='panel', pad=0,
                     veil='linear-gradient(180deg,rgba(26,26,28,.55) 0%,rgba(26,26,28,.40) 45%,rgba(16,16,18,.82) 100%)'),
    }[n]


def chip_html(lid, text, size=46):
    """the small label that names the picture (style-specific)"""
    n = T2.nm()
    size = L.fit(text, size, 800)
    if n == 'navy':
        st = (f'background:#1E6BFF;color:#fff;border-left:12px solid #F2B705;border-radius:14px;padding:16px 30px;'
              f'font:900 {size}px/1 &quot;Brand Sans&quot;,var(--ev1-grotesk);box-shadow:0 0 0 5px #0A1A3F,0 14px 30px rgba(0,0,0,.5)')
    elif n == 'atlas':
        st = f'color:#071A2B;padding:0 10px;font:400 {size}px/1 &quot;EV1 Mono&quot;,monospace;letter-spacing:.04em'
    elif n == 'festive':
        st = (f'background:linear-gradient(180deg,#D7263D,#9E1029);color:#F7D98B;border:3px solid #E9B949;border-radius:8px;padding:16px 34px;'
              f'font:700 {size}px/1 &quot;EV1 Didone&quot;,serif;letter-spacing:.03em;box-shadow:0 0 26px rgba(233,185,73,.45)')
    elif n == 'ledger':
        st = (f'background:#fff;color:#0F172A;border-radius:40px;padding:16px 32px 16px 24px;font:800 {size}px/1 &quot;EV1 Sans&quot;,sans-serif;'
              f'box-shadow:0 14px 34px rgba(15,23,42,.22);display:flex;align-items:center;gap:16px')
        text_html = f'<span style="width:20px;height:20px;border-radius:50%;background:#0E9F6E;display:inline-block"></span>{esc(text)}'
        return f'<div id="{lid}" style="{st};white-space:nowrap;text-transform:uppercase">{text_html}</div>'
    else:
        st = (f'background:#FFC400;color:#111;padding:14px 30px;font:900 {size}px/1 var(--ev1-grotesk);letter-spacing:.04em;'
              f'border-left:14px solid #111;box-shadow:8px 8px 0 rgba(0,0,0,.6)')
    return f'<div id="{lid}" style="{st};white-space:nowrap;text-transform:uppercase">{esc(text)}</div>'


def _rest_rot(i):
    n = T2.nm()
    if n in ('navy', 'atlas'):
        return (-2.5, 2.0, -1.5, 2.5)[i % 4]
    return 0


def _enter(cid, t, i, d=0.55):
    """style-specific entrance for card i (cid must carry no inline transform)"""
    c = L.c
    t = fr(t)
    mode = S()['enter']
    r = _rest_rot(i)
    if mode == 'drop':
        r0 = 9 if i % 2 else -9
        c.pre.append(f'gsap.set("#{cid}",{{y:-1700,rotation:{r0}}});')
        c.at(f'tl.to("#{cid}",{{y:0,rotation:{r},duration:{d},ease:"back.out(1.25)"}},{t:.4f});')
    elif mode == 'postcard':
        c.pre.append(f'gsap.set("#{cid}",{{x:1250,rotation:14}});')
        c.at(f'tl.to("#{cid}",{{x:0,rotation:{r},duration:{d},ease:"power3.out"}},{t:.4f});')
    elif mode == 'glow':
        c.pre.append(f'gsap.set("#{cid}",{{scale:1.3,opacity:0,filter:"blur(26px)"}});')
        c.at(f'tl.to("#{cid}",{{scale:1,opacity:1,filter:"blur(0px)",duration:{d},ease:"power3.out"}},{t:.4f});')
    elif mode == 'feed':
        c.pre.append(f'gsap.set("#{cid}",{{y:1750}});')
        c.at(f'tl.to("#{cid}",{{y:0,duration:{d},ease:"power4.out"}},{t:.4f});')
    else:  # panel: a hard wipe from the left, then a tiny settle
        c.pre.append(f'gsap.set("#{cid}",{{clipPath:"inset(0% 100% 0% 0%)"}});')
        c.at(f'tl.to("#{cid}",{{clipPath:"inset(0% 0% 0% 0%)",duration:{d - 0.1},ease:"power3.inOut"}},{t:.4f});')
        c.at(f'tl.set("#{cid}",{{clipPath:"none"}},{t + d:.4f});')


def _exit(cid, t, i):
    c = L.c
    mode = S()['enter']
    if mode == 'postcard':
        c.at(f'tl.to("#{cid}",{{x:-1250,rotation:-12,duration:0.5,ease:"power3.in"}},{fr(t):.4f});')
    elif mode == 'feed':
        c.at(f'tl.to("#{cid}",{{y:-1750,duration:0.5,ease:"power3.in"}},{fr(t):.4f});')
    elif mode == 'glow':
        c.at(f'tl.to("#{cid}",{{opacity:0,scale:0.92,duration:0.4,ease:"power2.in"}},{fr(t) + 0.1:.4f});')


# ------------------------------------------------------------------ sound (8-9 per video: every 2nd scene change, every money hit)
_wc = [0]


def whoosh(t, g=0.26):
    _wc[0] += 1
    if _wc[0] % 2 == 1:
        names = L.SFXSET[L.TH['name']][0]
        nm_ = names[(_wc[0] // 2) % len(names)]
        lead = 2.2 if nm_ == 'SFX_riser' else 0.18
        L.c.cue(max(0, t - lead), f'{L.U}/{nm_}.mp3', g * (0.8 if nm_ == 'SFX_riser' else 1))


def hit(t, g=0.32):
    L.c.cue(t, f'{L.U}/{L.SFXSET[L.TH["name"]][1]}.mp3', g)


# ------------------------------------------------------------------ background reel
def reel(cuts, t_end, z0=3):
    """cuts = [(t, clip, media_start)]: each clip plays blurred from t until the next cut (0.5 s cross-fade)."""
    c = L.c
    for k, (t, clip, ms) in enumerate(cuts):
        t1 = cuts[k + 1][0] + 0.5 if k + 1 < len(cuts) else t_end
        use(clip, f'reel@{t:.1f}')
        _cliplen(clip, ms, t, t1, 'reel')
        vid = L.broll(c, t, t1, f'assets/clips/{clip}.mp4', z=z0 + k, rate=0.02, media_start=ms, start_scale=1.22,
                      style='filter:blur(16px) saturate(1.15);')
        if k:
            c.pre.append(f'gsap.set("#{vid}",{{opacity:0}});')
            c.at(f'tl.to("#{vid}",{{opacity:1,duration:0.5,ease:"none"}},{fr(t):.4f});')
    L.layer(0, t_end, f'<div class="ev1-layer" style="background:{S()["veil"]}"></div>', 30)
    if T2.nm() == 'site':
        L.layer(0, t_end, '<div class="ev1-layer" style="opacity:.8;background-image:linear-gradient(rgba(79,195,247,.10) 2px,transparent 2px),'
                          'linear-gradient(90deg,rgba(79,195,247,.10) 2px,transparent 2px);background-size:60px 60px"></div>', 31)
    L.Z[0] = max(L.Z[0], 40)


# ------------------------------------------------------------------ big photo cards
def _card(t0, t1, photo, label, t_lab, i, z, w=None, h=None, top=None, where=''):
    c = L.c
    s = S()
    w, h, top = w or s['w'], h or s['h'], top or s['top']
    use(photo, where or f'pics@{t0:.1f}')
    cid, iid, lid = c.uid('pc'), c.uid('pi'), c.uid('pl')
    pad = s.get('pad', 0)
    padb = s.get('padb', pad) if label else pad
    iw, ih = w - 2 * pad, h - pad - padb
    lab = ''
    if label:
        if T2.nm() == 'atlas':   # written on the postcard's white strip
            lab = (f'<div style="position:absolute;left:0;bottom:0;width:{w}px;height:{padb}px;display:flex;align-items:center;justify-content:center">'
                   f'{chip_html(lid, label, 50)}</div>')
        else:
            lab = (f'<div style="position:absolute;left:0;top:{h - 50}px;width:{w}px;display:flex;justify-content:center">{chip_html(lid, label)}</div>')
    html = (f'<div id="{cid}" style="position:absolute;left:{(1080 - w) // 2}px;top:{top}px;width:{w}px;height:{h}px;border-radius:{s["rad"]}px;'
            f'{s["frame"]};box-shadow:{s["shadow"]};box-sizing:border-box">'
            f'<div style="position:absolute;left:{pad}px;top:{pad}px;width:{iw - (12 if T2.nm() in ("navy", "festive", "site") else 0)}px;'
            f'height:{ih - (12 if T2.nm() in ("navy", "festive", "site") else 0)}px;border-radius:{max(s["rad"] - 6, 2)}px;overflow:hidden">'
            f'<img id="{iid}" src="assets/img/{photo}.jpg" style="position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover"></div>{lab}</div>')
    L.layer(t0, t1, html, z)
    _enter(cid, t0, i)
    c.at(f'tl.fromTo("#{iid}",{{scale:1.0}},{{scale:1.1,duration:{fr(t1) - fr(t0):.4f},ease:"none",immediateRender:false}},{fr(t0):.4f});')
    if label:
        L.pop(lid, t_lab + 0.12, 0.3, 0.5)
    return cid


def pics(items, t_end, lead=0.12, hold=0.6, **kw):
    """items = [(photo, label or None, t_on)]: each card lands on its word and stays until the next one has landed."""
    ids = []
    for i, (photo, label, t_on) in enumerate(items):
        t0 = max(0.0, t_on - lead)
        t1 = items[i + 1][2] - lead + hold if i + 1 < len(items) else t_end
        cid = _card(t0, t1, photo, label, t_on, i, L.zn(4), **kw)
        if i + 1 < len(items):
            _exit(cid, items[i + 1][2] - lead, i)
        ids.append(cid)
    return ids


# ------------------------------------------------------------------ tiles: 2, 3, 4 or 20 photos at once
LAYOUTS = {
    'duo': [(40, 200, 490, 1300), (550, 260, 490, 1300)],
    'trio': [(40, 260, 320, 1150), (380, 200, 320, 1150), (720, 260, 320, 1150)],
    'quad': [(50, 160, 475, 690), (555, 160, 475, 690), (50, 880, 475, 690), (555, 880, 475, 690)],
}


def tiles(t0, t1, items, layout='quad', title=None, title_t=None):
    """items = [(photo, label or None, t_on)]; each tile pops in on its word."""
    c = L.c
    z = L.zn(6)
    if layout == 'grid20':
        boxes = [(40 + (k % 4) * 252, 150 + (k // 4) * 288, 240, 276) for k in range(20)]
    else:
        boxes = LAYOUTS[layout]
    s = S()
    html = []
    pops = []
    for k, (photo, label, t_on) in enumerate(items):
        use(photo, f'tiles@{t0:.1f}')
        x, y, w, h = boxes[k]
        tid, lid = c.uid('tl'), c.uid('tb')
        rad = min(s['rad'], 24)
        fr_ = s['frame'] if T2.nm() != 'atlas' else 'background:#FFF4E0;border:10px solid #FFF4E0'
        lab = ''
        if label:
            lab = (f'<div style="position:absolute;left:0;top:{h - 40}px;width:{w}px;display:flex;justify-content:center">'
                   f'{chip_html(lid, label, 34 if layout != "trio" else 40)}</div>')
        html.append(f'<div id="{tid}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:{rad}px;{fr_};'
                    f'box-shadow:{s["shadow"]};box-sizing:border-box">'
                    f'<div style="position:absolute;inset:0;border-radius:{max(rad - 6, 2)}px;overflow:hidden">'
                    f'<img src="assets/img/{photo}.jpg" style="width:100%;height:100%;object-fit:cover"></div>{lab}</div>')
        pops.append((tid, lid if label else None, t_on, k))
    tt = None
    if title:
        tt = c.uid('tt')
        html.append(f'<div style="position:absolute;left:0;top:{1300 if layout == "trio" else 60}px;width:1080px;display:flex;justify-content:center">'
                    f'{chip_html(tt, title, 52)}</div>')
    L.layer(t0, t1, ''.join(html), z)
    for tid, lid, t_on, k in pops:
        rot = (-4, 3, 3, -3)[k % 4] if layout != 'grid20' else 0
        c.pre.append(f'gsap.set("#{tid}",{{opacity:0}});')
        c.at(f'tl.fromTo("#{tid}",{{scale:0.4,opacity:0,rotation:{rot * 3}}},{{scale:1,opacity:1,rotation:{rot},duration:0.38,ease:"back.out(1.7)",immediateRender:false}},{fr(t_on - 0.08):.4f});')
        if lid:
            L.pop(lid, t_on + 0.15, 0.28, 0.5)
    if tt:
        L.pop(tt, title_t or t0 + 0.2, 0.3, 0.6)


# ------------------------------------------------------------------ clips
def clipcard(t0, t1, clip, ms, label=None, label_t=None, i=0, w=None, h=None, top=None):
    """a sharp clip in the style's card frame (the blurred reel shows around it)"""
    c = L.c
    s = S()
    use(clip, f'clipcard@{t0:.1f}')
    _cliplen(clip, ms, t0, t1, 'clipcard')
    w, h, top = w or s['w'], h or s['h'], top or s['top']
    z = L.zn(6)
    bd = {'atlas': '22px solid #FFF4E0', 'navy': '6px solid #F2B705', 'festive': '5px solid #E9B949', 'ledger': '10px solid #fff',
          'site': '6px solid #FFC400'}[T2.nm()]
    vid = L.broll(c, t0, t1, f'assets/clips/{clip}.mp4', z=z, rate=0.0, media_start=ms,
                  style=f'left:{(1080 - w) // 2}px;top:{top}px;width:{w}px;height:{h}px;border-radius:{s["rad"]}px;object-fit:cover;'
                        f'box-sizing:border-box;border:{bd};box-shadow:{s["shadow"]}')
    _enter(vid, t0, i)
    if label:
        lid = c.uid('cl')
        L.layer(t0, t1, f'<div style="position:absolute;left:0;top:{top + h - 50}px;width:1080px;display:flex;justify-content:center">{chip_html(lid, label)}</div>', z + 1)
        L.pop(lid, (label_t or t0) + 0.15, 0.3, 0.5)
    return vid


def fullclip(t0, t1, clip, ms, kind='circle', label=None, label_t=None):
    use(clip, f'fullclip@{t0:.1f}')
    _cliplen(clip, ms, t0, t1, 'fullclip')
    z = L.zn(6)
    vid = L.full(t0, t1, clip, ms, z=z, kind=kind)
    if label:
        lid = L.c.uid('fl')
        L.layer(t0, t1, f'<div style="position:absolute;left:0;top:1150px;width:1080px;display:flex;justify-content:center">{chip_html(lid, label, 52)}</div>', z + 1)
        L.pop(lid, (label_t or t0) + 0.15, 0.3, 0.5)
    return vid


def fullpic(t0, t1, photo, kind='circle', label=None, label_t=None):
    use(photo, f'fullpic@{t0:.1f}')
    z = L.zn(6)
    wid = L.photo_full(t0, t1, photo, z=z, kind=kind)
    if label:
        lid = L.c.uid('fp')
        L.layer(t0, t1, f'<div style="position:absolute;left:0;top:1150px;width:1080px;display:flex;justify-content:center">{chip_html(lid, label, 52)}</div>', z + 1)
        L.pop(lid, (label_t or t0) + 0.15, 0.3, 0.5)
    return wid


def strips(t0, t1, photo, label=None, label_t=None, n=4):
    use(photo, f'strips@{t0:.1f}')
    T2.strips(t0, t1, photo, n=n, label=label, label_t=label_t)


# ------------------------------------------------------------------ short text over the visuals
def tag(t0, t1, text, t_on=None, y=None, size=96, sub=None, sub_t=None, z=None):
    """a headline sticker (the few words worth reading) on top of whatever is showing"""
    c = L.c
    n = T2.nm()
    z = z or L.zn(4)
    y = 70 if y is None else y
    size = L.fit(text, size, 900)
    gid, sid = c.uid('tg'), c.uid('ts')
    if n == 'navy':
        st = f'background:#F2B705;color:#0A1A3F;border-radius:20px;padding:22px 40px;font:900 {size}px/1 &quot;Brand Sans&quot;,var(--ev1-grotesk);box-shadow:0 0 0 6px #0A1A3F,0 20px 50px rgba(0,0,0,.5)'
    elif n == 'atlas':
        st = f'background:#FF6B4A;color:#FFF4E0;border:5px dashed #FFF4E0;border-radius:14px;padding:20px 38px;font:900 {size}px/1 var(--ev1-grotesk);box-shadow:0 20px 50px rgba(0,0,0,.5)'
    elif n == 'festive':
        st = f'background:linear-gradient(180deg,#D7263D,#8E0E24);color:#F7D98B;border:4px solid #E9B949;border-radius:10px;padding:22px 44px;font:700 {size}px/1 &quot;EV1 Didone&quot;,serif;box-shadow:0 0 40px rgba(233,185,73,.55)'
    elif n == 'ledger':
        st = f'background:#0F172A;color:#fff;border-radius:28px;padding:22px 40px;font:800 {size}px/1 &quot;EV1 Sans&quot;,sans-serif;letter-spacing:-0.03em;box-shadow:0 24px 50px rgba(15,23,42,.35)'
    else:
        st = f'background:#FFC400;color:#111;padding:20px 40px;font:900 {size}px/1 var(--ev1-grotesk);border:6px solid #111;box-shadow:12px 12px 0 #111'
    subh = ''
    if sub:
        ss = L.fit(sub, 54, 900)
        subh = (f'<div id="{sid}" style="margin-top:18px;background:rgba(0,0,0,.72);color:#fff;border-radius:12px;padding:12px 26px;'
                f'font:800 {ss}px/1 var(--ev1-grotesk);white-space:nowrap;text-transform:uppercase">{esc(sub)}</div>')
    html = (f'<div style="position:absolute;left:0;top:{y}px;width:1080px;display:flex;flex-direction:column;align-items:center">'
            f'<div id="{gid}" style="{st};white-space:nowrap;text-transform:uppercase">{esc(text)}</div>{subh}</div>')
    L.layer(t0, t1, html, z)
    c.pre.append(f'gsap.set("#{gid}",{{opacity:0}});')
    c.at(f'tl.fromTo("#{gid}",{{scale:1.6,opacity:0,rotation:-4}},{{scale:1,opacity:1,rotation:-2,duration:0.32,ease:"back.out(2)",immediateRender:false}},{fr(t_on or t0):.4f});')
    if sub:
        L.pop(sid, sub_t or (t_on or t0) + 0.4, 0.3, 0.6)
    return gid


def stamp(t, t1, text, x=540, y=760, rot=-12, size=96):
    """a NO / NOT THIS stamp across a picture (red, every style)"""
    return T2.stamp(t, t1, text, x=x, y=y, rot=rot, color='#E5231B', size=size, sound=False)


# ------------------------------------------------------------------ phone catalog (no opaque background)
def phone(t0, t1, photos, title='CATALOG', t_scroll=None, chips=None):
    """a phone showing a scrolling 2-column catalog of real photos; chips = [(label, t_on)] pop beside it"""
    c = L.c
    z = L.zn(8)
    for p in photos:
        use(p, f'phone@{t0:.1f}')
    pid, gid = c.uid('ph'), c.uid('pg')
    tiles_ = ''.join(f'<div style="width:236px;height:300px;border-radius:18px;overflow:hidden;background:#ddd"><img src="assets/img/{p}.jpg" '
                     f'style="width:100%;height:100%;object-fit:cover"></div>' for p in photos)
    rows = (len(photos) + 1) // 2
    html = (f'<div id="{pid}" style="position:absolute;left:250px;top:170px;width:580px;height:1130px;border-radius:70px;background:#0B0B10;'
            f'box-shadow:0 40px 90px rgba(0,0,0,.55),0 0 0 3px rgba(255,255,255,.15) inset">'
            f'<div style="position:absolute;left:18px;top:18px;right:18px;bottom:18px;border-radius:54px;overflow:hidden;background:#F7F7F9">'
            f'<div style="position:absolute;left:0;top:0;right:0;height:120px;background:#FFFFFF;z-index:2;display:flex;align-items:flex-end;justify-content:center;padding-bottom:20px;'
            f'font:800 36px/1 var(--ev1-sans);color:#0F172A;letter-spacing:.06em;border-bottom:1px solid #E2E8F0">{esc(title)}</div>'
            f'<div id="{gid}" style="position:absolute;left:24px;top:140px;width:500px;display:flex;flex-wrap:wrap;gap:20px 24px">{tiles_}</div></div>'
            f'<div style="position:absolute;left:50%;top:30px;width:150px;height:34px;margin-left:-75px;border-radius:20px;background:#0B0B10;z-index:3"></div></div>')
    L.layer(t0, t1, html, z)
    _enter(pid, t0, 1)
    travel = max(0, rows * 320 - 880)
    if travel:
        ts = fr(t_scroll or t0 + 0.8)
        c.at(f'tl.to("#{gid}",{{y:-{travel},duration:{max(fr(t1) - ts - 0.2, 0.6):.4f},ease:"power1.inOut"}},{ts:.4f});')
    if chips:
        for k, (lab, t_on) in enumerate(chips):
            lid = c.uid('pcp')
            x = 40 if k % 2 == 0 else 560
            L.layer(t0, t1, f'<div style="position:absolute;left:{x}px;top:{300 + k * 230}px;width:480px;display:flex;justify-content:center">{chip_html(lid, lab, 44)}</div>', z + 2)
            L.pop(lid, t_on, 0.3, 0.5)
    return pid
