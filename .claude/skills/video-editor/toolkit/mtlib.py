"""mtlib.py — motion-graphics toolkit for the Resin Mastery Academy ads (9:16, 1080x1920, HyperFrames + GSAP).
Scenes are layered: each new scene enters on top of the previous one (circle / wipe / zoom reveals), so every
scene change is itself a motion transition. Text is built with flex centring (GSAP owns transforms)."""
import json, math, os, random, sys
SH = os.path.expanduser('~/editor-v1/shared/c916')
sys.path.insert(0, SH)
from ev1_more import *          # noqa  (Comp, fr, esc, broll, keyword, ...)

U = os.path.expanduser('~/editor-v1/shared/sfx_user')
GOLD, TEAL, RED, INK = '#F4C95D', '#2FD6C3', '#FF4D4D', '#0B0B10'
FG = '#fff'            # text colour on ambient/card scenes
TH = {}
THEMES = {
 'neon': dict(name='neon', acc='#FF3D9A', acc2='#26E6FF', red='#FF4D4D', ink='#0B0B10', fg='#fff', dark=True,
              amb='radial-gradient(ellipse 120% 70% at 50% 30%,#3A0B5E 0%,#14012B 62%,#080014 100%)', dust='#FF3D9A',
              card='rgba(24,6,48,.86)', cardb='2px solid rgba(38,230,255,.75)', cardsh='0 0 34px rgba(255,61,154,.45),0 18px 50px rgba(0,0,0,.55)',
              radius=70, lbl='#fff', kinds=('wipeL', 'wipeR', 'zoom', 'wipeU'), font='grotesk'),
 'paper': dict(name='paper', acc='#FF5A1F', acc2='#0E7A5F', red='#E5231B', ink='#14110F', fg='#14110F', dark=False,
               amb='radial-gradient(ellipse 120% 80% at 50% 25%,#FFF8EA 0%,#F2E8D3 70%,#E9DCC1 100%)', dust='#FF5A1F',
               card='#FFFFFF', cardb='5px solid #14110F', cardsh='10px 10px 0 #14110F', radius=22, lbl='#14110F', kinds=('wipeD', 'wipeR', 'zoom', 'wipeL'), font='serif'),
 'navy': dict(name='navy', acc='#F2B705', acc2='#1E6BFF', red='#FF4D4D', ink='#0A1A3F', fg='#fff', dark=True,
              amb='radial-gradient(ellipse 130% 80% at 50% 20%,#16306B 0%,#0A1A3F 55%,#050D22 100%)', dust='#F2B705',
              card='rgba(10,26,63,.88)', cardb='3px solid #1E6BFF', cardsh='0 0 0 1px rgba(242,183,5,.25),0 24px 60px rgba(0,0,0,.55)',
              radius=28, lbl='#fff', kinds=('splitV', 'diag', 'splitH', 'diag'), font='montserrat'),
 'gold': dict(name='gold', acc='#F4C95D', acc2='#2FD6C3', red='#FF4D4D', ink='#0B0B10', fg='#fff', dark=True,
              amb='radial-gradient(ellipse 120% 70% at 50% 35%,#241C0E 0%,#0B0B10 70%)', dust='#F4C95D',
              card='rgba(12,12,18,.80)', cardb='2px solid rgba(244,201,93,.40)', cardsh='0 22px 60px rgba(0,0,0,.55)',
              radius=34, lbl='#fff', kinds=('circle', 'wipeU', 'circle', 'wipeL'), font='grotesk'),
}


def set_theme(name):
    global GOLD, TEAL, RED, INK, FG, TH
    TH = THEMES[name]
    GOLD, TEAL, RED, INK, FG = TH['acc'], TH['acc2'], TH['red'], TH['ink'], TH['fg']

c = None
WORDS = []
Z = [10]
RND = random.Random(7)


def init(dur, words, theme='gold'):
    global c, WORDS
    set_theme(theme)
    _sfx.update(tr=0, hit=0, cta=0)
    c = Comp(dur)
    WORDS = words
    c.css.append(f'''
.mt-flex{{position:absolute;left:0;width:1080px;display:flex;justify-content:center;align-items:center}}
.mt-t{{color:{FG};font-family:var(--ev1-grotesk);font-weight:900;letter-spacing:-0.02em;line-height:1;white-space:nowrap;font-variant-numeric:tabular-nums}}
.mt-s{{font-family:var(--ev1-serif);font-style:italic;font-weight:700;letter-spacing:0;white-space:nowrap}}
.mt-gold{{color:{GOLD}}}.mt-red{{color:{RED}}}.mt-teal{{color:{TEAL}}}
.mt-card{{position:absolute;background:{TH['card']};border:{TH['cardb']};border-radius:{TH['radius']}px;box-shadow:{TH['cardsh']}}}
.mt-lbl{{font:800 46px/1 var(--ev1-grotesk);color:{TH['lbl']};letter-spacing:.02em;text-transform:uppercase;white-space:nowrap}}
''')
    if TH['name'] == 'navy':
        c.css.append('''
@font-face{font-family:"Brand Sans";src:url("assets/ev1/fonts/Montserrat-Black.ttf") format("truetype");font-weight:900;font-display:block}
body{--ev1-grotesk:"Brand Sans","EV1 Grotesk",Arial,sans-serif}
.mt-t,.mt-lbl{font-family:"Brand Sans","EV1 Grotesk",Arial,sans-serif}
''')
    return c


def fit(text, size, maxw=940):
    lines = text.split('|')
    n = max(len(l) for l in lines)
    fac = 0.62 if not any(ch.isalpha() for ch in text) else 0.70
    return int(min(size, maxw / (n * fac)))


def zn(step=6):
    Z[0] += step
    return Z[0]


def norm(w): return w.strip('.,:;?!"').lower()


def T(word, after=0.0):
    """onset of the first `word` at or after `after`"""
    for w, t in WORDS:
        if norm(w) == norm(word) and t >= after - 1e-6:
            return t
    raise KeyError((word, after))


_sfx = dict(tr=0, hit=0, cta=0)
SFXSET = {'neon': (['SFX_whoosh', 'SFX_shutter'], 'SFX_subdrop'), 'paper': (['SFX_shutter', 'SFX_whoosh'], 'SFX_gavel'),
          'gold': (['SFX_riser', 'SFX_whoosh'], 'SFX_subdrop'), 'navy': (['SFX_shutter', 'SFX_riser'], 'SFX_impact')}


