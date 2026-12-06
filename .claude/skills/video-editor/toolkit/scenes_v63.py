"""V63 'navy' (approved brand style) — 10 million Naira in 30 days with bulk orders (97 s)."""
from mtlib import *
import mtlib as L
import themes2 as T2

EMPH = {'bulk', 'orders', 'sales', 'quantities', 'hotels', 'wholesale', 'corporate', 'strategy', 'package', 'instagram', 'tiktok',
        'whatsapp', 'adverts', 'rema', 'costing', 'pricing', 'marketing', 'sell', 'quantity', 'link', 'below', 'resin', 'mastery', 'academy'}
SKIP = []


def top(): return L.Z[0] + 3


def build(VO_END):
    t = T
    # 1 · the target
    T2.strips(0.0, t('10') - 0.25, 'st_hotel_9', n=4, label='RESIN PRODUCT BUSINESS', label_t=t('resin'))
    stat(t('10') - 0.25, t('And') - 0.1, [dict(pre='₦', v=10000000, label='IN SALES · 30 DAYS', t=t('10'), d=1.0, size=150, y=660, lt=t('30'), lsize=56)])
    # 2 · you don't need 10,000 customers
    whoosh(t('And') - 0.1)
    strike_pair(t('And') - 0.1, t('Now') - 0.1, '10,000|CUSTOMERS', '', t('10,000'), t('No'), t('No') + 0.2, y=600, wsize=150)
    # 3 · products
    whoosh(t('Now') - 0.1)
    listcards(t('Now') - 0.1, t('You', 19) - 0.1,
              [('RESIN LAMPS', t('lamp')), ('CUSTOMIZED TRAYS', t('customized')), ('DECORATIVE ACCESSORIES', t('decorative')),
               ('PERSONALIZED HOME PRODUCTS', t('personalized'))], y0=420, step=150, thumbs={2: 'x016', 3: 'st_ceiling_9'})
    # 4 · one person, one item -> quantities
    whoosh(t('You', 19) - 0.1)
    strike_pair(t('You', 19) - 0.1, t('You', 24) - 0.1, 'ONE PERSON|ONE ITEM', 'SELL IN|QUANTITIES', t('one'), t('think'), t('quantities'),
                y=430, wsize=130, rsize=140, rgap=330)
    # 5 · who to approach
    whoosh(t('You', 24) - 0.1)
    grid(t('You', 24) - 0.1, t("Let's", 33) - 0.1,
         [('st_ceiling_6', 'FURNITURE STORES', t('furniture')), ('st_ceiling_2', 'INTERIOR DECORATORS', t('interior')),
          ('ng_decor_04', 'EVENT PLANNERS', t('event')), ('x018', 'GIFT SHOPS', t('gift')), ('ng_hotel_01', 'HOTELS', t('hotels')),
          ('ng_corporate_03', 'CORPORATE ORGANIZATIONS', t('corporate'))], cols=3, top=330, cell=290, kind='circle')
    # 6 · 20 bulk orders x 500,000 = 10 million (the approved test scene)
    whoosh(t("Let's", 33) - 0.1)
    grid(t("Let's", 33) - 0.1, t('worth') - 0.1,
         [('p059', 'KEYCHAINS', t("Let's", 33)), ('p045', 'GIFT BOXES', t('secure')), ('p032', 'NOTEBOOKS', t('20')), ('p015', 'CLOCKS', t('bulk'))],
         cols=2, top=430, cell=330, kind='splitV', title='20 BULK ORDERS', title_t=t('20'))
    equation(t('worth') - 0.1, t('Or', 40) - 0.1,
             dict(pre='', v=20, label='BULK ORDERS', t=t('worth') + 0.05, d=0.4),
             dict(pre='₦', v=500000, label='EACH', t=t('500,000'), d=0.7),
             dict(pre='₦', v=10000000, label='IN SALES · ONE MONTH', t=t('10', 38), d=0.9, color=GOLD), y=400)
    # 7 · combine individual + wholesale + corporate
    whoosh(t('Or', 40) - 0.1)
    flow(t('Or', 40) - 0.1, t('The', 46) - 0.1,
         [('INDIVIDUAL ORDERS', t('individual', 41)), ('WHOLESALE ORDERS', t('wholesale')), ('CORPORATE ORDERS', t('corporate', 44))],
         y0=440, step=220, title='COMBINE', title_t=t('combine'))
    # 8 · the strategy
    whoosh(t('The', 46) - 0.1)
    T2.typewriter(t('The', 46) - 0.1, t('Then') - 0.1, 'CREATE PRODUCTS|PEOPLE WANT', y=680, size=120, t_start=t('create', 47), cps=20)
    whoosh(t('Then') - 0.1)
    listcards(t('Then') - 0.1, t('You', 56.8) - 0.1,
              [('PACKAGE THEM PROPERLY', t('package')), ('CALCULATE PRODUCTION COST', t('calculate')), ('A SYSTEM FOR GETTING ORDERS', t('system'))],
              y0=480, step=160, title='THE STRATEGY')
    # 9 · showcase on Instagram, TikTok, WhatsApp catalogs
    whoosh(t('You', 56.8) - 0.1)
    L.ambient(t('You', 56.8) - 0.1, t('You', 62) - 0.1, L.zn(8))
    photo_card(t('You', 56.8) - 0.1, t('You', 62) - 0.1, 'p051', L.zn(8), top=280, h=900, w=860)
    T2.chips_over(t('You', 56.8) - 0.1, t('You', 62) - 0.1,
                  [('INSTAGRAM', t('Instagram')), ('TIKTOK', t('TikTok')), ('WHATSAPP CATALOGS', t('WhatsApp'))], top(), y0=900, step=130)
    # 10 · bulk buyers directly + adverts
    whoosh(t('You', 62) - 0.1)
    photo_full(t('You', 62) - 0.1, t('And', 69) - 0.1, 'ng_corporate_08', kind='circle')
    bigword(t('bulk', 63), t('run') - 0.05, 'BULK|BUYERS', top(), y=520, size=180)
    bigword(t('run'), t('And', 69) - 0.1, 'RUN|ADVERTS', top(), y=520, size=180)
    # 11 · Rema teaches products, then costing / pricing / marketing
    whoosh(t('And', 69) - 0.1)
    card(t('And', 69) - 0.1, t('as', 77.5) - 0.1, 'c16', 0.0, kind='circle', top=300, h=900, w=820)
    T2.chips_over(t('And', 69) - 0.1, t('as', 77.5) - 0.1,
                  [('PRODUCT CREATION', t('creation')), ('LAMPS', t('lamps')), ('TRAYS', t('trays', 74)), ('DECORATIVE PIECES', t('decorative', 75))],
                  top(), y0=320, step=125, side='right')
    whoosh(t('as', 77.5) - 0.1)
    flow(t('as', 77.5) - 0.1, t('So') - 0.1, [('COSTING', t('costing')), ('PRICING', t('pricing')), ('MARKETING', t('marketing'))],
         y0=440, step=220)
    # 12 · make -> sell
    whoosh(t('So') - 0.1)
    strike_pair(t('So') - 0.1, t('who', 87) - 0.1, 'WHAT YOU|CAN MAKE', 'WHAT YOU|CAN SELL', t('what', 82.5), t('start'), t('sell'),
                y=430, wsize=140, rsize=150, rgap=330)
    whoosh(t('who', 87) - 0.1)
    listcards(t('who', 87) - 0.1, t('If') - 0.1, [('WHO YOU CAN SELL TO', t('who', 87)), ('IN WHAT QUANTITY', t('quantity'))], y0=640, step=170)
    # 13 · the call to action
    whoosh(t('If') - 0.1)
    photo_full(t('If') - 0.1, VO_END + 0.3, 'st_hotel_4', kind='circle')
    bigword(t('Resin', 92), t('click') - 0.1, 'RESIN MASTERY|ACADEMY', top(), y=600, size=120)
    T2.cta2(t('click'), VO_END + 0.3, 'CLICK THE LINK BELOW')
    return EMPH, SKIP
