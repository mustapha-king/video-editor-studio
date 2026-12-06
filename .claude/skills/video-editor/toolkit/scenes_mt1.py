"""MT1 — 'a resin product business structured to target 10 million Naira a month' (91 s)"""
from mtlib import *
import mtlib as L

EMPH = {'10', 'million', 'naira', 'monthly', 'sales', 'catalog', 'gifts', 'offices', 'homes', 'margin', 'customers', 'rema', 'resin',
        'mastery', 'academy', 'whatsapp', 'website', 'adverts', 'easier', 'link', 'below', 'business', 'model', '250,000', '40'}
SKIP = []


def top(): return L.Z[0] + 3


def build(VO_END):
    t = T
    L.AMB[:] = ['p013', 'p066', 'p025', 'p006', 'p061', 'p044', 'p067', 'p050', 'p011']
    # 1 · products pop, then the target
    grid(0.0, t('10') - 0.2, [('x037', '', 1.0), ('p062', '', 1.5), ('x038', '', 2.1), ('p061', '', 2.7), ('x054', '', 3.3), ('x059', '', 3.9)],
         cols=3, top=420, cell=320, label=False)
    stat(t('10') - 0.2, t('You', 7) - 0.1, [dict(pre='₦', v=10000000, label='MONTHLY SALES', t=t('10'), d=0.9, size=150, y=650, lt=t('monthly'), lsize=60)])
    # 2 · not one expensive product
    whoosh(t('You', 7) - 0.1)
    strike_pair(t('You', 7) - 0.1, t('Imagine') - 0.1, 'ONE EXPENSIVE|PRODUCT', '', t('one', 9) - 0.1, t('product', 9.5) + 0.15, t('one', 9), bg='clip', clip='c06', ms=1.0, y=560, wsize=120, rsize=10)
    # 3 · the catalog
    whoosh(t('Imagine') - 0.1)
    full(t('Imagine') - 0.1, t('Resin', 12) - 0.1, 'c14', 0.0, kind='circle')
    bigword(t('building'), t('Resin', 12) - 0.05, 'PRODUCT|CATALOG', top(), y=520, size=140)
    whoosh(t('Resin', 12) - 0.1)
    grid(t('Resin', 12) - 0.1, t('You', 19) - 0.1,
         [('p025', 'RESIN MIRROR', t('Resin', 12)), ('x039', 'WALL CLOCK', t('Wall')), ('p001', 'NAME PLUGS', t('name')),
          ('p006', 'RESIN LAMPS', t('resin', 16)), ('x005', 'TRAYS', t('trays')), ('x053', 'DECORATIVE PIECES', t('decorative'))],
         cols=3, top=420, cell=330)
    # 4 · who buys
    whoosh(t('You', 19) - 0.1)
    card(t('You', 19) - 0.1, t('You', 23) - 0.1, 'c27', 1.0, top=300, h=1000)
    whoosh(t('You', 23) - 0.1)
    photo_card(t('You', 23) - 0.1, t('offices') - 0.5, 'p054', zn(8), top=300, h=1000, bgclip=None)
    bigword(t('gifts'), t('offices') - 0.5, 'GIFTS', top(), y=1090, size=140, color=GOLD)
    photo_card(t('offices') - 0.5, t('You', 28) - 0.1, 'x046', zn(8), top=300, h=1000, bgclip=None, tilt=-3)
    bigword(t('offices') - 0.2, t('You', 28) - 0.1, 'OFFICES', top(), y=1090, size=140, color=GOLD)
    whoosh(t('You', 28) - 0.1)
    listcards(t('You', 28) - 0.1, t('For', 34) - 0.1,
              [('INTERIOR DECORATORS', t('interior')), ('FURNITURE', t('furniture')), ('GIFT SHOPS', t('gift', 32)), ('EVENT VENDORS', t('event'))],
              y0=360, step=150, bg_clip='c13', ms=2.0, thumbs={0: 'x062', 1: 'p019', 2: 'p029', 3: 'st_party_3'})
    # 5 · the maths
    whoosh(t('For', 34) - 0.1)
    equation(t('For', 34) - 0.1, t('The', 44) - 0.1,
             dict(pre='₦', v=250000, label='IN SALES PER DAY', t=t('250,000'), d=0.9), dict(pre='', v=40, label='SELLING DAYS', t=t('40'), d=0.6),
             dict(pre='₦', v=10000000, label='GROSS SALES', t=t('10', 42), d=1.1, color=GOLD), y=470)
    # 6 · what matters
    whoosh(t('The', 44) - 0.1)
    flow(t('The', 44) - 0.1, t('process') + 0.35, [('PRODUCT RANGE', t('range')), ('YOUR MARGIN', t('margin')), ('CUSTOMERS', t('customers', 49)),
                                              ('SALES PROCESS', t('process'))], bg_clip='c21', ms=3.0, y0=420, step=190)
    # 7 · calm down
    whoosh(t('process') + 0.35)
    full(t('process') + 0.35, t('Let', 55) - 0.05, 'c11', 0.0, kind='circle')
    # 8 · what Rema teaches
    whoosh(t('Let', 55) - 0.05)
    flow(t('Let', 55) - 0.05, t('You', 66) - 0.1,
         [('CREATE', t('create')), ('CALCULATE COST', t('calculate')), ('SET PRICES', t('set')), ('MARKET', t('market'))],
         bg_clip='c04', ms=2.0, y0=520, step=200, title='REMA', title_t=t('Rema'))
    # 9 · how to get orders
    whoosh(t('You', 66) - 0.1)
    listcards(t('You', 66) - 0.1, t('they') - 0.1,
              [('YOUR OWN CATALOG', t('catalog', 66)), ('POST CONSISTENTLY', t('post')), ('YOUR WHATSAPP', t('WhatsApp')), ('A WEBSITE', t('website')),
               ('RUN ADVERTS', t('adverts'))], y0=340, step=150, bg_clip='c23', ms=4.0)
    whoosh(t('they') - 0.1)
    L.ambient(t('they') - 0.1, t('And', 77) - 0.1, zn(8))
    bigword(t('they'), t('And', 77) - 0.1, 'THEY WOULD|ORDER', top(), y=640, size=150, light=True)
    # 10 · 10 million monthly
    whoosh(t('And', 77) - 0.1)
    stat(t('And', 77) - 0.1, t('Like') - 0.1, [dict(pre='₦', v=10000000, label='MONTHLY', t=t('10', 78), d=0.9, size=150, y=520, lt=t('monthly', 79), lsize=60)])
    bigword(t('very', 80), t('Like') - 0.1, 'VERY MUCH|EASIER', top(), y=900, size=110, light=True)
    # 11 · the academy
    whoosh(t('Like') - 0.1)
    L.ambient(t('Like') - 0.1, t('click') - 0.05, zn(8))
    bigword(t('Resin', 83), t('click') - 0.05, 'RESIN', top(), y=440, size=190, light=True)
    bigword(t('Mastery'), t('click') - 0.05, 'MASTERY', top(), y=650, size=190, color=GOLD, light=True)
    bigword(t('Academy'), t('click') - 0.05, 'ACADEMY', top(), y=860, size=190, light=True)
    # 12 · call to action
    whoosh(t('click') - 0.05)
    full(t('click') - 0.05, VO_END + 0.3, 'c12', 2.0, kind='circle')
    cta(t('click'), t('click') + 1.7)
    bigword(t('business', 88), t('or', 88.9), 'BUSINESS|MODEL', top(), y=520, size=140)
    bigword(t('business', 89), VO_END + 0.3, 'BUSINESS|SIDE', top(), y=520, size=140)
    return EMPH, SKIP
