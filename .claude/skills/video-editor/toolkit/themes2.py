"""themes2.py: four more house styles for mtlib (atlas, festive, ledger, site) + new animations.
Import AFTER mtlib:   import mtlib as L; import themes2 as T2
Nothing in mtlib's existing themes (neon, paper, gold, navy) changes: every hook falls through to the original."""
import json
import math
import random

import mtlib as L
from mtlib import fr, esc, norm

R = random.Random(23)
NEWT = ('atlas', 'festive', 'ledger', 'site')

L.THEMES.update({
    'atlas': dict(name='atlas', acc='#FF6B4A', acc2='#19C3B1', red='#FF4D4D', ink='#071A2B', fg='#FFF4E0', dark=True,
                  amb='radial-gradient(ellipse 120% 80% at 50% 30%,#0E3B4F 0%,#071A2B 65%,#040E18 100%)', dust='#19C3B1',
                  card='#FFF4E0', cardb='0px solid transparent', cardsh='0 18px 44px rgba(0,0,0,.45)', radius=16, lbl='#071A2B',
                  kinds=('push', 'corner', 'push', 'corner'), font='inter'),
    'festive': dict(name='festive', acc='#E9B949', acc2='#D7263D', red='#FF5A5A', ink='#2A0716', fg='#FFF8EC', dark=True,
                    amb='radial-gradient(ellipse 120% 80% at 50% 25%,#5A0F2E 0%,#2A0716 60%,#12030A 100%)', dust='#E9B949',
                    card='rgba(255,248,236,.97)', cardb='3px solid #E9B949', cardsh='0 0 34px rgba(233,185,73,.35),0 18px 44px rgba(0,0,0,.5)',
                    radius=18, lbl='#3B0A1F', kinds=('flip', 'drop', 'flip', 'drop'), font='didone'),
    'ledger': dict(name='ledger', acc='#0E9F6E', acc2='#6D5DFC', red='#E11D48', ink='#0F172A', fg='#0F172A', dark=False,
                   amb='linear-gradient(180deg,#F8FAFC 0%,#EEF2F7 100%)', dust='#6D5DFC',
                   card='#FFFFFF', cardb='1.5px solid #E2E8F0', cardsh='0 20px 50px rgba(15,23,42,.10)', radius=26, lbl='#0F172A',
                   kinds=('rise', 'irisTR', 'rise', 'irisBL'), font='inter'),
    'site': dict(name='site', acc='#FFC400', acc2='#4FC3F7', red='#FF4D4D', ink='#111111', fg='#FFFFFF', dark=True,
                 amb='linear-gradient(180deg,#2B2B2E 0%,#1A1A1C 100%)', dust='#FFC400',
                 card='rgba(20,20,22,.94)', cardb='3px solid #FFC400', cardsh='0 18px 40px rgba(0,0,0,.6)', radius=6, lbl='#FFFFFF',
                 kinds=('slam', 'cutUp', 'slam', 'cutUp'), font='arimo'),
})
L.SFXSET.update({
    'atlas': (['SFX_whoosh', 'short/SFX_typewriter_s'], 'SFX_gavel'),
    'festive': (['SFX_whoosh', 'SFX_riser'], 'short/SFX_impact_s'),
    'ledger': (['SFX_shutter', 'short/SFX_typewriter_s'], 'short/SFX_phonering_s'),
    'site': (['SFX_shutter', 'SFX_whoosh'], 'SFX_celldoor'),
})

FONT_CSS = {
    'atlas': 'body{--ev1-grotesk:"EV1 Sans","EV1 Grotesk",Arial,sans-serif}.mt-lbl{font-family:"EV1 Mono",monospace;font-weight:400;letter-spacing:.02em}',
    'festive': 'body{--ev1-grotesk:"EV1 Didone","EV1 Grotesk",serif}.mt-t{font-weight:700;letter-spacing:0}'
               '.mt-lbl{font-family:"EV1 Sans",sans-serif;font-weight:800;letter-spacing:.03em}',
    'ledger': 'body{--ev1-grotesk:"EV1 Sans","EV1 Grotesk",Arial,sans-serif}.mt-t{letter-spacing:-0.04em}.mt-lbl{font-weight:700}',
    'site': '.mt-t,.mt-lbl{text-transform:uppercase}.mt-lbl{letter-spacing:.06em}',
}

# ------------------------------------------------------------------ hooks
_init, _amb, _cap, _fin, _rev, _pbs, _pbb = L.init, L.ambient, L.captions_mt, L.finish_mt, L.reveal, L.PBS, L.PBB


def nm():
    return L.TH['name']


def init(dur, words, theme='gold'):
    c = _init(dur, words, theme)
    if theme in FONT_CSS:
        c.css.append(FONT_CSS[theme])
    return c


def PBS():
    return {'atlas': '0 24px 60px rgba(0,0,0,.55)', 'festive': '0 0 44px rgba(233,185,73,.45),0 26px 60px rgba(0,0,0,.55)',
            'ledger': '0 30px 70px rgba(15,23,42,.18)', 'site': '0 20px 50px rgba(0,0,0,.7)'}.get(nm()) or _pbs()


def PBB():
    return {'atlas': '12px solid #FFF4E0', 'festive': '5px solid #E9B949', 'ledger': '10px solid #FFFFFF',
            'site': '5px solid #FFC400'}.get(nm()) or _pbb()


_rk = [0]


def reveal(eid, t, kind='circle', d=0.5, origin='50% 62%'):
    if nm() not in NEWT:
        return _rev(eid, t, kind, d, origin)
    c = L.c
    t = fr(t)
    if kind == 'circle':
        kind = L.TH['kinds'][_rk[0] % len(L.TH['kinds'])]
        _rk[0] += 1
    if kind == 'push':
        c.pre.append(f'gsap.set("#{eid}",{{x:1080}});')
        c.at(f'tl.to("#{eid}",{{x:0,duration:{d},ease:"power3.inOut"}},{t:.4f});')
    elif kind in ('corner', 'irisTR', 'irisBL'):
        o = {'corner': '0% 0%', 'irisTR': '100% 0%', 'irisBL': '0% 100%'}[kind]
        c.pre.append(f'gsap.set("#{eid}",{{clipPath:"circle(0% at {o})"}});')
        c.at(f'tl.to("#{eid}",{{clipPath:"circle(160% at {o})",duration:{d + 0.1},ease:"power3.inOut"}},{t:.4f});')
    elif kind == 'flip':
        c.pre.append(f'gsap.set("#{eid}",{{rotationX:-90,transformPerspective:1400,transformOrigin:"50% 0%",opacity:0}});')
        c.at(f'tl.to("#{eid}",{{rotationX:0,opacity:1,duration:{d + 0.15},ease:"back.out(1.3)"}},{t:.4f});')
    elif kind == 'drop':
        c.pre.append(f'gsap.set("#{eid}",{{y:-1920}});')
        c.at(f'tl.to("#{eid}",{{y:0,duration:{d + 0.1},ease:"back.out(1.1)"}},{t:.4f});')
    elif kind == 'rise':
        c.pre.append(f'gsap.set("#{eid}",{{y:1920}});')
        c.at(f'tl.to("#{eid}",{{y:0,duration:{d},ease:"power4.out"}},{t:.4f});')
    elif kind == 'slam':
        c.pre.append(f'gsap.set("#{eid}",{{scale:1.45,opacity:0}});')
        c.at(f'tl.to("#{eid}",{{scale:1,opacity:1,duration:0.22,ease:"power4.in"}},{t:.4f});'
             f'tl.to("#{eid}",{{x:14,duration:0.04}},{t + 0.22:.4f});tl.to("#{eid}",{{x:-10,duration:0.04}},{t + 0.26:.4f});'
             f'tl.to("#{eid}",{{x:0,duration:0.05}},{t + 0.30:.4f});')
    elif kind == 'cutUp':
        c.pre.append(f'gsap.set("#{eid}",{{clipPath:"polygon(0% 112%,100% 100%,100% 100%,0% 112%)"}});')
        c.at(f'tl.to("#{eid}",{{clipPath:"polygon(0% 0%,100% -12%,100% 100%,0% 100%)",duration:{d},ease:"power3.inOut"}},{t:.4f});')
    else:
        _rev(eid, t, kind, d, origin)


