"""MT0 — 'supplying 10,000 customized resin keychains = 25 million Naira' (92 s)"""
from mtlib import *
import mtlib as L

EMPH = {'10,000', '25', 'million', 'naira', 'sales', 'revenue', 'profit', 'weddings', 'events', 'hotels', 'souvenirs', 'gifts',
        'rema', 'resin', '50', 'link', 'below', '2.5', '1,000', 'pieces', 'bulk', 'buyers'}
SKIP = []


def top(): return L.Z[0] + 3


def build(VO_END):
    t = T
    L.AMB[:] = ['p036', 'p034', 'p056', 'p030', 'p038', 'p040', 'p039', 'p057', 'p037']
    # 1 · hook: keychains pop in, then the number lands
    grid(0.0, t('customized') - 1.1, [('p036', '', 0.25), ('p034', '', 0.6), ('p056', '', 0.95), ('p030', '', 1.3), ('p038', '', 1.65), ('p040', '', 2.0)],
         cols=3, top=420, cell=320, label=False, kind=None)
    stat(t('10,000') - 0.2, t('can') + 0.25, [dict(pre='', v=10000, label='CUSTOMIZED RESIN KEYCHAINS', t=t('10,000'), d=0.9, size=220, y=640, lt=t('customized') + 0.1, lsize=52)])
    # 2 · 25 million
    whoosh(t('can') + 0.2)
    stat(t('can') + 0.25, t('Now') - 0.1, [dict(pre='₦', v=25000000, label='IN SALES IN JUST A MONTH', t=t('25'), d=0.9, size=150, y=650, lt=t('sales'), lsize=52)])
    # 3 · who buys
    whoosh(t('weddings') - 0.9)
    listcards(t('Now') - 0.1, t('customized', t('businesses')) - 0.2,
              [('WEDDINGS', t('weddings')), ('CORPORATE EVENTS', t('corporate')), ('CONFERENCES', t('conferences')), ('HOTELS', t('hotels')),
               ('REAL ESTATE COMPANIES', t('real')), ('OTHER BUSINESSES', t('other'))],
              y0=330, step=148, bg_clip='c02', ms=0.5, thumbs={0: 'st_party_0', 1: 'p037', 2: 'p044', 3: 'st_hotel_8', 4: 'p039', 5: 'p046'})
    whoosh(t('customized', t('businesses')) - 0.1)
    grid(t('customized', t('businesses')) - 0.2, t('Now', t('gifts')) - 0.1,
         [('p047', 'CUSTOMIZED SOUVENIRS', t('souvenirs')), ('p052', 'BRANDED GIFTS', t('branded'))], cols=2, top=330, cell=470, kind='circle')
    # 4 · example
    whoosh(t('Now', t('gifts')) - 0.1)
    photo_card(t('Now', t('gifts')) - 0.1, t('Imagine') - 0.1, 'p058', zn(8), top=300, h=1000, bgclip=None, kind='zoom')
    # 5 · the math
    L.ambient(t('Imagine') - 0.1, t('I\'m') - 0.05, zn(8))
    equation(t('Imagine') - 0.1, t('I\'m') - 0.05,
             dict(pre='', v=1000, label='PIECES', t=t('1,000'), d=0.8), dict(pre='₦', v=2500, label='PER PIECE', t=t('2500'), d=0.8),
             dict(pre='₦', v=2500000, label='REVENUE', t=t('2.5'), d=1.0, color=GOLD), y=470)
    whoosh(t('I\'m') - 0.05)
    strike_pair(t('I\'m') - 0.05, t('Now', t('revenue')) - 0.1, 'PROFIT', 'REVENUE', t('profit') - 0.05, t('profit') + 0.15, t('revenue', t('profit')) - 0.05, y=620)
    # 6 · ten orders
    whoosh(t('Now', t('revenue')) - 0.1)
    stat(t('Now', t('revenue')) - 0.1, t('And', t('gross')) - 0.1, [
        dict(pre='', v=10, label='SIMILAR ORDERS', t=t('10'), d=0.6, size=130, y=330, lt=t('similar'), lsize=48, hit=False),
        dict(pre='', v=10000, label='PIECES', t=t('10,000', 40), d=0.8, size=130, y=700, lt=t('pieces', 41), lsize=48),
        dict(pre='₦', v=25000000, label='GROSS SALES', t=t('25', 43), d=0.9, size=120, y=1060, lt=t('gross'), lsize=48)])
    # 7 · what decides real profit
    whoosh(t('And', t('gross')) - 0.1)
    listcards(t('And', t('gross')) - 0.1, t('But', 54) - 0.1,
              [('PRODUCTION CAPACITY', t('production')), ('MATERIAL COST', t('material')), ('LABOR', t('labor')), ('DELIVERY', t('delivery')),
               ('CUSTOMER ACQUISITION', t('customer'))], y0=300, step=150, bg_clip='c19', ms=1.0)
    bigword(t('actual'), t('But', 54) - 0.05, 'ACTUAL|PROFIT', top(), y=1000, size=120)
    # 8 · bulk buyers
    whoosh(t('But', 54) - 0.05)
    full(t('But', 54) - 0.05, t('And', t('right', 55)) - 0.1, 'c22', 2.0, kind='circle')
    bigword(t('bulk'), t('fulfill') - 0.05, 'BULK BUYERS', top(), y=540, size=130)
    bigword(t('fulfill'), t('And', t('right', 55)) - 0.1, 'FULFILL|ORDERS', top(), y=520, size=130)
    # 9 · what Rema teaches
    whoosh(t('And', t('right', 55)) - 0.1)
    flow(t('And', t('right', 55)) - 0.1, t('You', 69) - 0.1,
         [('PRODUCT CREATION', t('product', 62)), ('CUSTOMIZE', t('customize', 62)), ('COST', t('cost', 65)), ('PRICE', t('price', 66)), ('SELL', t('selling', 68))],
         bg_clip='c15', ms=1.0, y0=520, step=170, title='REMA', title_t=t('Rema'))
    # 10 · who you market to
    whoosh(t('You', 69) - 0.1)
    listcards(t('You', 69) - 0.1, t('direct') - 0.5,
              [('EVENT PLANNERS', t('event', 70)), ('WEDDING VENDORS', t('wedding', 72)), ('CORPORATE ORGANIZATIONS', t('corporate', 73)),
               ('BUSINESSES', t('businesses', 75))], y0=360, step=150, bg_clip='c26', ms=6.0)
    whoosh(t('direct') - 0.5)
    listcards(t('direct') - 0.5, t('And', t('paid')) - 0.1,
              [('DIRECT OUTREACH', t('direct')), ('SOCIAL MEDIA', t('social')), ('PAID ADVERTISING', t('paid'))],
              y0=380, step=150, bg_clip='c18', ms=6.0)
    # 11 · one business opportunity
    whoosh(t('And', t('paid')) - 0.1)
    full(t('And', t('paid')) - 0.1, t('If') - 0.05, 'c24', 3.0, kind='circle')
    bigword(t('one', 79), t('explore') + 0.2, 'ONE BUSINESS|OPPORTUNITY', top(), y=500, size=105)
    # 12 · the offer
    whoosh(t('If') - 0.05)
    full(t('If') - 0.05, t('only') - 0.1, 'c05', 0.0, kind='circle')
    cta(t('click'), t('click') + 1.7)
    # 13 · 50 seats
    L.seats(t('only') - 0.1, t("I'll") - 0.05, t('50'), 0.9, label='PEOPLE THIS YEAR')
    whoosh(t("I'll") - 0.05)
    L.ambient(t("I'll") - 0.05, VO_END + 0.3, zn(8))
    bigword(t("I'll") - 0.05, VO_END + 0.3, 'SEE YOU IN|OUR TRAINING', top(), y=640, size=130)
    return EMPH, SKIP