def whoosh(t, g=0.26):
    """scene-change swish: only every 3rd call sounds, alternating between two samples"""
    _sfx['tr'] += 1
    if _sfx['tr'] % 3 != 1:
        return
    names = SFXSET[TH['name']][0]
    nm = names[(_sfx['tr'] // 3) % len(names)]
    lead = 2.2 if nm == 'SFX_riser' else 0.18
    c.cue(max(0, t - lead), f'{U}/{nm}.mp3', g * (0.8 if nm == 'SFX_riser' else 1))


def tick(t, g=0.9):
    return


def hit(t, g=0.32):
    _sfx['hit'] += 1
    if _sfx['hit'] % 3 == 1:
        c.cue(t, f'{U}/{SFXSET[TH["name"]][1]}.mp3', g)


def PBS():
    return {'neon': '0 0 40px rgba(255,61,154,.6),0 30px 80px rgba(0,0,0,.6)', 'paper': '14px 14px 0 #14110F', 'navy': '0 0 0 10px rgba(30,107,255,.25),0 30px 80px rgba(0,0,0,.6)'}.get(TH['name'], '0 30px 80px rgba(0,0,0,.6)')


def PBB():
    return {'neon': '4px solid #26E6FF', 'paper': '6px solid #14110F', 'navy': '5px solid #F2B705'}.get(TH['name'], '3px solid rgba(255,255,255,.18)')


def layer(t0, t1, html, z, clip_id=None):
    return c.clip(t0, t1, html, z, cid=clip_id)


# ------------------------------------------------------------------ reveals (the scene transition)
_rk = [0]


def reveal(eid, t, kind='circle', d=0.5, origin='50% 62%'):
    t = fr(t)
    if kind == 'circle' and TH['name'] != 'gold':
        kind = TH['kinds'][_rk[0] % len(TH['kinds'])]
        _rk[0] += 1
    if kind == 'circle':
        c.pre.append(f'gsap.set("#{eid}",{{clipPath:"circle(0% at {origin})"}});')
        c.at(f'tl.to("#{eid}",{{clipPath:"circle(150% at {origin})",duration:{d},ease:"power3.inOut"}},{t:.4f});')
    elif kind in ('wipeU', 'wipeD', 'wipeL', 'wipeR'):
        a = {'wipeU': 'inset(100% 0% 0% 0%)', 'wipeD': 'inset(0% 0% 100% 0%)', 'wipeL': 'inset(0% 100% 0% 0%)',
             'wipeR': 'inset(0% 0% 0% 100%)'}[kind]
        c.pre.append(f'gsap.set("#{eid}",{{clipPath:"{a}"}});')
        c.at(f'tl.to("#{eid}",{{clipPath:"inset(0% 0% 0% 0%)",duration:{d},ease:"power3.inOut"}},{t:.4f});')
    elif kind in ('splitV', 'splitH'):
        a = 'inset(0% 50% 0% 50%)' if kind == 'splitV' else 'inset(50% 0% 50% 0%)'
        c.pre.append(f'gsap.set("#{eid}",{{clipPath:"{a}"}});')
        c.at(f'tl.to("#{eid}",{{clipPath:"inset(0% 0% 0% 0%)",duration:{d},ease:"expo.inOut"}},{t:.4f});')
    elif kind == 'diag':
        c.pre.append(f'gsap.set("#{eid}",{{clipPath:"polygon(0% 0%,0% 0%,0% 0%,0% 0%)"}});')
        c.at(f'tl.to("#{eid}",{{clipPath:"polygon(0% 0%,200% 0%,100% 100%,0% 200%)",duration:{d},ease:"power3.inOut"}},{t:.4f});')
    elif kind == 'zoom':
        c.pre.append(f'gsap.set("#{eid}",{{opacity:0}});')
        c.at(f'tl.fromTo("#{eid}",{{scale:1.35,opacity:0}},{{scale:1,opacity:1,duration:{d},ease:"power3.out",immediateRender:false}},{t:.4f});')


def pop(eid, t, d=0.28, s0=0.6, y0=0, ease='back.out(2.4)'):
    t = fr(t)
    c.pre.append(f'gsap.set("#{eid}",{{opacity:0}});')
    c.at(f'tl.fromTo("#{eid}",{{scale:{s0},opacity:0,y:{y0}}},{{scale:1,opacity:1,y:0,duration:{d},ease:"{ease}",immediateRender:false}},{t:.4f});')


def slide_in(eid, t, x0=-700, d=0.4):
    t = fr(t)
    c.pre.append(f'gsap.set("#{eid}",{{opacity:0}});')
    c.at(f'tl.fromTo("#{eid}",{{x:{x0},opacity:0}},{{x:0,opacity:1,duration:{d},ease:"power3.out",immediateRender:false}},{t:.4f});')


def count(eid, t, d, v0, v1, pre='', suf='', ease='power2.out'):
    t = fr(t)
    n = c.uid('cnt')
    c.at(f'(function(){{var {n}={{v:{v0}}};tl.to({n},{{v:{v1},duration:{d},ease:"{ease}",onUpdate:function(){{'
         f'var e=document.getElementById("{eid}");if(e)e.textContent="{pre}"+Math.round({n}.v).toLocaleString("en-US")+"{suf}";}}}},{t:.4f});}})();')


def flex_text(eid, text, y, size, cls='mt-t', color='', extra='', fitto=None):
    size = fit(fitto or text, size)
    col = f'color:{color};' if color else ''
    return (f'<div class="mt-flex" style="top:{y}px"><div id="{eid}" class="{cls}" style="font-size:{size}px;{col}{extra}">{esc(text)}</div></div>')


# ------------------------------------------------------------------ footage
def full(t0, t1, clip, ms, z=None, kind='circle', d=0.5, rate=0.045, origin='50% 62%', style=''):
    z = z or zn()
    vid = broll(c, t0, t1, f'assets/clips/{clip}.mp4', z=z, rate=rate, media_start=ms, style=style)
    if kind:
        reveal(vid, t0, kind, d, origin)
    return vid


def blur_bg(t0, t1, clip, ms, z, dim=0.62, blur=18, rate=0.03):
    return broll(c, t0, t1, f'assets/clips/{clip}.mp4', z=z, rate=rate, media_start=ms, start_scale=1.25,
                 style=f'filter:blur({blur}px) brightness({dim});')


def card(t0, t1, clip, ms, z=None, top=250, h=1060, w=900, kind='circle', d=0.5, tilt=-3.0):
    z = z or zn(6)
    bg = blur_bg(t0, t1, clip, ms, z)
    reveal(bg, t0, kind, d)
    left = (1080 - w) // 2
    fg = broll(c, t0, t1, f'assets/clips/{clip}.mp4', z=z + 2, rate=0.0, media_start=ms,
               style=f'left:{left}px;top:{top}px;width:{w}px;height:{h}px;border-radius:48px;object-fit:cover;'
                     f'box-shadow:{PBS()};border:{PBB()}')
    c.pre.append(f'gsap.set("#{fg}",{{opacity:0}});')
    c.at(f'tl.fromTo("#{fg}",{{y:140,rotation:{tilt},opacity:0,scale:0.92}},{{y:0,rotation:0,opacity:1,scale:1,duration:0.55,ease:"back.out(1.5)",immediateRender:false}},{fr(t0) + 0.12:.4f});')
    c.at(f'tl.to("#{fg}",{{y:-18,duration:{max(fr(t1) - fr(t0) - 0.9, 0.5):.4f},ease:"sine.inOut"}},{fr(t0) + 0.7:.4f});')
    return fg


def photo_card(t0, t1, photo, z, top=250, h=1040, w=900, bgclip=None, tilt=3.0, kind='zoom', from_x=0):
    iid = c.uid('ph')
    left = (1080 - w) // 2
    inner = (f'<div style="position:absolute;left:{left}px;top:{top}px;width:{w}px;height:{h}px;border-radius:48px;overflow:hidden;'
             f'box-shadow:{PBS()};border:{PBB()}" id="{iid}c">'
             f'<img id="{iid}" src="assets/img/{photo}.jpg" style="position:absolute;left:0;top:0;width:{w}px;height:{h}px;object-fit:cover"></div>')
    layer(t0, t1, inner, z)
    c.pre.append(f'gsap.set("#{iid}c",{{opacity:0}});')
    c.at(f'tl.fromTo("#{iid}c",{{x:{from_x},y:120,rotation:{tilt},opacity:0,scale:0.9}},{{x:0,y:0,rotation:0,opacity:1,scale:1,duration:0.5,ease:"back.out(1.6)",immediateRender:false}},{fr(t0):.4f});')
    c.at(f'tl.fromTo("#{iid}",{{scale:1.0}},{{scale:1.12,duration:{fr(t1) - fr(t0):.4f},ease:"none",immediateRender:false}},{fr(t0):.4f});')
    return iid


# ------------------------------------------------------------------ ambient dark gradient + drifting gold dust (behind stats)
AMB = []          # photo keys (e.g. 'p036') used as the drifting mosaic behind number scenes


def ambient(t0, t1, z, hue=0, photos=None):
    html = [f'<div class="ev1-layer" style="background:{TH["amb"]}"></div>']
    d = fr(t1) - fr(t0)
    mv = []
    nm = TH['name']
    if nm == 'neon':                       # two drifting glow orbs + a perspective floor grid
        for k, (col, x, y, sz) in enumerate([(TH['acc'], 80, 260, 620), (TH['acc2'], 520, 980, 700)]):
            i = c.uid('orb')
            html.append(f'<div id="{i}" style="position:absolute;left:{x}px;top:{y}px;width:{sz}px;height:{sz}px;border-radius:50%;'
                        f'background:{col};opacity:.28;filter:blur(120px)"></div>')
            mv.append((i, 160 if k else -160, -120 if k else 140))
        html.append('<div style="position:absolute;left:-200px;top:1180px;width:1480px;height:760px;opacity:.28;'
                    'background-image:linear-gradient(rgba(255,255,255,.55) 2px,transparent 2px),linear-gradient(90deg,rgba(255,255,255,.55) 2px,transparent 2px);'
                    'background-size:110px 110px;transform:perspective(520px) rotateX(62deg);transform-origin:50% 0"></div>')
    elif nm == 'paper':                    # dotted paper + big outlined shapes
        html.append('<div class="ev1-layer" style="opacity:.55;background-image:radial-gradient(rgba(20,17,15,.28) 2.5px,transparent 3px);background-size:46px 46px"></div>')
        for k, (x, y, sz, rot) in enumerate([(-160, 200, 520, 12), (700, 1050, 600, -14)]):
            i = c.uid('shp')
            html.append(f'<div id="{i}" style="position:absolute;left:{x}px;top:{y}px;width:{sz}px;height:{sz}px;border:8px solid {TH["acc"]};'
                        f'border-radius:{60 if k else 140}px;opacity:.22;transform:rotate({rot}deg)"></div>')
            mv.append((i, 120 if k else -120, -90 if k else 90))
    elif nm == 'navy':
        for k, (x, rot) in enumerate([(-300, 22), (500, 22)]):
            i = c.uid('lsk')
            html.append(f'<div id="{i}" style="position:absolute;left:{x}px;top:-400px;width:260px;height:2800px;opacity:.20;'
                        f'background:linear-gradient(90deg,transparent,#1E6BFF,transparent);transform:rotate({rot}deg);filter:blur(30px)"></div>')
            mv.append((i, 520 if k == 0 else 380, 0))
        for k in range(16):
            i = c.uid('flk')
            x, y, sz = RND.randint(30, 1050), RND.randint(250, 1650), RND.randint(10, 26)
            html.append(f'<div id="{i}" style="position:absolute;left:{x}px;top:{y}px;width:{sz}px;height:{int(sz * 0.6)}px;'
                        f'background:linear-gradient(135deg,#FFE08A,#F2B705 55%,#B88400);opacity:{RND.uniform(.35, .8):.2f};'
                        f'border-radius:2px;transform:rotate({RND.randint(0, 90)}deg)"></div>')
            mv.append((i, RND.randint(-60, 60), -RND.randint(120, 320)))
    else:                                  # gold: soft light cone + dust
        html.append('<div style="position:absolute;left:140px;top:-200px;width:800px;height:1500px;opacity:.16;'
                    'background:linear-gradient(180deg,rgba(244,201,93,.9),transparent 80%);transform:skewX(-14deg);filter:blur(40px)"></div>')
    ids = []
    for k in range(14 if nm != 'navy' else 0):
        i = c.uid('dst')
        x, y, sz = RND.randint(40, 1040), RND.randint(300, 1500), RND.randint(6, 20)
        html.append(f'<div id="{i}" style="position:absolute;left:{x}px;top:{y}px;width:{sz}px;height:{sz}px;border-radius:50%;'
                    f'background:{TH["dust"]};opacity:{RND.uniform(.15, .45):.2f};filter:blur({RND.choice([0, 2, 4])}px)"></div>')
        ids.append((i, RND.randint(120, 380)))
    layer(t0, t1, ''.join(html), z)
    for i, dx, dy in mv:
        c.at(f'tl.to("#{i}",{{x:{dx},y:{dy},duration:{d:.4f},ease:"none"}},{fr(t0):.4f});')
    for i, dy in ids:
        c.at(f'tl.to("#{i}",{{y:-{dy},duration:{d:.4f},ease:"none"}},{fr(t0):.4f});')


SHD_D = 'text-shadow:0 10px 50px rgba(0,0,0,.6)'


def _shd():
    return SHD_D if TH['dark'] else 'text-shadow:6px 6px 0 rgba(20,17,15,.12)'


# ------------------------------------------------------------------ STAT: a giant number that counts up, with a label
def stat(t0, t1, rows, z=None, bg='ambient', clip=None, ms=0, kind='circle', hit_at=None):
    """rows = [dict(pre='₦', v=25000000, suf='', label='IN SALES', t=on, d=count seconds, size=150, y=740, color=GOLD)]"""
    z = z or zn(8)
    if bg == 'ambient':
        ambient(t0, t1, z)
    else:
        b = blur_bg(t0, t1, clip, ms, z, dim=0.35)
        reveal(b, t0, kind, 0.5)
    html = []
    for r in rows:
        nid, lid = c.uid('sn'), c.uid('sl')
        txt0 = f"{r.get('pre', '')}{0:,}{r.get('suf', '')}"
        fin = f"{r.get('pre', '')}{r['v']:,}{r.get('suf', '')}"
        html.append(flex_text(nid, txt0, r.get('y', 740), r.get('size', 150), color=r.get('color', GOLD),
                              extra=_shd(), fitto=fin))
        html.append(flex_text(lid, r['label'], r.get('y', 740) + fit(fin, r.get('size', 150)) + 26, r.get('lsize', 58), cls='mt-t',
                              color=FG, extra='letter-spacing:.06em'))
        layer_ids = (nid, lid)
        r['_ids'] = layer_ids
    cid = layer(t0, t1, ''.join(html), z + 1)
    for r in rows:
        nid, lid = r['_ids']
        ton = r['t']
        c.pre.append(f'gsap.set("#{nid}",{{opacity:0}});')
        c.at(f'tl.fromTo("#{nid}",{{scale:0.7,opacity:0}},{{scale:1,opacity:1,duration:0.25,ease:"back.out(2.2)",immediateRender:false}},{fr(ton):.4f});')
        count(nid, ton, r.get('d', 0.9), 0, r['v'], r.get('pre', ''), r.get('suf', ''))
        pop(lid, r.get('lt', ton + 0.15), 0.3, 0.8, 24, 'power3.out')
        if r.get('hit', True):
            hit(ton + 0.05, 0.28)
    return cid


# ------------------------------------------------------------------ LIST cards: label rows that slide in on the words
def listcards(t0, t1, items, z=None, y0=330, step=148, bg_clip=None, ms=0, kind='circle', title=None, title_t=None, w=940,
              thumbs=None, size=50, accent=GOLD):
    """items = [(label, t_on)]; thumbs = {label_index: photo}; title is a word that was said"""
    z = z or zn(8)
    if bg_clip:
        b = blur_bg(t0, t1, bg_clip, ms, z, dim=0.6)
        reveal(b, t0, kind, 0.5)
    else:
        ambient(t0, t1, z)
    html = []
    ids = []
    if title:
        tid = c.uid('lt')
        html.append(flex_text(tid, title, y0 - 150, 64, color=accent, extra='letter-spacing:.08em'))
    left = (1080 - w) // 2
    for k, (label, ton) in enumerate(items):
        cid_, ck = c.uid('lc'), c.uid('ck')
        y = y0 + k * step
        thumb = ''
        tx = 34
        if thumbs and k in thumbs:
            thumb = (f'<img src="assets/img/{thumbs[k]}.jpg" style="position:absolute;left:18px;top:14px;width:96px;height:96px;'
                     f'object-fit:cover;border-radius:{min(22, TH['radius'])}px">')
            tx = 134
        check = (f'<svg style="position:absolute;right:30px;top:30px" width="66" height="66" viewBox="0 0 66 66">'
                 f'<circle cx="33" cy="33" r="30" fill="{accent}"/>'
                 f'<path id="{ck}" d="M18 34 L29 45 L49 22" fill="none" stroke="#111" stroke-width="7" stroke-linecap="round" '
                 f'stroke-linejoin="round" stroke-dasharray="50" stroke-dashoffset="50"/></svg>')
        html.append(f'<div id="{cid_}" class="mt-card" style="left:{left}px;top:{y}px;width:{w}px;height:126px">{thumb}'
                    f'<div class="mt-lbl" style="position:absolute;left:{tx}px;top:{40 + (size - fit(label, size, w - tx - 120)) // 2}px;font-size:{fit(label, size, w - tx - 120)}px">{esc(label)}</div>{check}</div>')
        ids.append((cid_, ck, ton))
    layer(t0, t1, ''.join(html), z + 1)
    if title:
        pop(tid, title_t or t0 + 0.2, 0.3, 0.8, 20, 'power3.out')
    for cid_, ck, ton in ids:
        slide_in(cid_, ton, -760, 0.38)
        c.at(f'tl.to("#{ck}",{{strokeDashoffset:0,duration:0.28,ease:"power2.out"}},{fr(ton) + 0.22:.4f});')
        tick(ton + 0.04, 0.7)


# ------------------------------------------------------------------ GRID of photos that pop in one by one
def grid(t0, t1, items, z=None, cols=3, top=330, cell=330, gap=22, bg_clip=None, ms=0, kind='circle', label=True, rot=True, title=None, title_t=None):
    """items = [(photo, label, t_on)]"""
    z = z or zn(8)
    if bg_clip:
        b = blur_bg(t0, t1, bg_clip, ms, z, dim=0.58)
        reveal(b, t0, kind, 0.5)
    else:
        ambient(t0, t1, z)
    html, ids = [], []
    if title:
        gtid = c.uid('gtt')
        html.append(flex_text(gtid, title, top - 150, 62, color=GOLD, extra='letter-spacing:.08em'))
    rows = math.ceil(len(items) / cols)
    gw = cols * cell + (cols - 1) * gap
    left0 = (1080 - gw) // 2
    for k, (photo, lab, ton) in enumerate(items):
        r_, c_ = divmod(k, cols)
        i = c.uid('gt')
        x, y = left0 + c_ * (cell + gap), top + r_ * (cell * 1.25 + gap)
        chip = (f'<div style="position:absolute;left:0;right:0;bottom:0;padding:14px 10px;background:linear-gradient(transparent,rgba(0,0,0,.82));'
                f'font:800 {34 if len(lab) < 14 else 28}px/1.05 var(--ev1-grotesk);color:#fff;text-align:center;text-transform:uppercase">{esc(lab)}</div>') if label and lab else ''
        html.append(f'<div id="{i}" style="position:absolute;left:{x}px;top:{y}px;width:{cell}px;height:{int(cell * 1.25)}px;border-radius:{min(30, TH["radius"])}px;overflow:hidden;'
                    f'box-shadow:{TH["cardsh"]};border:{TH["cardb"] if not TH["dark"] else "3px solid " + TH["acc"]}"><img src="assets/img/{photo}.jpg" '
                    f'style="width:100%;height:100%;object-fit:cover">{chip}</div>')
        ids.append((i, ton, RND.uniform(-5, 5) if rot else 0))
    layer(t0, t1, ''.join(html), z + 1)
    if title:
        pop(gtid, title_t or t0 + 0.2, 0.3, 0.7)
    for i, ton, rt in ids:
        c.pre.append(f'gsap.set("#{i}",{{opacity:0}});')
        c.at(f'tl.fromTo("#{i}",{{scale:0.4,rotation:{rt * 3:.1f},opacity:0}},{{scale:1,rotation:{rt:.1f},opacity:1,duration:0.32,ease:"back.out(2.4)",immediateRender:false}},{fr(ton):.4f});')
        tick(ton + 0.02, 0.8)


# ------------------------------------------------------------------ EQUATION: A x B = C, numbers count up, the result lands big
def equation(t0, t1, A, B, C, z=None, bg_clip=None, ms=0, kind='circle', y=560):
    """A, B = dict(pre,v,suf,label,t,d); C = dict(pre,v,suf,label,t,d, color)"""
    z = z or zn(8)
    if bg_clip:
        b = blur_bg(t0, t1, bg_clip, ms, z, dim=0.30)
        reveal(b, t0, kind, 0.5)
    else:
        ambient(t0, t1, z)
    html, parts = [], {}
    rows = [('A', A, y, 130, FG), ('X', None, y + 190, 100, GOLD), ('B', B, y + 330, 130, FG), ('L', None, y + 560, 0, GOLD),
            ('C', C, y + 600, 150, C.get('color', GOLD))]
    for key, d, yy, sz, col in rows:
        if key == 'X':
            i = c.uid('eq'); parts[key] = i
            html.append(flex_text(i, '×', yy, sz, color=col))
        elif key == 'L':
            i = c.uid('ln'); parts[key] = i
            html.append(f'<div class="mt-flex" style="top:{yy}px"><div id="{i}" style="width:760px;height:10px;background:{GOLD};border-radius:5px;transform-origin:0 50%"></div></div>')
        else:
            i, l = c.uid('en'), c.uid('el'); parts[key] = (i, l)
            html.append(flex_text(i, f"{d.get('pre', '')}{0:,}{d.get('suf', '')}", yy, sz, color=col, extra=_shd(), fitto=f"{d.get('pre', '')}{d['v']:,}{d.get('suf', '')}"))
            html.append(flex_text(l, d['label'], yy + fit(f"{d.get('pre', '')}{d['v']:,}", sz) + 14, 50, extra='letter-spacing:.08em;opacity:.95'))
    layer(t0, t1, ''.join(html), z + 1)
    for key, d, yy, sz, col in rows:
        if key == 'X':
            pop(parts['X'], B['t'] - 0.35, 0.25, 0.3)
        elif key == 'L':
            c.pre.append(f'gsap.set("#{parts["L"]}",{{scaleX:0}});')
            c.at(f'tl.to("#{parts["L"]}",{{scaleX:1,duration:0.35,ease:"power3.out"}},{fr(C["t"]) - 0.3:.4f});')
        else:
            i, l = parts[key]
            c.pre.append(f'gsap.set("#{i}",{{opacity:0}});')
            c.at(f'tl.fromTo("#{i}",{{scale:0.7,opacity:0}},{{scale:1,opacity:1,duration:0.25,ease:"back.out(2.2)",immediateRender:false}},{fr(d["t"]):.4f});')
            count(i, d['t'], d.get('d', 0.7), 0, d['v'], d.get('pre', ''), d.get('suf', ''))
            pop(l, d['t'] + 0.12, 0.3, 0.8, 18, 'power3.out')
            tick(d['t'], 0.8)
    hit(C['t'], 0.38)


# ------------------------------------------------------------------ FLOW: chips connected by arrows (steps)
def flow(t0, t1, steps, z=None, bg_clip=None, ms=0, kind='circle', y0=360, step=190, title=None, title_t=None):
    """steps = [(label, t_on)]"""
    z = z or zn(8)
    if bg_clip:
        b = blur_bg(t0, t1, bg_clip, ms, z, dim=0.55)
        reveal(b, t0, kind, 0.5)
    else:
        ambient(t0, t1, z)
    html, ids = [], []
    if title:
        tid = c.uid('ft')
        html.append(flex_text(tid, title, y0 - 190, 150, color=GOLD, extra=_shd()))
    for k, (label, ton) in enumerate(steps):
        i, a = c.uid('fc'), c.uid('fa')
        y = y0 + k * step
        html.append(f'<div class="mt-flex" style="top:{y}px"><div id="{i}" class="mt-card" style="position:relative;padding:26px 58px;'
                    f'border-radius:{90 if TH["radius"] > 30 else TH["radius"]}px"><span class="mt-lbl" style="font-size:{fit(label, 62, 840)}px">{esc(label)}</span></div></div>')
        if k < len(steps) - 1:
            html.append(f'<div class="mt-flex" style="top:{y + 108}px"><svg id="{a}" width="46" height="70" viewBox="0 0 46 70">'
                        f'<path d="M23 4 V52 M6 36 L23 56 L40 36" fill="none" stroke="{GOLD}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/></svg></div>')
            ids.append((i, a, ton))
        else:
            ids.append((i, None, ton))
    layer(t0, t1, ''.join(html), z + 1)
    if title:
        pop(tid, title_t or t0 + 0.15, 0.3, 0.7)
    for i, a, ton in ids:
        pop(i, ton, 0.3, 0.5, 40)
        tick(ton + 0.02, 0.8)
        if a:
            pop(a, ton + 0.18, 0.22, 0.4, -10, 'power3.out')


# ------------------------------------------------------------------ SEATS: 50 dots that fill up
def seats(t0, t1, t_fill, d, z=None, label='PEOPLE', total=50, note=None):
    z = z or zn(8)
    ambient(t0, t1, z)
    html, ids = [], []
    cols, size, gap = 10, 70, 18
    gw = cols * size + (cols - 1) * gap
    x0 = (1080 - gw) // 2
    for k in range(total):
        r_, c_ = divmod(k, cols)
        i = c.uid('sd')
        html.append(f'<div id="{i}" style="position:absolute;left:{x0 + c_ * (size + gap)}px;top:{760 + r_ * (size + gap)}px;width:{size}px;height:{size}px;'
                    f'border-radius:50%;background:{"rgba(255,255,255,.14)" if TH["dark"] else "rgba(20,17,15,.08)"};border:3px solid {"rgba(255,255,255,.25)" if TH["dark"] else "rgba(20,17,15,.35)"}"></div>')
        ids.append(i)
    nid = c.uid('sn')
    html.append(flex_text(nid, '0', 400, 300, color=GOLD, extra=_shd()))
    lid = c.uid('sl')
    html.append(flex_text(lid, label, 680, 64, extra='letter-spacing:.1em', color=FG))
    layer(t0, t1, ''.join(html), z + 1)
    pop(nid, t_fill - 0.1, 0.25, 0.6)
    count(nid, t_fill, d, 0, total, '', '')
    pop(lid, t_fill + 0.1, 0.3, 0.8, 16, 'power3.out')
    for k, i in enumerate(ids):
        tt = t_fill + d * (k / total) ** 0.8
        c.at(f'tl.set("#{i}",{{background:"{GOLD}",borderColor:"{GOLD}"}},{fr(tt):.4f});')
    hit(t_fill, 0.3)


# ------------------------------------------------------------------ strike a word (a red line through it), e.g. PROFIT
def strike_pair(t0, t1, wrong, right, t_wrong, t_strike, t_right, z=None, y=700, bg='ambient', clip=None, ms=0, wsize=170, rsize=190, rgap=260):
    z = z or zn(8)
    if bg == 'ambient':
        ambient(t0, t1, z)
    else:
        b = blur_bg(t0, t1, clip, ms, z, dim=0.35); reveal(b, t0, 'circle', 0.5)
    a, s, b2 = c.uid('sw'), c.uid('ss'), c.uid('sr')
    wsize, rsize = fit(wrong, wsize), (fit(right, rsize) if right else rsize)
    wh = esc(wrong).replace('|', '<br>')
    rh = esc(right).replace('|', '<br>')
    html = (f'<div class="mt-flex" style="top:{y}px"><div id="{a}" class="mt-t mt-red" style="position:relative;font-size:{wsize}px;text-align:center;line-height:1.05">{wh}'
            f'<i id="{s}" style="position:absolute;left:-4%;top:52%;width:108%;height:20px;margin-top:-10px;background:{FG};transform-origin:0 50%;border-radius:10px"></i></div></div>'
            f'<div class="mt-flex" style="top:{y + rgap}px"><div id="{b2}" class="mt-t" style="font-size:{rsize}px;color:{GOLD};text-align:center;line-height:1.05;'
            f'text-shadow:0 10px 50px rgba(0,0,0,.6)">{rh}</div></div>')
    layer(t0, t1, html, z + 1)
    pop(a, t_wrong, 0.25, 0.6)
    c.pre.append(f'gsap.set("#{s}",{{scaleX:0}});')
    c.at(f'tl.to("#{s}",{{scaleX:1,duration:0.22,ease:"power3.out"}},{fr(t_strike):.4f});')
    pop(b2, t_right, 0.3, 0.5)
    hit(t_strike, 0.3)


# ------------------------------------------------------------------ BIG WORD (kinetic) over footage
def bigword(t0, t1, text, z, y=620, size=190, color='#fff', kind='shock', light=False):
    i = c.uid('bw')
    size = fit(text, size)
    if light and color == '#fff':
        color = FG
    lines = text.split('|')
    inner = ''.join(f'<div class="mt-flex" style="top:{y + k * int(size * 1.05)}px"><div class="mt-t" style="font-size:{size}px;color:{color if k % 2 == 0 else GOLD if color in ("#fff", FG) else color};'
                    f'{"text-shadow:0 12px 60px rgba(0,0,0,.8);-webkit-text-stroke:3px rgba(0,0,0,.35)" if not light or TH["dark"] else "text-shadow:7px 7px 0 rgba(20,17,15,.18)"}">{esc(l)}</div></div>' for k, l in enumerate(lines))
    layer(t0, t1, f'<div id="{i}" style="position:absolute;left:0;top:0;width:1080px;height:1920px">{inner}</div>', z)
    c.pre.append(f'gsap.set("#{i}",{{opacity:0}});')
    c.at(f'tl.fromTo("#{i}",{{scale:2.2,opacity:0}},{{scale:1,opacity:1,duration:0.22,ease:"power4.out",immediateRender:false}},{fr(t0):.4f});')


# ------------------------------------------------------------------ CTA sticker + end
def cta(t0, t1, z=850):
    sid, aid = c.uid('cta'), c.uid('arw')
    nm = TH['name']
    fill, line, txt = {'neon': ('#FF3D9A', '#26E6FF', '#fff'), 'paper': ('#FF5A1F', '#14110F', '#14110F'), 'navy': ('#F2B705', '#1E6BFF', '#0A1A3F')}.get(nm, ('#FFD400', '#111', '#111'))
    arrow = (f'<svg viewBox="0 0 120 150" width="170" height="214" style="display:block;margin-top:10px">'
             f'<path d="M42 6 H78 V78 H112 L60 142 L8 78 H42 Z" fill="{fill}" stroke="{line}" stroke-width="7" stroke-linejoin="round"/></svg>')
    shadow = '0 0 36px rgba(255,61,154,.8)' if nm == 'neon' else ('0 0 0 6px #0A1A3F,0 14px 40px rgba(30,107,255,.7)' if nm == 'navy' else '0 12px 0 ' + line)
    pill = (f'<div style="background:{fill};color:{txt};border:7px solid {line};border-radius:{40 if nm == "neon" else 30}px;padding:20px 38px;'
            f'font:900 64px/1 var(--ev1-grotesk);letter-spacing:-0.01em;white-space:nowrap;box-shadow:{shadow}">CLICK THE LINK BELOW</div>')
    inner = (f'<div id="{sid}" style="position:absolute;left:0;top:1500px;width:1080px;display:flex;flex-direction:column;align-items:center;'
             f'transform-origin:50% 40%"><div style="transform:rotate(-2deg)">{pill}</div><div id="{aid}">{arrow}</div></div>')
    c.clip(t0, t1, inner, z, cls='', style='position:absolute;left:0;top:0;width:1080px;height:1920px')
    c.pre.append(f'gsap.set("#{sid}",{{scale:0.3,opacity:0}});')
    c.at(f'tl.fromTo("#{sid}",{{scale:0.3,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(2.2)",immediateRender:false}},{fr(t0):.4f});')
    n = max(1, int((fr(t1) - fr(t0) - 0.35) / 0.5))
    for k in range(n):
        c.at(f'tl.to("#{aid}",{{y:26,duration:0.25,ease:"power1.inOut"}},{fr(t0) + 0.35 + k * 0.5:.4f});'
             f'tl.to("#{aid}",{{y:0,duration:0.25,ease:"power1.inOut"}},{fr(t0) + 0.6 + k * 0.5:.4f});')
    _sfx['cta'] += 1
    if _sfx['cta'] == 1:
        c.cue(t0, f'{U}/SFX_sting.mp3', 0.24)


# ------------------------------------------------------------------ captions: three house styles, always inside the frame
def captions_mt(words, ends_pad, emph=(), skip=(), y=1330, z=900):
    """words = [(text, s, e)]; emph = normalised words highlighted; skip = [(a,b)] no captions"""
    nm = TH['name']
    base = {'neon': 86, 'paper': 76, 'gold': 80, 'navy': 78}[nm]
    MAXW = 900

    def skipped(t): return any(a <= t < b for a, b in skip)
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
        gap = 34
        est = sum(len(w) * 0.70 for w, _, _ in g) * base + gap * (len(g) - 1) + (110 if nm != 'gold' else 0) + 30 * len(g)
        size = int(base * min(1.0, MAXW / est))
        gap = int(gap * size / base)
        spans, fx = [], []
        for (w, s, e) in g:
            wid = c.uid('cw')
            em = norm(w) in emph
            ts, te = max(t0, fr(s)), fr(e)
            W = esc(w.upper())
            if nm == 'navy':
                money = any(ch.isdigit() for ch in w) or '₦' in w or norm(w) in ('naira', 'million', 'thousand')
                col = TH['acc'] if (money or em) else '#fff'
                # the whole phrase is visible from the start (box never half-empty); the spoken word lights up
                spans.append(f'<span id="{wid}" style="display:inline-block;color:{col}">{W}</span>')
                if not (money or em):
                    fx.append(f'tl.set("#{wid}",{{color:"{TH["acc"]}",y:-6}},{ts:.4f});tl.set("#{wid}",{{color:"#fff",y:0}},{max(te, ts + 0.14):.4f});')
                else:
                    fx.append(f'tl.fromTo("#{wid}",{{scale:1}},{{scale:1.06,duration:0.12,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{ts:.4f});')
            elif nm == 'neon':
                col = '#FFE66D' if em else '#fff'
                rot = RND.uniform(-4, 4)
                spans.append(f'<span id="{wid}" style="display:inline-block;opacity:0;color:{col};padding:4px 16px;border-radius:20px;'
                             f'background-color:rgba(31,107,255,0);text-shadow:0 0 22px rgba(31,107,255,.8),0 5px 0 rgba(0,0,0,.8)">{W}</span>')
                fx.append(f'tl.fromTo("#{wid}",{{opacity:0,scale:0.4,y:40,rotation:{rot * 2:.1f}}},{{opacity:1,scale:{1.12 if em else 1.0},y:0,rotation:{rot:.1f},duration:0.2,ease:"back.out(3.2)",immediateRender:false}},{ts:.4f});'
                          f'tl.set("#{wid}",{{backgroundColor:"#1F6BFF"}},{ts:.4f});'
                          f'tl.set("#{wid}",{{backgroundColor:"rgba(31,107,255,0)"}},{max(te, ts + 0.14):.4f});')
            elif nm == 'paper':
                if em:
                    spans.append(f'<span id="{wid}" class="mt-s" style="display:inline-block;opacity:0;color:{TH["acc"]};font-size:{int(size * 1.12)}px;font-weight:800">{W}</span>')
                    fx.append(f'tl.fromTo("#{wid}",{{opacity:0,y:34,rotation:-5}},{{opacity:1,y:0,rotation:0,duration:0.2,ease:"back.out(2.4)",immediateRender:false}},{ts:.4f});')
                else:
                    spans.append(f'<span id="{wid}" style="display:inline-block;opacity:0;color:#fff">{W}</span>')
                    fx.append(f'tl.fromTo("#{wid}",{{opacity:0,y:34,rotation:-5}},{{opacity:1,y:0,rotation:0,duration:0.2,ease:"back.out(2.4)",immediateRender:false}},{ts:.4f});'
                              f'tl.set("#{wid}",{{color:"{TH["acc"]}"}},{ts:.4f});tl.set("#{wid}",{{color:"#fff"}},{max(te, ts + 0.14):.4f});')
            else:
                if em:
                    spans.append(f'<span id="{wid}" class="mt-s" style="display:inline-block;opacity:.38;color:{GOLD};font-size:{int(size * 1.2)}px;font-weight:700">{W}</span>')
                else:
                    spans.append(f'<span id="{wid}" style="display:inline-block;opacity:.38;color:#fff">{W}</span>')
                fx.append(f'tl.fromTo("#{wid}",{{opacity:.38,scale:0.92,y:10}},{{opacity:1,scale:{1.08 if em else 1.04},y:0,duration:0.16,ease:"power3.out",immediateRender:false}},{ts:.4f});'
                          f'tl.to("#{wid}",{{scale:1,duration:0.2,ease:"power2.out"}},{ts + 0.16:.4f});')
        gid, uid_ = c.uid('cg'), c.uid('cu')
        inner = ''.join(spans)
        if nm == 'navy':
            box = (f'<div id="{gid}" style="display:flex;justify-content:center;align-items:center;gap:{gap}px;font:900 {size}px/1.05 \'Brand Sans\',var(--ev1-grotesk);'
                   f'color:#fff;letter-spacing:-0.01em;white-space:nowrap;background:#1E6BFF;padding:20px 36px 22px;border-radius:22px;'
                   f'box-shadow:0 0 0 5px #0A1A3F,0 16px 40px rgba(0,0,0,.5)">{inner}</div>')
            fx.insert(0, f'tl.fromTo("#{gid}",{{y:40,scaleX:0.85,opacity:0}},{{y:0,scaleX:1,opacity:1,duration:0.16,ease:"back.out(2)",immediateRender:false}},{t0:.4f});')
        elif nm == 'neon':
            box = (f'<div id="{gid}" style="display:flex;justify-content:center;align-items:center;gap:{gap}px;font:900 {size}px/1 var(--ev1-grotesk);'
                   f'color:#fff;letter-spacing:-0.01em;white-space:nowrap;-webkit-text-stroke:2px rgba(8,0,20,.9)">{inner}</div>')
            fx.insert(0, f'tl.fromTo("#{gid}",{{y:30,opacity:0}},{{y:0,opacity:1,duration:0.12,ease:"power2.out",immediateRender:false}},{t0:.4f});')
        elif nm == 'paper':
            box = (f'<div id="{gid}" style="display:flex;justify-content:center;align-items:center;gap:{gap}px;font:900 {size}px/1 var(--ev1-grotesk);'
                   f'color:#fff;letter-spacing:-0.01em;white-space:nowrap;background:#14110F;padding:22px 40px;border-radius:26px;'
                   f'box-shadow:9px 9px 0 {TH["acc"]};border:4px solid #fff">{inner}</div>')
            fx.insert(0, f'tl.fromTo("#{gid}",{{scale:0.7,opacity:0,rotation:-2}},{{scale:1,opacity:1,rotation:0,duration:0.18,ease:"back.out(2.6)",immediateRender:false}},{t0:.4f});')
        else:
            box = (f'<div id="{gid}" style="display:flex;flex-direction:column;align-items:center;gap:16px"><div style="display:flex;justify-content:center;align-items:baseline;gap:{gap}px;'
                   f'font:900 {size}px/1 var(--ev1-grotesk);letter-spacing:0.02em;white-space:nowrap;'
                   f'text-shadow:0 4px 0 rgba(0,0,0,.9),0 0 30px rgba(0,0,0,.85),0 8px 40px rgba(0,0,0,.7);-webkit-text-stroke:2px rgba(0,0,0,.55)">{inner}</div>'
                   f'<div id="{uid_}" style="width:{int(min(MAXW, est))}px;height:7px;background:{GOLD};border-radius:4px;box-shadow:0 0 18px {GOLD}"></div></div>')
            c.pre.append(f'gsap.set("#{uid_}",{{scaleX:0,transformOrigin:"0 50%"}});')
            fx.append(f'tl.to("#{uid_}",{{scaleX:1,duration:{max(t1 - t0 - 0.05, 0.2):.3f},ease:"none"}},{t0:.4f});')
        html = f'<div style="position:absolute;left:0;top:{y}px;width:1080px;display:flex;justify-content:center">{box}</div>'
        c.clip(t0, t1, html, z, cls='', style='position:absolute;left:0;top:0;width:1080px;height:1920px')
        for f_ in fx:
            c.at(f_)


def finish_mt(vo_end, dur):
    nm = TH['name']
    t0, t1 = 0.0, fr(vo_end) + 0.2
    full_style = 'position:absolute;left:0;top:0;width:1080px;height:1920px'
    if nm == 'neon':       # progress outline that fills clockwise all the way round the screen edge
        pid, gid = c.uid('pb'), c.uid('pg')
        svg = (f'<svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;left:0;top:0">'
               f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1F6BFF"/><stop offset="1" stop-color="#2EE6FF"/></linearGradient></defs>'
               f'<rect x="9" y="9" width="1062" height="1902" rx="26" fill="none" stroke="rgba(255,255,255,.14)" stroke-width="18"/>'
               f'<rect id="{pid}" x="9" y="9" width="1062" height="1902" rx="26" fill="none" stroke="url(#{gid})" stroke-width="18" '
               f'stroke-dasharray="5890 5890" stroke-dashoffset="5890" stroke-linecap="butt" style="filter:drop-shadow(0 0 14px #1F6BFF)"/></svg>')
        c.clip(t0, t1, svg, z=960, cls='', style=full_style)
        c.pre.append(f'gsap.set("#{pid}",{{strokeDashoffset:5890}});')
        c.at(f'tl.to("#{pid}",{{strokeDashoffset:0,duration:{t1 - t0:.3f},ease:"none"}},{t0:.4f});')
    elif nm == 'navy':
        pid, did = c.uid('pb'), c.uid('pd')
        per = 2 * (1062 + 1902)
        corners = ''.join(f'<path d="{d}" fill="none" stroke="#F2B705" stroke-width="8" stroke-linecap="round"/>' for d in (
            'M30 110 V30 H110', 'M970 30 H1050 V110', 'M1050 1810 V1890 H970', 'M110 1890 H30 V1810'))
        svg = (f'<svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;left:0;top:0">'
               f'<rect x="9" y="9" width="1062" height="1902" fill="none" stroke="rgba(30,107,255,.18)" stroke-width="10"/>'
               f'<rect id="{pid}" x="9" y="9" width="1062" height="1902" fill="none" stroke="#1E6BFF" stroke-width="10" '
               f'stroke-dasharray="{per} {per}" stroke-dashoffset="{per}" style="filter:drop-shadow(0 0 10px #1E6BFF)"/>{corners}</svg>')
        c.clip(t0, t1, svg, z=960, cls='', style=full_style)
        c.pre.append(f'gsap.set("#{pid}",{{strokeDashoffset:{per}}});')
        c.at(f'tl.to("#{pid}",{{strokeDashoffset:0,duration:{t1 - t0:.3f},ease:"none"}},{t0:.4f});')
    elif nm == 'paper':    # sticker frame
        c.clip(t0, t1, '<div style="position:absolute;left:0;top:0;width:1080px;height:1920px;box-sizing:border-box;border:16px solid #14110F"></div>',
               z=960, cls='', style=full_style)
    else:                  # cinematic letterbox
        c.clip(t0, t1, '<div style="position:absolute;left:0;top:0;width:1080px;height:70px;background:#000"></div>'
               '<div style="position:absolute;left:0;bottom:0;width:1080px;height:70px;background:#000"></div>', z=960, cls='', style=full_style)
    c.clip(fr(vo_end) + 0.2, dur, '<div class="ev1-layer ev1-black"></div>', z=980)
    c.write('index.html', 'assets/ev1/tokens.css', title='Resin Mastery Academy ad')
    c.write_cues('sfx-cues.txt')


def photo_full(t0, t1, photo, z=None, kind='circle', d=0.5, origin='50% 62%'):
    """full-bleed photo with a slow push-in; the scene reveal runs on the wrapper"""
    z = z or zn()
    wid, iid = c.uid('pf'), c.uid('pi')
    html = (f'<div id="{wid}" style="position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden">'
            f'<img id="{iid}" src="assets/img/{photo}.jpg" style="position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover"></div>')
    layer(t0, t1, html, z)
    reveal(wid, t0, kind, d, origin)
    c.at(f'tl.fromTo("#{iid}",{{scale:1.0}},{{scale:1.14,duration:{fr(t1) - fr(t0):.4f},ease:"none",immediateRender:false}},{fr(t0):.4f});')
    return wid