def ambient(t0, t1, z, hue=0, photos=None):
    n = nm()
    if n not in NEWT:
        return _amb(t0, t1, z, hue, photos)
    c = L.c
    d = fr(t1) - fr(t0)
    html = [f'<div class="ev1-layer" style="background:{L.TH["amb"]}"></div>']
    mv = []
    if n == 'atlas':      # slowly turning wireframe globe + flight arcs drawing across the top
        g = c.uid('glb')
        lines = ''.join(f'<ellipse cx="540" cy="1480" rx="{rx}" ry="620" fill="none" stroke="#19C3B1" stroke-width="2" opacity=".35"/>'
                        for rx in (620, 470, 300, 120))
        lines += ''.join(f'<ellipse cx="540" cy="{1480 + y}" rx="{int(math.sqrt(max(620 ** 2 - y * y, 0)))}" ry="{int(40 * (1 - abs(y) / 700))}" fill="none" '
                         f'stroke="#19C3B1" stroke-width="2" opacity=".28"/>' for y in (-450, -250, 0, 250, 450))
        html.append(f'<svg width="1080" height="1920" style="position:absolute;left:0;top:0;opacity:.55">'
                    f'<defs><radialGradient id="{g}gr"><stop offset="0" stop-color="#19C3B1" stop-opacity=".18"/><stop offset="1" stop-color="#19C3B1" stop-opacity="0"/></radialGradient></defs>'
                    f'<circle cx="540" cy="1480" r="640" fill="url(#{g}gr)"/>'
                    f'<g id="{g}"><circle cx="540" cy="1480" r="620" fill="none" stroke="#19C3B1" stroke-width="3" opacity=".5"/>{lines}</g></svg>')
        for k in range(3):
            a = c.uid('arc')
            y0 = 260 + k * 120
            html.append(f'<svg width="1080" height="1920" style="position:absolute;left:0;top:0;opacity:.35"><path id="{a}" d="M -40 {y0 + 200} Q 540 {y0 - 160} 1120 {y0 + 140}" '
                        f'fill="none" stroke="#FFF4E0" stroke-width="3" stroke-dasharray="10 14"/></svg>')
            mv.append(('dash', a, d))
        mv.append(('rot', g, d))
    elif n == 'festive':  # bokeh lights twinkling + gold sparkles falling
        for k in range(11):
            i = c.uid('bk')
            x, y, sz = R.randint(-60, 1000), R.randint(80, 1700), R.randint(90, 230)
            col = R.choice(['#E9B949', '#FF6B6B', '#FFF8EC', '#E9B949'])
            html.append(f'<div id="{i}" style="position:absolute;left:{x}px;top:{y}px;width:{sz}px;height:{sz}px;border-radius:50%;'
                        f'background:{col};opacity:.14;filter:blur({R.randint(6, 16)}px)"></div>')
            mv.append(('twk', i, R.uniform(0.6, 1.4)))
        for k in range(26):
            i = c.uid('snw')
            x, y, sz = R.randint(10, 1070), R.randint(-200, 1500), R.randint(4, 11)
            html.append(f'<div id="{i}" style="position:absolute;left:{x}px;top:{y}px;width:{sz}px;height:{sz}px;border-radius:50%;'
                        f'background:#FFE7A3;opacity:{R.uniform(.35, .85):.2f};box-shadow:0 0 10px #E9B949"></div>')
            mv.append(('fall', i, R.randint(260, 620)))
    elif n == 'ledger':   # soft colour blobs + faint dot grid
        html.append('<div class="ev1-layer" style="opacity:.6;background-image:radial-gradient(rgba(15,23,42,.13) 2px,transparent 2.5px);background-size:54px 54px"></div>')
        for k, (col, x, y, sz) in enumerate([('#10B981', -160, 180, 640), ('#6D5DFC', 560, 1100, 720)]):
            i = c.uid('blb')
            html.append(f'<div id="{i}" style="position:absolute;left:{x}px;top:{y}px;width:{sz}px;height:{sz}px;border-radius:50%;background:{col};opacity:.13;filter:blur(110px)"></div>')
            mv.append(('drift', i, (140 if k else -140, -110 if k else 120)))
    else:                 # site: blueprint grid + a floor plan drawing itself + hazard corner
        html.append('<div class="ev1-layer" style="opacity:.9;background-image:linear-gradient(rgba(79,195,247,.09) 2px,transparent 2px),'
                    'linear-gradient(90deg,rgba(79,195,247,.09) 2px,transparent 2px);background-size:60px 60px"></div>')
        p = c.uid('pln')
        plan = 'M120 1500 H960 V1820 H120 Z M120 1640 H460 M460 1500 V1820 M700 1500 V1660 H960 M120 300 H420 V560 H120 Z M660 260 H960 V520'
        html.append(f'<svg width="1080" height="1920" style="position:absolute;left:0;top:0;opacity:.28"><path id="{p}" d="{plan}" fill="none" '
                    f'stroke="#4FC3F7" stroke-width="4" stroke-dasharray="4200" stroke-dashoffset="4200"/></svg>')
        html.append('<div style="position:absolute;right:-120px;top:120px;width:520px;height:46px;transform:rotate(38deg);opacity:.5;'
                    'background:repeating-linear-gradient(45deg,#FFC400 0 30px,#111 30px 60px)"></div>')
        mv.append(('draw', p, d))
    layer = L.layer(t0, t1, ''.join(html), z)
    T0 = fr(t0)
    for kind, i, v in mv:
        if kind == 'dash':
            c.at(f'tl.fromTo("#{i}",{{strokeDashoffset:0}},{{strokeDashoffset:-240,duration:{v:.4f},ease:"none",immediateRender:false}},{T0:.4f});')
        elif kind == 'rot':
            c.at(f'tl.fromTo("#{i}",{{rotation:0,svgOrigin:"540 1480"}},{{rotation:{6 * v:.2f},svgOrigin:"540 1480",duration:{v:.4f},ease:"none",immediateRender:false}},{T0:.4f});')
        elif kind == 'twk':
            reps = max(1, int(d / v))
            c.at(f'tl.to("#{i}",{{opacity:.32,duration:{v / 2:.3f},yoyo:true,repeat:{reps},ease:"sine.inOut"}},{T0:.4f});')
        elif kind == 'fall':
            c.at(f'tl.to("#{i}",{{y:{v},x:{R.randint(-40, 40)},duration:{d:.4f},ease:"none"}},{T0:.4f});')
        elif kind == 'drift':
            c.at(f'tl.to("#{i}",{{x:{v[0]},y:{v[1]},duration:{d:.4f},ease:"none"}},{T0:.4f});')
        elif kind == 'draw':
            c.at(f'tl.to("#{i}",{{strokeDashoffset:0,duration:{max(d * 0.8, 0.5):.4f},ease:"none"}},{T0:.4f});')
    return layer


