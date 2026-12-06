"""MT2 — 'securing a hotel interior contract worth 10 million Naira' (104 s)"""
from mtlib import *
import mtlib as L

EMPH = {'10', 'million', 'naira', 'hotel', 'hotels', 'interior', 'interiors', 'resin', 'floor', 'flooring', 'wall', 'tables', 'countertops',
        'furniture', 'contract', 'instagram', 'portfolio', 'price', 'market', 'clients', 'commercial', 'big', 'money', '50', 'profitable',
        'link', 'below', 'mastery', 'academy', 'first'}
SKIP = []


def top(): return L.Z[0] + 3


def build(VO_END):
    t = T
    L.AMB[:] = ['p063', 'p064', 'p021', 'p067', 'p065', 'p023', 'p011', 'p066', 'p028']
    # 1 · the hook
    full(0.0, t('10') - 0.1, 'c03', 2.0, kind=None)
    bigword(t('hotel'), t('10') - 0.1, 'HOTEL INTERIOR|CONTRACT', top(), y=500, size=100)
    stat(t('10') - 0.1, t('Well') - 0.05, [dict(pre='₦', v=10000000, label='HOTEL INTERIOR CONTRACT', t=t('10'), d=0.9, size=150, y=650, lt=t('Naira') + 0.2, lsize=48)])
    # 2 · the business you can build
    whoosh(t('Well') - 0.05)
    card(t('Well') - 0.05, t('Now') - 0.1, 'b_manhattannight_02', 1.0, top=300, h=1000)
    # 3 · hotels invest in interiors
    whoosh(t('Now') - 0.1)
    photo_full(t('Now') - 0.1, t('And', 14) - 0.1, 'st_hotel_8', kind='circle')
    bigword(t('hotels'), t('interiors') - 0.05, 'HOTELS', top(), y=560, size=190)
    bigword(t('interiors'), t('And', 14) - 0.1, 'INTERIORS', top(), y=560, size=170, color=GOLD)
    # 4 · what they buy
    whoosh(t('And', 14) - 0.1)
    grid(t('And', 14) - 0.1, t('They') - 0.1,
         [('p063', 'RESIN FLOOR', t('floor')), ('p064', 'FEATURE WALLS', t('feature')), ('p014', 'RECEPTION DESK', t('reception')),
          ('p067', 'TABLES', t('tables')), ('p065', 'COUNTERTOPS', t('countertops')), ('p023', 'CUSTOMIZED FURNITURE', t('furniture'))],
         cols=3, top=420, cell=330, title='DECORATIVE RESIN', title_t=t('decorative'))
    # 5 · more than decoration
    whoosh(t('They') - 0.1)
    strike_pair(t('They') - 0.1, t('Now', 28) - 0.1, 'JUST DECORATIVE|ITEMS', 'A LARGER|INTERIOR PROJECT', t('just', 24) - 0.05, t('items') + 0.1,
                t('larger') - 0.1, y=430, wsize=100, rsize=100, rgap=320)
    # 6 · supply and install
    whoosh(t('Now', 28) - 0.1)
    card(t('Now', 28) - 0.1, t('You', 32) - 0.1, 'c09', 0.0, top=300, h=1000)
    bigword(t('supply'), t('install') - 0.05, 'SUPPLY', top(), y=640, size=170)
    bigword(t('install'), t('You', 32) - 0.1, 'INSTALL', top(), y=640, size=170, color=GOLD)
    # 7 · who to approach
    whoosh(t('You', 32) - 0.1)
    listcards(t('You', 32) - 0.1, t('You', 40) - 0.1,
              [('HOTEL OWNERS', t('hotel', 33)), ('INTERIOR DESIGNERS', t('interior', 35)), ('PROPERTY DEVELOPERS', t('property')),
               ('ARCHITECTS', t('architects')), ('CONTRACTORS', t('contractors'))], y0=340, step=150, bg_clip='b_documentsfilesdesk_01', ms=1.0)
    # 8 · how to get seen
    whoosh(t('You', 40) - 0.1)
    flow(t('You', 40) - 0.1, t('And', 51) - 0.1,
         [('PREVIOUS WORK', t('previous')), ('INSTAGRAM', t('Instagram')), ('PORTFOLIO', t('portfolio')), ('TARGET ADVERTISING', t('target')),
          ('RENOVATION PROJECTS', t('renovation'))], bg_clip='c17', ms=6.0, y0=380, step=170)
    # 9 · what the academy teaches
    whoosh(t('And', 51) - 0.1)
    grid(t('And', 51) - 0.1, t('And', 60) - 0.1,
         [('x004', 'RESIN FLOORING', t('flooring')), ('x041', 'RESIN WALL', t('wall')), ('p019', 'RESIN TABLES', t('tables', 56)),
          ('p020', 'RESIN CHAIRS', t('chairs')), ('p011', 'RESIN COUNTERTOPS', t('countertops', 57)),
          ('x006', 'DECORATIVE APPLICATIONS', t('applications'))], cols=3, top=420, cell=330,
         title='RESIN MASTERY ACADEMY', title_t=t('Resin', 51))
    # 10 · the business side
    whoosh(t('And', 60) - 0.1)
    flow(t('And', 60) - 0.1, t('One') - 0.1,
         [('BUSINESS KNOWLEDGE', t('business', 61)), ('PRICE', t('price')), ('MARKET', t('market')), ('GET CLIENTS', t('clients'))],
         bg_clip='c28', ms=1.0, y0=440, step=200)
    # 11 · one project, many jobs
    whoosh(t('One') - 0.1)
    full(t('One') - 0.1, t('One') + 1.5, 'c07', 2.0, kind='circle')
    full(t('One') + 1.5, t('One') + 2.8, 'c08', 2.0, kind='wipeU')
    full(t('One') + 2.8, t('Yes') - 0.1, 'c16', 0.0, kind='wipeL')
    bigword(t('One'), t('Yes') - 0.1, 'ONE|PROJECT', top(), y=520, size=170)
    # 12 · you enter the hotel
    whoosh(t('Yes') - 0.1)
    photo_full(t('Yes') - 0.1, t('floor', 73) - 0.3, 'st_hotel_6', kind='circle')
    bigword(t('hotel', 72), t('floor', 73) - 0.3, 'HOTEL', top(), y=560, size=190)
    full(t('floor', 73) - 0.3, t('table') - 0.3, 'c01', 5.0, kind='wipeU')
    bigword(t('floor', 73), t('table') - 0.3, 'FLOOR', top(), y=560, size=190, color=GOLD)
    full(t('table') - 0.3, t('countertop') - 0.3, 'c13', 3.0, kind='wipeL')
    bigword(t('table'), t('countertop') - 0.3, 'TABLE', top(), y=560, size=190)
    photo_full(t('countertop') - 0.3, t('resin', 78) - 0.2, 'p010', kind='circle')
    bigword(t('countertop'), t('resin', 78) - 0.2, 'COUNTERTOP', top(), y=560, size=150, color=GOLD)
    photo_full(t('resin', 78) - 0.2, t('mirrors') - 0.3, 'x043', kind='wipeU')
    bigword(t('clock'), t('mirrors') - 0.3, 'WALL CLOCK', top(), y=560, size=150)
    photo_card(t('mirrors') - 0.3, t('And', 81) - 0.1, 'x059', zn(8), top=300, h=1000, bgclip=None)
    bigword(t('mirrors'), t('And', 81) - 0.1, 'MIRRORS', top(), y=1090, size=150, color=GOLD)
    # 13 · not small crafts
    whoosh(t('And', 81) - 0.1)
    strike_pair(t('And', 81) - 0.1, t("We're", 84) - 0.05, 'SMALL RESIN|CRAFTS', '', t('small') - 0.05, t('crafts') + 0.15, t('small'), y=620, wsize=130, rsize=10)
    whoosh(t("We're", 84) - 0.05)
    photo_full(t("We're", 84) - 0.05, t('And', 89) - 0.1, 'ng_corporate_02', kind='circle')
    bigword(t('commercial'), t('big') - 0.1, 'THE COMMERCIAL|SIDE', top(), y=520, size=120)
    bigword(t('big'), t('And', 89) - 0.1, 'BIG|MONEY', top(), y=480, size=210, color=GOLD)
    # 14 · call to action + 50 people
    whoosh(t('And', 89) - 0.1)
    photo_full(t('And', 89) - 0.1, t('We', 91) - 0.1, 'st_hotel_5', kind='circle')
    cta(t('click'), t('click') + 1.7)
    whoosh(t('We', 91) - 0.1)
    L.seats(t('We', 91) - 0.1, t('train') - 0.15, t('50'), 0.8, label='PEOPLE THIS YEAR')
    whoosh(t('train') - 0.15)
    L.ambient(t('train') - 0.15, t('as', 97) - 0.1, zn(8))
    bigword(t('profitable'), t('as', 97) - 0.1, 'PROFITABLE', top(), y=640, size=150)
    whoosh(t('as', 97) - 0.1)
    stat(t('as', 97) - 0.1, t('click', 100) - 0.1, [dict(pre='₦', v=10000000, label='A MONTH', t=t('10', 98), d=0.9, size=150, y=650, lt=t('month'), lsize=60)])
    whoosh(t('click', 100) - 0.1)
    L.ambient(t('click', 100) - 0.1, VO_END + 0.3, zn(8))
    bigword(t('first'), VO_END + 0.3, 'THE FIRST|50', top(), y=560, size=210)
    cta(t('click', 100), t('click', 100) + 1.7)
    return EMPH, SKIP