# ------------------------------------------------------------------ captions
def captions_mt(words, ends_pad, emph=(), skip=(), y=1330, z=900):
    n = nm()
    if n not in NEWT:
        return _cap(words, ends_pad, emph, skip, y, z)
    c = L.c
    base = {'atlas': 72, 'festive': 70, 'ledger': 68, 'site': 74}[n]
    pad = {'atlas': 150, 'festive': 190, 'ledger': 110, 'site': 140}[n]
    MAXW = 900

    def skipped(t):
        return any(a <= t < b for a, b in skip)
    ws = [(w, s, e) for (w, s, e) in words if not skipped(s)]
    groups, cur = [], []
    for k, (w, s, e) in enumerate(ws):
        cur.append((w, s, e))
        nxt = ws[k + 1][1] if k + 1 < len(ws) else e
        chars = sum(len(x[0]) for x in cur) + len(cur)
        if len(cur) >= 3 or chars >= 17 or w[-1] in ',.?!' or nxt - e > 0.35 or k + 1 == len(ws):
            groups.append(cur); cur = []
    for gi, g in enumerate(groups):
        t0 = fr(g[0][1])
        nxt = groups[gi + 1][0][1] if gi + 1 < len(groups) else g[-1][2] + 0.4
        t1 = fr(max(min(nxt, g[-1][2] + 0.5), g[-1][1] + 0.2))
        gap = 40 if n == 'festive' else 26
        est = sum(len(w) * 0.70 for w, _, _ in g) * base + gap * (len(g) - 1) + pad
        size = int(base * min(1.0, MAXW / est))
        gap = int(gap * size / base)
        spans, fx = [], []
        for (w, s, e) in g:
            wid = c.uid('cw')
            money = any(ch.isdigit() for ch in w) or '₦' in w or norm(w) in ('naira', 'million', 'thousand')
            em = norm(w) in emph
            ts, te = max(t0, fr(s)), max(fr(e), fr(s) + 0.14)
            W = esc(w.upper())
            if n == 'atlas':
                col = '#FF6B4A' if (money or em) else '#071A2B'
                bar = c.uid('ul')
                spans.append(f'<span style="position:relative;display:inline-block;color:{col}">{W}'
                             f'<i id="{bar}" style="position:absolute;left:0;right:0;bottom:-8px;height:8px;border-radius:4px;background:#FF6B4A"></i></span>')
                c.pre.append(f'gsap.set("#{bar}",{{scaleX:0,transformOrigin:"0% 50%"}});')
                fx.append(f'tl.to("#{bar}",{{scaleX:1,duration:0.12,ease:"power2.out"}},{ts:.4f});tl.to("#{bar}",{{scaleX:0,duration:0.1}},{te:.4f});')
            elif n == 'festive':
                col = '#E9B949' if (money or em) else '#FFF8EC'
                spans.append(f'<span id="{wid}" style="display:inline-block;color:{col}">{W}</span>')
                fx.append(f'tl.to("#{wid}",{{color:"#FFD86B",textShadow:"0 0 18px rgba(255,216,107,.95)",duration:0.1}},{ts:.4f});'
                          f'tl.to("#{wid}",{{color:"{col}",textShadow:"0 0 0 rgba(0,0,0,0)",duration:0.15}},{te:.4f});')
            elif n == 'ledger':
                col = '#0E9F6E' if (money or em) else '#0F172A'
                spans.append(f'<span id="{wid}" style="display:inline-block;color:{col};padding:0 6px;border-radius:8px;background-color:rgba(16,185,129,0)">{W}</span>')
                fx.append(f'tl.set("#{wid}",{{backgroundColor:"rgba(16,185,129,.28)"}},{ts:.4f});tl.set("#{wid}",{{backgroundColor:"rgba(16,185,129,0)"}},{te:.4f});')
            else:  # site
                spans.append(f'<span id="{wid}" style="display:inline-block;color:#111;padding:2px 8px;background-color:rgba(17,17,17,0);'
                             f'{"font-size:" + str(int(size * 1.12)) + "px;" if (money or em) else ""}">{W}</span>')
                fx.append(f'tl.set("#{wid}",{{backgroundColor:"#111",color:"#FFC400"}},{ts:.4f});tl.set("#{wid}",{{backgroundColor:"rgba(17,17,17,0)",color:"#111"}},{te:.4f});')
        gid = c.uid('cg')
        inner = ''.join(spans)
        if n == 'atlas':      # cream luggage tag with a punched hole; swings in
            box = (f'<div id="{gid}" style="position:relative;display:flex;justify-content:center;align-items:center;gap:{gap}px;'
                   f'font:900 {size}px/1.05 var(--ev1-sans);letter-spacing:-0.01em;white-space:nowrap;background:#FFF4E0;'
                   f'padding:18px 36px 22px 78px;border-radius:16px 30px 30px 16px;box-shadow:0 14px 34px rgba(0,0,0,.45);transform-origin:0% 50%">'
                   f'<b style="position:absolute;left:24px;top:50%;width:26px;height:26px;margin-top:-13px;border-radius:50%;background:#071A2B;box-shadow:0 0 0 5px #FF6B4A"></b>{inner}</div>')
            fx.insert(0, f'tl.fromTo("#{gid}",{{rotation:-9,x:-40,opacity:0}},{{rotation:0,x:0,opacity:1,duration:0.5,ease:"elastic.out(1,0.55)",immediateRender:false}},{t0:.4f});')
        elif n == 'festive':  # red ribbon banner with notched ends; unrolls
            box = (f'<div id="{gid}" style="display:flex;justify-content:center;align-items:center;gap:{gap}px;font:700 {size}px/1.1 var(--ev1-didone);'
                   f'letter-spacing:.02em;white-space:nowrap;background:linear-gradient(180deg,#C8193A,#9C0F2B);border-top:5px solid #E9B949;border-bottom:5px solid #E9B949;'
                   f'padding:16px 84px 18px;clip-path:polygon(0 0,100% 0,95% 50%,100% 100%,0 100%,5% 50%);filter:drop-shadow(0 12px 24px rgba(0,0,0,.5))">{inner}</div>')
            fx.insert(0, f'tl.fromTo("#{gid}",{{scaleX:0.2,opacity:0}},{{scaleX:1,opacity:1,duration:0.24,ease:"back.out(1.8)",immediateRender:false}},{t0:.4f});')
        elif n == 'ledger':   # white chat bubble with a tail; pops up from the bottom-left
            box = (f'<div id="{gid}" style="display:flex;justify-content:center;align-items:center;gap:{gap}px;font:800 {size}px/1.1 var(--ev1-sans);'
                   f'letter-spacing:-0.02em;white-space:nowrap;background:#FFFFFF;padding:22px 34px 24px;border-radius:34px 34px 34px 8px;'
                   f'box-shadow:0 16px 40px rgba(15,23,42,.16);border:1.5px solid #E2E8F0;transform-origin:0% 100%">{inner}</div>')
            fx.insert(0, f'tl.fromTo("#{gid}",{{scale:0.6,y:30,opacity:0}},{{scale:1,y:0,opacity:1,duration:0.22,ease:"back.out(2.2)",immediateRender:false}},{t0:.4f});')
        else:                 # site: yellow hazard tape pulled in from the left
            box = (f'<div id="{gid}" style="position:relative;display:flex;justify-content:center;align-items:center;gap:{gap}px;font:700 {size}px/1.05 var(--ev1-grotesk);'
                   f'text-transform:uppercase;letter-spacing:.01em;white-space:nowrap;background:#FFC400;padding:16px 70px 18px;'
                   f'box-shadow:0 12px 30px rgba(0,0,0,.55)">'
                   f'<b style="position:absolute;left:0;top:0;bottom:0;width:40px;background:repeating-linear-gradient(45deg,#111 0 12px,#FFC400 12px 24px)"></b>'
                   f'<b style="position:absolute;right:0;top:0;bottom:0;width:40px;background:repeating-linear-gradient(45deg,#111 0 12px,#FFC400 12px 24px)"></b>{inner}</div>')
            fx.insert(0, f'tl.fromTo("#{gid}",{{x:-1150}},{{x:0,duration:0.22,ease:"power4.out",immediateRender:false}},{t0:.4f});')
        if n == 'site':
            box = f'<div style="transform:rotate(-1.5deg)">{box}</div>'
        html = f'<div style="position:absolute;left:0;top:{y}px;width:1080px;display:flex;justify-content:center">{box}</div>'
        c.clip(t0, t1, html, z, cls='', style='position:absolute;left:0;top:0;width:1080px;height:1920px')
        for f_ in fx:
            c.at(f_)


# ------------------------------------------------------------------ frame overlays (progress)
def finish_mt(vo_end, dur):
    n = nm()
    if n not in NEWT:
        return _fin(vo_end, dur)
    c = L.c
    t0, t1 = 0.0, fr(vo_end) + 0.2
    full_style = 'position:absolute;left:0;top:0;width:1080px;height:1920px'
    if n == 'atlas':      # airmail stripes round the edge; a plane flies along the bottom as the progress bar
        stripe = 'repeating-linear-gradient(45deg,#FF6B4A 0 22px,#FFF4E0 22px 44px,#19C3B1 44px 66px,#FFF4E0 66px 88px)'
        edges = ''.join(f'<div style="position:absolute;{p};background:{stripe}"></div>' for p in (
            'left:0;top:0;width:1080px;height:14px', 'left:0;bottom:0;width:1080px;height:14px',
            'left:0;top:0;width:14px;height:1920px', 'right:0;top:0;width:14px;height:1920px'))
        pl, tr = c.uid('pln'), c.uid('trl')
        plane = (f'<svg id="{pl}" width="58" height="58" viewBox="0 0 24 24" style="position:absolute;left:24px;top:1838px">'
                 f'<path d="M21 16v-2l-8-5V3.5a1.5 1.5 0 0 0-3 0V9l-8 5v2l8-2.5V19l-2 1.5V22l3.5-1 3.5 1v-1.5L13 19v-5.5z" fill="#FFF4E0" transform="rotate(90 12 12)"/></svg>')
        trail = f'<div id="{tr}" style="position:absolute;left:30px;top:1866px;width:1000px;height:0;border-top:4px dashed rgba(255,244,224,.7)"></div>'
        c.clip(t0, t1, edges + trail + plane, z=960, cls='', style=full_style)
        c.pre.append(f'gsap.set("#{tr}",{{scaleX:0,transformOrigin:"0% 50%"}});')
        c.at(f'tl.to("#{pl}",{{x:960,duration:{t1 - t0:.3f},ease:"none"}},{t0:.4f});tl.to("#{tr}",{{scaleX:0.97,duration:{t1 - t0:.3f},ease:"none"}},{t0:.4f});')
    elif n == 'festive':  # fairy lights; the top string switches on bulb by bulb as the progress bar
        top, bot, ids = [], [], []
        N = 16
        for k in range(N):
            x = 40 + k * (1000 / (N - 1))
            yt = 40 + 26 * math.sin(math.pi * (k % 4) / 4)
            col = ['#E9B949', '#FF5A5A', '#FFF8EC', '#3DDC97'][k % 4]
            i = c.uid('bt')
            top.append(f'<div id="{i}" style="position:absolute;left:{x - 13:.0f}px;top:{yt:.0f}px;width:26px;height:34px;border-radius:50% 50% 50% 50%/60% 60% 40% 40%;'
                       f'background:{col};opacity:.22;box-shadow:0 0 0 rgba(0,0,0,0)"></div>')
            ids.append((i, col, t0 + (t1 - t0) * k / N))
            j = c.uid('bb')
            bot.append(f'<div id="{j}" style="position:absolute;left:{x - 10:.0f}px;top:{1858 - 22 * math.sin(math.pi * (k % 4) / 4):.0f}px;width:20px;height:26px;border-radius:50%;'
                       f'background:{col};opacity:.75;box-shadow:0 0 16px {col}"></div>')
            c.at(f'tl.to("#{j}",{{opacity:.25,duration:{R.uniform(.5, .9):.2f},yoyo:true,repeat:{int((t1 - t0) / 0.8)},ease:"sine.inOut"}},{t0 + R.uniform(0, .6):.3f});')
        wire = ('<svg width="1080" height="1920" style="position:absolute;left:0;top:0"><path d="M0 36 Q 135 70 270 36 T 540 36 T 810 36 T 1080 36" fill="none" stroke="#3B2A10" stroke-width="3"/>'
                '<path d="M0 1880 Q 135 1846 270 1880 T 540 1880 T 810 1880 T 1080 1880" fill="none" stroke="#3B2A10" stroke-width="3"/></svg>')
        c.clip(t0, t1, wire + ''.join(top) + ''.join(bot), z=960, cls='', style=full_style)
        for i, col, tt in ids:
            c.at(f'tl.to("#{i}",{{opacity:1,boxShadow:"0 0 22px {col}",duration:0.25}},{tt:.4f});')
    elif n == 'ledger':   # story-style segmented progress at the top
        N = 8
        segs, ids = [], []
        w = (1000 - (N - 1) * 10) / N
        for k in range(N):
            i = c.uid('sg')
            segs.append(f'<div style="position:absolute;left:{40 + k * (w + 10):.0f}px;top:34px;width:{w:.0f}px;height:8px;border-radius:4px;background:rgba(15,23,42,.14);overflow:hidden">'
                        f'<div id="{i}" style="width:100%;height:100%;background:#0F172A"></div></div>')
            ids.append(i)
            c.pre.append(f'gsap.set("#{i}",{{scaleX:0,transformOrigin:"0% 50%"}});')
        c.clip(t0, t1, ''.join(segs), z=960, cls='', style=full_style)
        seg_d = (t1 - t0) / N
        for k, i in enumerate(ids):
            c.at(f'tl.to("#{i}",{{scaleX:1,duration:{seg_d:.3f},ease:"none"}},{t0 + k * seg_d:.4f});')
    else:                 # site: hazard-stripe progress bar + a measuring ruler on the left edge
        pb = c.uid('hz')
        ticks = ''.join(f'<div style="position:absolute;left:0;top:{y}px;width:{26 if y % 200 == 0 else 14}px;height:3px;background:rgba(255,255,255,.55)"></div>'
                        for y in range(100, 1800, 50))
        bar = (f'<div style="position:absolute;left:0;bottom:0;width:1080px;height:20px;background:rgba(0,0,0,.6)">'
               f'<div id="{pb}" style="width:100%;height:100%;background:repeating-linear-gradient(45deg,#FFC400 0 18px,#111 18px 36px)"></div></div>')
        c.pre.append(f'gsap.set("#{pb}",{{scaleX:0,transformOrigin:"0% 50%"}});')
        c.clip(t0, t1, ticks + bar, z=960, cls='', style=full_style)
        c.at(f'tl.to("#{pb}",{{scaleX:1,duration:{t1 - t0:.3f},ease:"none"}},{t0:.4f});')
    c.clip(fr(vo_end) + 0.2, dur, '<div class="ev1-layer ev1-black"></div>', z=980)
    c.write('index.html', 'assets/ev1/tokens.css', title='Resin Mastery Academy ad')
    c.write_cues('sfx-cues.txt')


L.init, L.PBS, L.PBB, L.reveal, L.ambient, L.captions_mt, L.finish_mt = init, PBS, PBB, reveal, ambient, captions_mt, finish_mt


# ------------------------------------------------------------------ CTA (any theme; text follows what is said)
def cta2(t0, t1, text='CLICK THE LINK BELOW', z=850):
    c = L.c
    sid, aid = c.uid('cta'), c.uid('arw')
    n = nm()
    fill, line, txt = {'neon': ('#FF3D9A', '#26E6FF', '#fff'), 'paper': ('#FF5A1F', '#14110F', '#14110F'),
                       'navy': ('#F2B705', '#1E6BFF', '#0A1A3F'), 'atlas': ('#FF6B4A', '#19C3B1', '#FFF4E0'),
                       'festive': ('#C8193A', '#E9B949', '#FFF8EC'), 'ledger': ('#0E9F6E', '#0F172A', '#FFFFFF'),
                       'site': ('#111111', '#FFC400', '#FFC400')}.get(n, ('#FFD400', '#111', '#111'))
    shadow = {'navy': '0 0 0 6px #0A1A3F,0 14px 40px rgba(30,107,255,.7)', 'neon': '0 0 36px rgba(255,61,154,.8)',
              'festive': '0 0 30px rgba(233,185,73,.7)', 'ledger': '0 18px 40px rgba(15,23,42,.25)'}.get(n, '0 12px 0 ' + line)
    afill = line if n in ('atlas', 'festive', 'site') else fill
    arrow = (f'<svg viewBox="0 0 120 150" width="170" height="214" style="display:block;margin-top:10px">'
             f'<path d="M42 6 H78 V78 H112 L60 142 L8 78 H42 Z" fill="{afill}" stroke="{txt if n == "site" else line}" stroke-width="7" stroke-linejoin="round"/></svg>')
    size = min(64, int(900 / (len(text) * 0.66)))
    pill = (f'<div style="position:relative;background:{fill};color:{txt};border:7px solid {line};border-radius:{8 if n == "site" else 40}px;padding:20px 38px;'
            f'font:900 {size}px/1 var(--ev1-sans);letter-spacing:-0.01em;white-space:nowrap;box-shadow:{shadow}">{esc(text)}</div>')
    ring = ''
    rid = None
    if n == 'ledger':  # a tap ripple on the button
        rid = c.uid('rp')
        ring = f'<div id="{rid}" style="position:absolute;left:50%;top:50%;width:90px;height:90px;margin:-45px 0 0 -45px;border-radius:50%;border:6px solid #0E9F6E;opacity:0"></div>'
    inner = (f'<div id="{sid}" style="position:absolute;left:0;top:1500px;width:1080px;display:flex;flex-direction:column;align-items:center;'
             f'transform-origin:50% 40%"><div style="position:relative;transform:rotate(-2deg)">{pill}{ring}</div><div id="{aid}">{arrow}</div></div>')
    c.clip(t0, t1, inner, z, cls='', style='position:absolute;left:0;top:0;width:1080px;height:1920px')
    c.pre.append(f'gsap.set("#{sid}",{{scale:0.3,opacity:0}});')
    c.at(f'tl.fromTo("#{sid}",{{scale:0.3,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(2.2)",immediateRender:false}},{fr(t0):.4f});')
    k_n = max(1, int((fr(t1) - fr(t0) - 0.35) / 0.5))
    for k in range(k_n):
        c.at(f'tl.to("#{aid}",{{y:26,duration:0.25,ease:"power1.inOut"}},{fr(t0) + 0.35 + k * 0.5:.4f});'
             f'tl.to("#{aid}",{{y:0,duration:0.25,ease:"power1.inOut"}},{fr(t0) + 0.6 + k * 0.5:.4f});')
    if rid:
        c.at(f'tl.fromTo("#{rid}",{{scale:0.3,opacity:.9}},{{scale:3.2,opacity:0,duration:0.6,repeat:{max(0, k_n // 2)},repeatDelay:0.4,ease:"power2.out",immediateRender:false}},{fr(t0) + 0.4:.4f});')
    L._sfx['cta'] += 1
    if L._sfx['cta'] == 1:
        c.cue(t0, f'{L.U}/SFX_sting.mp3', 0.24)


# ------------------------------------------------------------------ NEW ANIMATIONS
def _title(c, text, y, size, color, t, html, extra=''):
    tid = c.uid('tt')
    html.append(L.flex_text(tid, text, y, size, color=color, extra=extra))
    return tid


def typewriter(t0, t1, text, z=None, y=760, size=110, t_start=None, cps=22, color=None, bg=True):
    """Big headline typed letter by letter with a blinking block cursor. text may contain | for a line break."""
    c = L.c
    z = z or L.zn(8)
    if bg:
        ambient(t0, t1, z)
    lines = text.split('|')
    size = L.fit(text, size)
    color = color or L.FG
    ids = []
    html = []
    for k, ln in enumerate(lines):
        i = c.uid('tw')
        ids.append((i, ln))
        html.append(f'<div class="mt-flex" style="top:{y + k * int(size * 1.15)}px"><div class="mt-t" style="font-size:{size}px;color:{color if k % 2 == 0 else L.GOLD};'
                    f'min-height:{size}px"><span id="{i}"></span><span id="{i}c" style="display:inline-block;width:{int(size * 0.45)}px;height:{int(size * 0.9)}px;'
                    f'margin-left:8px;background:{L.GOLD};vertical-align:-8%;opacity:0"></span></div></div>')
    L.layer(t0, t1, ''.join(html), z + 1)
    t = fr(t_start or t0 + 0.15)
    for i, ln in ids:
        c.at(f'tl.set("#{i}c",{{opacity:1}},{t:.4f});')
        for j in range(1, len(ln) + 1):
            c.at(f'tl.set("#{i}",{{textContent:{json.dumps(ln[:j])}}},{t + j / cps:.4f});')
        t += len(ln) / cps
        c.at(f'tl.set("#{i}c",{{opacity:0}},{t + 0.05:.4f});')
    last = ids[-1][0]
    blinks = int((fr(t1) - t) / 0.5)
    for b in range(blinks):
        c.at(f'tl.set("#{last}c",{{opacity:{1 if b % 2 == 0 else 0}}},{t + 0.05 + b * 0.5:.4f});')


def stamp(t, t1, text, x=540, y=900, rot=-12, color=None, size=78, z=880, sound=True, sub=None):
    """Passport / approval stamp that slams onto the screen (with the theme's hit sound)."""
    c = L.c
    color = color or L.GOLD
    sid = c.uid('stp')
    sub_html = f'<div style="font:400 {int(size * 0.36)}px/1 var(--ev1-mono);letter-spacing:.2em;margin-top:8px">{esc(sub)}</div>' if sub else ''
    html = (f'<div style="position:absolute;left:0;top:{y}px;width:1080px;display:flex;justify-content:center">'
            f'<div style="transform:translateX({x - 540}px) rotate({rot}deg)"><div id="{sid}" style="color:{color};border:8px solid {color};outline:3px solid {color};outline-offset:6px;'
            f'border-radius:18px;padding:16px 34px;text-align:center;font:900 {size}px/1 var(--ev1-sans);letter-spacing:.04em;white-space:nowrap;'
            f'opacity:0">{esc(text)}{sub_html}</div></div></div>')
    c.clip(fr(t), fr(t1), html, z, cls='', style='position:absolute;left:0;top:0;width:1080px;height:1920px')
    c.at(f'tl.fromTo("#{sid}",{{scale:2.6,opacity:0}},{{scale:1,opacity:.94,duration:0.16,ease:"power4.in",immediateRender:false}},{fr(t):.4f});')
    if sound:
        c.cue(max(0, fr(t) + 0.1), f'{L.U}/{L.SFXSET[nm()][1]}.mp3', 0.26)


def route_map(t0, t1, origin, dests, z=None, title=None, title_t=None):
    """Flight routes drawing from the origin pin to each destination, a plane flying each arc.
    origin = (label, (x,y)); dests = [(label, t_on, (x,y))]"""
    c = L.c
    z = z or L.zn(8)
    ambient(t0, t1, z)
    (olab, (ox, oy)) = origin
    svg, html, plan = [], [], []
    for k, (lab, ton, (dx, dy)) in enumerate(dests):
        p = c.uid('rt')
        cx, cy = (ox + dx) / 2 + (80 if dx > ox else -80), min(oy, dy) - 260
        L_ = 1400
        svg.append(f'<path id="{p}" d="M{ox} {oy} Q {cx:.0f} {cy:.0f} {dx} {dy}" fill="none" stroke="{L.GOLD}" stroke-width="7" stroke-linecap="round" '
                   f'stroke-dasharray="{L_}" stroke-dashoffset="{L_}"/>')
        pin, chip, pl = c.uid('pn'), c.uid('ch'), c.uid('pl')
        html.append(f'<div id="{pin}" style="position:absolute;left:{dx - 22}px;top:{dy - 22}px;width:44px;height:44px;border-radius:50%;background:{L.GOLD};'
                    f'box-shadow:0 0 0 10px rgba(255,107,74,.25)"></div>'
                    f'<div id="{chip}" style="position:absolute;left:{dx - 150}px;top:{dy - 104}px;width:300px;display:flex;justify-content:center">'
                    f'<div style="background:#FFF4E0;color:#071A2B;font:700 40px/1 var(--ev1-mono);padding:12px 22px;border-radius:12px;white-space:nowrap;'
                    f'box-shadow:0 10px 26px rgba(0,0,0,.4)">{esc(lab)}</div></div>'
                    f'<svg id="{pl}" width="64" height="64" viewBox="0 0 24 24" style="position:absolute;left:{ox - 32}px;top:{oy - 32}px;opacity:0">'
                    f'<path d="M21 16v-2l-8-5V3.5a1.5 1.5 0 0 0-3 0V9l-8 5v2l8-2.5V19l-2 1.5V22l3.5-1 3.5 1v-1.5L13 19v-5.5z" fill="#FFF4E0"/></svg>')
        plan.append((p, pin, chip, pl, ton, (ox, oy), (cx, cy), (dx, dy)))
    oid = c.uid('or')
    html.append(f'<div id="{oid}" style="position:absolute;left:{ox - 34}px;top:{oy - 34}px;width:68px;height:68px;border-radius:50%;background:#19C3B1;'
                f'box-shadow:0 0 0 14px rgba(25,195,177,.3),0 0 40px #19C3B1"></div>'
                f'<div style="position:absolute;left:{ox - 200}px;top:{oy + 52}px;width:400px;display:flex;justify-content:center">'
                f'<div style="background:#19C3B1;color:#071A2B;font:900 46px/1 var(--ev1-sans);padding:14px 26px;border-radius:14px">{esc(olab)}</div></div>')
    if title:
        tid = c.uid('rtt')
        html.append(L.flex_text(tid, title, 1450, 84, color=L.FG))
    L.layer(t0, t1, f'<svg width="1080" height="1920" style="position:absolute;left:0;top:0">{"".join(svg)}</svg>' + ''.join(html), z + 1)
    L.pop(oid, fr(t0) + 0.15, 0.3, 0.3)
    if title:
        L.pop(tid, title_t or fr(t0) + 0.2, 0.3, 0.7)
    for p, pin, chip, pl, ton, (ax, ay), (cx, cy), (bx, by) in plan:
        d = 0.75
        ton = fr(ton) - 0.25
        c.at(f'tl.to("#{p}",{{strokeDashoffset:0,duration:{d},ease:"power2.inOut"}},{ton:.4f});')
        pts = []
        for j in range(9):
            u = j / 8
            x = (1 - u) ** 2 * ax + 2 * (1 - u) * u * cx + u * u * bx
            y = (1 - u) ** 2 * ay + 2 * (1 - u) * u * cy + u * u * by
            tx = 2 * (1 - u) * (cx - ax) + 2 * u * (bx - cx)
            ty = 2 * (1 - u) * (cy - ay) + 2 * u * (by - cy)
            pts.append((x - ax, y - ay, math.degrees(math.atan2(ty, tx)) + 90))
        c.at(f'tl.set("#{pl}",{{opacity:1,x:0,y:0,rotation:{pts[0][2]:.1f}}},{ton:.4f});')
        for j in range(1, 9):
            x, y, r = pts[j]
            c.at(f'tl.to("#{pl}",{{x:{x:.1f},y:{y:.1f},rotation:{r:.1f},duration:{d / 8:.4f},ease:"none"}},{ton + (j - 1) * d / 8:.4f});')
        c.at(f'tl.to("#{pl}",{{opacity:0,duration:0.15}},{ton + d:.4f});')
        L.pop(pin, ton + d - 0.05, 0.25, 0.2)
        L.pop(chip, ton + d, 0.3, 0.5, 20)


def postcard(t0, t1, photo, z=None, label=None, top=300, w=860, h=1000, tilt=-4, kind='push', postmark=True):
    """Photo as a postcard: thick cream border, a coral stamp corner and a wavy postmark; slow push-in."""
    c = L.c
    z = z or L.zn(8)
    ambient(t0, t1, z)
    iid, cid_ = c.uid('pc'), c.uid('pcw')
    left = (1080 - w) // 2
    stampbox = (f'<div style="position:absolute;right:26px;top:26px;width:120px;height:146px;background:#FF6B4A;border:6px dashed #FFF4E0;'
                f'outline:4px solid #FF6B4A;display:flex;align-items:center;justify-content:center;font:900 30px/1 var(--ev1-sans);color:#FFF4E0">NG</div>')
    pm = ('<svg width="300" height="140" style="position:absolute;right:110px;top:70px;opacity:.8"><circle cx="70" cy="70" r="56" fill="none" stroke="#071A2B" stroke-width="5"/>'
          '<path d="M140 40 q20 -14 40 0 t40 0 t40 0 M140 70 q20 -14 40 0 t40 0 t40 0 M140 100 q20 -14 40 0 t40 0 t40 0" fill="none" stroke="#071A2B" stroke-width="5"/></svg>') if postmark else ''
    lab = (f'<div style="position:absolute;left:0;right:0;top:-96px;display:flex;justify-content:center"><div class="mt-lbl" style="background:#FFF4E0;color:#071A2B;'
           f'padding:14px 26px;border-radius:12px;font-size:44px">{esc(label)}</div></div>') if label else ''
    html = (f'<div id="{cid_}" style="position:absolute;left:0;top:0;width:1080px;height:1920px">'
            f'<div style="position:absolute;left:{left}px;top:{top}px;width:{w}px;height:{h}px;background:#FFF4E0;padding:22px 22px 22px;box-sizing:border-box;'
            f'box-shadow:{PBS()};border-radius:10px;transform:rotate({tilt}deg)"><div style="position:relative;width:100%;height:100%;overflow:hidden;border-radius:4px">'
            f'<img id="{iid}" src="assets/img/{photo}.jpg" style="width:100%;height:100%;object-fit:cover"></div>{stampbox}{pm}{lab}</div></div>')
    L.layer(t0, t1, html, z + 1)
    reveal(cid_, t0, kind, 0.5)
    c.at(f'tl.fromTo("#{iid}",{{scale:1.0}},{{scale:1.12,duration:{fr(t1) - fr(t0):.4f},ease:"none",immediateRender:false}},{fr(t0):.4f});')
    return cid_


def phone(t0, t1, photos, z=None, title='CATALOG', t_scroll=None, kind='rise', label_color=None, light=False):
    """A phone in the middle showing a 2-column product catalog that scrolls."""
    c = L.c
    z = z or L.zn(8)
    ambient(t0, t1, z)
    pid, gid = c.uid('ph'), c.uid('pg')
    tiles = ''.join(f'<div style="width:236px;height:300px;border-radius:18px;overflow:hidden;background:#ddd"><img src="assets/img/{p}.jpg" '
                    f'style="width:100%;height:100%;object-fit:cover"></div>' for p in photos)
    rows = (len(photos) + 1) // 2
    html = (f'<div id="{pid}" style="position:absolute;left:250px;top:250px;width:580px;height:1150px;border-radius:70px;background:#0B0B10;'
            f'box-shadow:0 40px 90px rgba(0,0,0,.45),0 0 0 3px rgba(255,255,255,.15) inset">'
            f'<div style="position:absolute;left:18px;top:18px;right:18px;bottom:18px;border-radius:54px;overflow:hidden;background:#F7F7F9">'
            f'<div style="position:absolute;left:0;top:0;right:0;height:120px;background:#FFFFFF;z-index:2;display:flex;align-items:flex-end;justify-content:center;padding-bottom:20px;'
            f'font:800 36px/1 var(--ev1-sans);color:#0F172A;letter-spacing:.06em;border-bottom:1px solid #E2E8F0">{esc(title)}</div>'
            f'<div id="{gid}" style="position:absolute;left:24px;top:140px;width:500px;display:flex;flex-wrap:wrap;gap:20px 24px">{tiles}</div></div>'
            f'<div style="position:absolute;left:50%;top:30px;width:150px;height:34px;margin-left:-75px;border-radius:20px;background:#0B0B10;z-index:3"></div></div>')
    L.layer(t0, t1, html, z + 1)
    reveal(pid, t0, kind, 0.55)
    travel = max(0, rows * 320 - 900)
    if travel:
        ts = fr(t_scroll or t0 + 0.8)
        c.at(f'tl.to("#{gid}",{{y:-{travel},duration:{max(fr(t1) - ts - 0.2, 0.6):.4f},ease:"power1.inOut"}},{ts:.4f});')
    return pid


def confetti(t, x=540, y=900, n=40, colors=('#E9B949', '#FF5A5A', '#FFF8EC', '#3DDC97'), z=870, dur=1.8):
    c = L.c
    html, moves = [], []
    for k in range(n):
        i = c.uid('cf')
        w, h = R.randint(12, 22), R.randint(18, 34)
        html.append(f'<div id="{i}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{R.choice(colors)};border-radius:3px;opacity:0"></div>')
        ang = R.uniform(-math.pi * 0.95, -math.pi * 0.05)
        sp = R.uniform(320, 720)
        moves.append((i, math.cos(ang) * sp, math.sin(ang) * sp, R.randint(-540, 540)))
    c.clip(fr(t), fr(t) + dur, ''.join(html), z, cls='', style='position:absolute;left:0;top:0;width:1080px;height:1920px')
    for i, dx, dy, rot in moves:
        c.at(f'tl.set("#{i}",{{opacity:1}},{fr(t):.4f});'
             f'tl.to("#{i}",{{x:{dx:.0f},y:{dy:.0f},rotation:{rot},duration:0.5,ease:"power2.out"}},{fr(t):.4f});'
             f'tl.to("#{i}",{{y:{dy + 700:.0f},x:{dx * 1.3:.0f},rotation:{rot * 2},opacity:0,duration:{dur - 0.55:.3f},ease:"power1.in"}},{fr(t) + 0.5:.4f});')


def giftbox(t0, t1, photo, t_open, z=None, label=None, label_t=None):
    """A wrapped gift box; the lid flies off on t_open, the product photo rises out, confetti bursts."""
    c = L.c
    z = z or L.zn(10)
    ambient(t0, t1, z)
    bid, lid, phid, lab = c.uid('gb'), c.uid('gl'), c.uid('gp'), c.uid('gt')
    bow = ('<div style="position:absolute;left:50%;top:-74px;width:220px;height:90px;margin-left:-110px">'
           '<div style="position:absolute;left:0;top:10px;width:110px;height:70px;border-radius:50% 10% 50% 50%;border:16px solid #E9B949;box-sizing:border-box;transform:rotate(-14deg)"></div>'
           '<div style="position:absolute;right:0;top:10px;width:110px;height:70px;border-radius:10% 50% 50% 50%;border:16px solid #E9B949;box-sizing:border-box;transform:rotate(14deg)"></div></div>')
    html = (f'<div id="{phid}" style="position:absolute;left:250px;top:330px;width:580px;height:760px;border-radius:22px;overflow:hidden;border:{PBB()};box-shadow:{PBS()}">'
            f'<img src="assets/img/{photo}.jpg" style="width:100%;height:100%;object-fit:cover"></div>'
            f'<div id="{bid}" style="position:absolute;left:230px;top:1020px;width:620px;height:420px;background:linear-gradient(180deg,#C8193A,#8E0C25);border-radius:12px;'
            f'box-shadow:0 30px 60px rgba(0,0,0,.5)"><div style="position:absolute;left:50%;top:0;bottom:0;width:86px;margin-left:-43px;background:#E9B949"></div></div>'
            f'<div id="{lid}" style="position:absolute;left:200px;top:930px;width:680px;height:120px;background:linear-gradient(180deg,#D92245,#A3102D);border-radius:12px;'
            f'box-shadow:0 10px 24px rgba(0,0,0,.4)"><div style="position:absolute;left:50%;top:0;bottom:0;width:86px;margin-left:-43px;background:#E9B949"></div>{bow}</div>')
    if label:
        html += L.flex_text(lab, label, 220, 74, color=L.GOLD, extra='letter-spacing:.04em;text-shadow:0 8px 30px rgba(0,0,0,.6)')
    L.layer(t0, t1, html, z + 1)
    L.pop(bid, fr(t0) + 0.05, 0.4, 0.5, 200)
    L.pop(lid, fr(t0) + 0.12, 0.4, 0.5, 200)
    to = fr(t_open)
    c.pre.append(f'gsap.set("#{phid}",{{y:640,scale:0.7,opacity:0}});')
    c.at(f'tl.to("#{lid}",{{y:-620,x:-180,rotation:-32,opacity:0,duration:0.55,ease:"power2.out"}},{to:.4f});'
         f'tl.to("#{phid}",{{y:0,scale:1,opacity:1,duration:0.6,ease:"back.out(1.4)"}},{to + 0.08:.4f});')
    confetti(to + 0.05, 540, 1000, 44, z=z + 3)
    if label:
        L.pop(lab, label_t or to + 0.2, 0.3, 0.6)


def baubles(t0, t1, items, z=None, title=None, title_t=None):
    """Products hang like Christmas baubles on strings and swing in, one per word. items = [(photo, label, t_on)]"""
    c = L.c
    z = z or L.zn(8)
    ambient(t0, t1, z)
    html, ids = [], []
    n = len(items)
    cols = min(n, 3)
    for k, (photo, lab, ton) in enumerate(items):
        r_, c_ = divmod(k, cols)
        size = 270 if n > 3 else 320
        x = 540 + (c_ - (cols - 1) / 2) * (size + 34) - size / 2
        y = 400 + r_ * (size + 190) + (40 if c_ % 2 else 0)
        i = c.uid('bl')
        html.append(f'<div id="{i}" style="position:absolute;left:{x:.0f}px;top:{y - 420 if r_ == 0 else y - 300:.0f}px;width:{size}px;transform-origin:50% 0%">'
                    f'<div style="margin:0 auto;width:3px;height:{420 if r_ == 0 else 300}px;background:linear-gradient(#E9B949,#B88A2A)"></div>'
                    f'<div style="margin:-6px auto 0;width:60px;height:34px;border-radius:8px 8px 4px 4px;background:linear-gradient(90deg,#B88A2A,#F5D57A,#B88A2A)"></div>'
                    f'<div style="width:{size}px;height:{size}px;border-radius:50%;overflow:hidden;border:7px solid #E9B949;box-shadow:0 0 40px rgba(233,185,73,.45),0 20px 40px rgba(0,0,0,.5)">'
                    f'<img src="assets/img/{photo}.jpg" style="width:100%;height:100%;object-fit:cover"></div>'
                    f'<div class="mt-lbl" style="margin-top:14px;text-align:center;color:#FFF8EC;font-size:{L.fit(lab, 40, size + 40)}px">{esc(lab)}</div></div>')
        ids.append((i, ton))
    if title:
        tid = c.uid('btt')
        html.append(L.flex_text(tid, title, 200, 76, color=L.GOLD))
    L.layer(t0, t1, ''.join(html), z + 1)
    if title:
        L.pop(tid, title_t or fr(t0) + 0.15, 0.3, 0.7)
    for i, ton in ids:
        c.pre.append(f'gsap.set("#{i}",{{y:-1700}});')
        c.at(f'tl.to("#{i}",{{y:0,duration:0.45,ease:"power3.out"}},{fr(ton) - 0.1:.4f});'
             f'tl.fromTo("#{i}",{{rotation:16}},{{rotation:0,duration:1.6,ease:"elastic.out(1,0.3)",immediateRender:false}},{fr(ton) - 0.1:.4f});')


def barchart(t0, t1, bars, total, z=None, title=None, title_t=None, maxv=None):
    """Bars grow on their words, each value counts up; the total counts up underneath.
    bars = [(label, value, t_on)], total = dict(pre, v, label, t, d)"""
    c = L.c
    z = z or L.zn(8)
    ambient(t0, t1, z)
    maxv = maxv or max(v for _, v, _ in bars)
    html, ids = [], []
    card = c.uid('bc')
    n = len(bars)
    bw, gap, H = 120, 40, 520
    left0 = (1080 - (n * bw + (n - 1) * gap)) // 2
    html.append(f'<div id="{card}" class="mt-card" style="left:60px;top:300px;width:960px;height:900px"></div>')
    for k, (lab, v, ton) in enumerate(bars):
        b, vl = c.uid('br'), c.uid('bv')
        h = int(H * v / maxv)
        x = left0 + k * (bw + gap)
        html.append(f'<div id="{b}" style="position:absolute;left:{x}px;top:{1040 - h}px;width:{bw}px;height:{h}px;border-radius:16px 16px 6px 6px;'
                    f'background:linear-gradient(180deg,{L.TH["acc2"]},{L.GOLD})"></div>'
                    f'<div style="position:absolute;left:{x - 20}px;top:1060px;width:{bw + 40}px;text-align:center;font:800 34px/1 var(--ev1-sans);color:#64748B">{esc(lab)}</div>'
                    f'<div id="{vl}" style="position:absolute;left:{x - 40}px;top:{1040 - h - 52}px;width:{bw + 80}px;text-align:center;font:800 34px/1 var(--ev1-sans);color:{L.FG};opacity:0">0</div>')
        ids.append((b, vl, v, ton))
        c.pre.append(f'gsap.set("#{b}",{{scaleY:0,transformOrigin:"50% 100%"}});')
    tn, tl_ = c.uid('tn'), c.uid('tl')
    fin = f"{total.get('pre', '')}{total['v']:,}"
    html.append(L.flex_text(tn, f"{total.get('pre', '')}0", 1290, 150, color=L.GOLD, fitto=fin))
    html.append(L.flex_text(tl_, total['label'], 1290 + L.fit(fin, 150) + 20, 56, color=L.FG, extra='letter-spacing:.04em'))
    if title:
        tid = c.uid('bct')
        html.append(L.flex_text(tid, title, 350, 56, color=L.FG, extra='letter-spacing:.06em'))
    L.layer(t0, t1, ''.join(html), z + 1)
    L.pop(card, fr(t0) + 0.05, 0.35, 0.9, 40, 'power3.out')
    if title:
        L.pop(tid, title_t or fr(t0) + 0.2, 0.3, 0.8)
    for b, vl, v, ton in ids:
        c.at(f'tl.to("#{b}",{{scaleY:1,duration:0.45,ease:"back.out(1.6)"}},{fr(ton):.4f});tl.set("#{vl}",{{opacity:1}},{fr(ton):.4f});')
        L.count(vl, ton, 0.45, 0, v, '₦', '')
    c.pre.append(f'gsap.set("#{tn}",{{opacity:0}});')
    c.at(f'tl.fromTo("#{tn}",{{scale:0.7,opacity:0}},{{scale:1,opacity:1,duration:0.25,ease:"back.out(2.2)",immediateRender:false}},{fr(total["t"]):.4f});')
    L.count(tn, total['t'], total.get('d', 0.9), 0, total['v'], total.get('pre', ''), '')
    L.pop(tl_, fr(total['t']) + 0.15, 0.3, 0.8, 20, 'power3.out')
    L.hit(total['t'] + 0.05, 0.3)


def toasts(t0, t1, items, z=None, y0=380, step=190, title=None, title_t=None, bg_photo=None):
    """Phone-style notifications drop in one under another. items = [(app, message, t_on)] (no invented numbers)."""
    c = L.c
    z = z or L.zn(8)
    if bg_photo:
        L.photo_full(t0, t1, bg_photo, z, kind=None)
        L.layer(t0, t1, '<div class="ev1-layer" style="background:rgba(248,250,252,.72)"></div>', z + 1)
    else:
        ambient(t0, t1, z)
    html, ids = [], []
    for k, (app, msg, ton) in enumerate(items):
        i = c.uid('to')
        col = [L.TH['acc2'], L.GOLD, '#F59E0B', '#0EA5E9', '#EC4899'][k % 5]
        html.append(f'<div id="{i}" style="position:absolute;left:90px;top:{y0 + k * step}px;width:900px;height:160px;border-radius:34px;background:rgba(255,255,255,.96);'
                    f'box-shadow:0 18px 44px rgba(15,23,42,.16);border:1.5px solid #E2E8F0">'
                    f'<div style="position:absolute;left:28px;top:34px;width:92px;height:92px;border-radius:24px;background:{col};display:flex;align-items:center;justify-content:center;'
                    f'font:900 50px/1 var(--ev1-sans);color:#fff">{esc(app[:1])}</div>'
                    f'<div style="position:absolute;left:146px;top:36px;font:800 40px/1 var(--ev1-sans);color:#0F172A">{esc(app)}</div>'
                    f'<div style="position:absolute;left:146px;top:92px;font:600 34px/1 var(--ev1-sans);color:#475569;white-space:nowrap">{esc(msg)}</div>'
                    f'<div style="position:absolute;right:32px;top:38px;font:600 28px/1 var(--ev1-sans);color:#94A3B8">now</div></div>')
        ids.append((i, ton))
    if title:
        tid = c.uid('tot')
        html.append(L.flex_text(tid, title, y0 - 140, 70, color=L.FG))
    L.layer(t0, t1, ''.join(html), z + 2)
    if title:
        L.pop(tid, title_t or fr(t0) + 0.1, 0.3, 0.8)
    for i, ton in ids:
        c.pre.append(f'gsap.set("#{i}",{{opacity:0}});')
        c.at(f'tl.fromTo("#{i}",{{y:-260,opacity:0,scale:0.92}},{{y:0,opacity:1,scale:1,duration:0.42,ease:"back.out(1.5)",immediateRender:false}},{fr(ton) - 0.05:.4f});')


def strips(t0, t1, photo, z=None, n=4, label=None, label_t=None, kind=None):
    """A photo arrives as vertical strips sliding in from alternate ends, then a slow push-in."""
    c = L.c
    z = z or L.zn(8)
    w = 1080 / n
    html, ids = [], []
    for k in range(n):
        i = c.uid('sp')
        html.append(f'<div id="{i}" style="position:absolute;left:{k * w:.1f}px;top:0;width:{w + 1:.1f}px;height:1920px;overflow:hidden">'
                    f'<img class="{c.uid("si")}" src="assets/img/{photo}.jpg" style="position:absolute;left:{-k * w:.1f}px;top:0;width:1080px;height:1920px;object-fit:cover"></div>')
        ids.append(i)
    wrap = c.uid('sw')
    lab = ''
    lid = None
    if label:
        lid = c.uid('sl')
        lab = (f'<div class="mt-flex" style="top:260px"><div id="{lid}" class="mt-card" style="position:relative;padding:22px 44px">'
               f'<span class="mt-lbl" style="font-size:{L.fit(label, 60, 820)}px">{esc(label)}</span></div></div>')
    L.layer(t0, t1, f'<div id="{wrap}" style="position:absolute;left:0;top:0;width:1080px;height:1920px">{"".join(html)}</div>'
            f'<div class="ev1-layer" style="background:linear-gradient(180deg,rgba(0,0,0,.35),transparent 30%,transparent 62%,rgba(0,0,0,.55))"></div>{lab}', z)
    for k, i in enumerate(ids):
        c.pre.append(f'gsap.set("#{i}",{{y:{1920 if k % 2 else -1920}}});')
        c.at(f'tl.to("#{i}",{{y:0,duration:0.55,ease:"power4.out"}},{fr(t0) + k * 0.07:.4f});')
    c.at(f'tl.fromTo("#{wrap}",{{scale:1}},{{scale:1.1,duration:{fr(t1) - fr(t0):.4f},ease:"none",immediateRender:false}},{fr(t0):.4f});')
    if lid:
        L.pop(lid, label_t or fr(t0) + 0.4, 0.3, 0.6)


def blueprint(t0, t1, photo, t_fill, chips, z=None, title=None, title_t=None):
    """A floor plan draws itself in blueprint lines, then the real photo fills the plan; labels pop on their words.
    chips = [(label, t_on)]"""
    c = L.c
    z = z or L.zn(8)
    ambient(t0, t1, z)
    p, ph, frm = c.uid('bp'), c.uid('bph'), c.uid('bpf')
    plan = ('M140 330 H940 V1230 H140 Z M140 760 H520 M520 330 V560 M520 760 V1230 M760 330 V980 H940 M140 980 H400 '
            'M300 760 V980 M640 1230 V1080 H760')
    dims = ('<path d="M140 1290 H940 M140 1272 V1308 M940 1272 V1308" stroke="#FFC400" stroke-width="4" fill="none"/>'
            '<path d="M90 330 V1230 M72 330 H108 M72 1230 H108" stroke="#FFC400" stroke-width="4" fill="none"/>')
    html = (f'<div id="{ph}" style="position:absolute;left:140px;top:330px;width:800px;height:900px;overflow:hidden;opacity:0">'
            f'<img src="assets/img/{photo}.jpg" style="width:100%;height:100%;object-fit:cover"></div>'
            f'<svg width="1080" height="1920" style="position:absolute;left:0;top:0"><path id="{p}" d="{plan}" fill="none" stroke="#E6F6FF" stroke-width="7" '
            f'stroke-linecap="square" stroke-dasharray="7000" stroke-dashoffset="7000"/><g id="{frm}" opacity="0">{dims}</g></svg>')
    cids = []
    for k, (lab, ton) in enumerate(chips):
        i = c.uid('bc')
        x, y = [(170, 360), (560, 360), (170, 790), (560, 800), (790, 1010), (170, 1010)][k % 6]
        html += (f'<div id="{i}" style="position:absolute;left:{x}px;top:{y}px;background:#FFC400;color:#111;font:700 40px/1 var(--ev1-grotesk);'
                 f'text-transform:uppercase;padding:12px 20px;border-radius:4px;box-shadow:0 8px 20px rgba(0,0,0,.5)">{esc(lab)}</div>')
        cids.append((i, ton))
    if title:
        tid = c.uid('bpt')
        html += L.flex_text(tid, title, 200, 70, color='#FFC400')
    L.layer(t0, t1, html, z + 1)
    T0 = fr(t0)
    c.at(f'tl.to("#{p}",{{strokeDashoffset:0,duration:{max(min(fr(t_fill) - T0 - 0.05, 1.6), 0.5):.3f},ease:"power2.inOut"}},{T0 + 0.05:.4f});'
         f'tl.to("#{frm}",{{opacity:1,duration:0.3}},{T0 + 0.6:.4f});'
         f'tl.to("#{ph}",{{opacity:1,duration:0.45,ease:"power2.out"}},{fr(t_fill):.4f});'
         f'tl.to("#{p}",{{opacity:.6,duration:0.45}},{fr(t_fill):.4f});')
    if title:
        L.pop(tid, title_t or T0 + 0.1, 0.3, 0.7)
    for i, ton in cids:
        L.pop(i, ton, 0.25, 0.4)


def towers(t0, t1, items, total, z=None, title=None, title_t=None):
    """Buildings rise from a ground line, one per word, each carrying its value; the total counts up above.
    items = [(label, t_on)], total = dict(pre, v, label, t, d)"""
    c = L.c
    z = z or L.zn(8)
    ambient(t0, t1, z)
    html, ids = [], []
    n = len(items)
    bw, gap = 250, 40
    left0 = (1080 - (n * bw + (n - 1) * gap)) // 2
    hs = [560, 700, 620, 660][:n]
    for k, (lab, ton) in enumerate(items):
        b = c.uid('tw')
        x, h = left0 + k * (bw + gap), hs[k % len(hs)]
        html.append(f'<div id="{b}" style="position:absolute;left:{x}px;top:{1240 - h}px;width:{bw}px;height:{h}px;'
                    f'background:repeating-linear-gradient(180deg,transparent 0 34px,rgba(0,0,0,.25) 34px 40px),'
                    f'repeating-linear-gradient(90deg,#3A3A40 0 26px,#FFE08A 26px 60px,#3A3A40 60px 70px);border:4px solid #FFC400;box-shadow:0 20px 50px rgba(0,0,0,.6)">'
                    f'<div style="position:absolute;left:-4px;right:-4px;top:-70px;display:flex;justify-content:center"><div style="background:#111;color:#FFC400;'
                    f'font:700 44px/1 var(--ev1-grotesk);padding:10px 16px;border:3px solid #FFC400;white-space:nowrap">{esc(lab)}</div></div></div>')
        ids.append((b, ton))
        c.pre.append(f'gsap.set("#{b}",{{scaleY:0,transformOrigin:"50% 100%"}});')
    html.append('<div style="position:absolute;left:60px;top:1240px;width:960px;height:10px;background:#FFC400"></div>')
    tn, tl_ = c.uid('tn'), c.uid('tl')
    fin = f"{total.get('pre', '')}{total['v']:,}"
    html.append(L.flex_text(tn, f"{total.get('pre', '')}0", 290, 140, color='#FFC400', fitto=fin, extra='text-shadow:0 10px 40px rgba(0,0,0,.7)'))
    html.append(L.flex_text(tl_, total['label'], 290 + L.fit(fin, 140) + 16, 52, color='#fff', extra='letter-spacing:.06em'))
    if title:
        tid = c.uid('twt')
        html.append(L.flex_text(tid, title, 1300, 60, color='#fff'))
    L.layer(t0, t1, ''.join(html), z + 1)
    for b, ton in ids:
        c.at(f'tl.to("#{b}",{{scaleY:1,duration:0.55,ease:"power3.out"}},{fr(ton):.4f});')
    c.pre.append(f'gsap.set("#{tn}",{{opacity:0}});')
    c.at(f'tl.fromTo("#{tn}",{{scale:0.7,opacity:0}},{{scale:1,opacity:1,duration:0.25,ease:"back.out(2.2)",immediateRender:false}},{fr(total["t"]):.4f});')
    L.count(tn, total['t'], total.get('d', 0.9), 0, total['v'], total.get('pre', ''), '')
    L.pop(tl_, fr(total['t']) + 0.15, 0.3, 0.8, 20, 'power3.out')
    if title:
        L.pop(tid, title_t or fr(t0) + 0.2, 0.3, 0.8)
    L.hit(total['t'] + 0.05, 0.3)


def chips_over(t0, t1, labels, z, y0=360, step=120, side='left'):
    """Small labels that stack in on their words over whatever is below (footage or photo). labels = [(text, t_on)]"""
    c = L.c
    html, ids = [], []
    for k, (lab, ton) in enumerate(labels):
        i = c.uid('co')
        al = 'flex-start' if side == 'left' else 'flex-end'
        html.append(f'<div style="position:absolute;left:70px;right:70px;top:{y0 + k * step}px;display:flex;justify-content:{al}">'
                    f'<div id="{i}" class="mt-card" style="position:relative;padding:20px 34px"><span class="mt-lbl" style="font-size:{L.fit(lab, 50, 800)}px">{esc(lab)}</span></div></div>')
        ids.append((i, ton))
    L.layer(t0, t1, ''.join(html), z)
    for i, ton in ids:
        L.slide_in(i, ton, -700 if side == 'left' else 700, 0.35)
