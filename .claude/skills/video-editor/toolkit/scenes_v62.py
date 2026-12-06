"""V62 'ledger' — an extra 1 million Naira every week (98 s)."""
from mtlib import *
import mtlib as L
import themes2 as T2

EMPH = {'million', 'naira', 'week', 'mirror', 'clock', 'lamp', 'trays', 'numbers', 'weekly', 'sales', 'costs', 'price', 'pictures',
        'offers', 'instagram', 'tiktok', 'whatsapp', 'referrals', 'website', 'catalog', 'rema', 'link', 'below', 'skill', 'business'}
SKIP = []


def top(): return L.Z[0] + 3


def build(VO_END):
    t = T
    # 1 · the hook number
    stat(0.0, t('Well') - 0.1, [dict(pre='₦', v=1000000, label='EXTRA, EVERY WEEK', t=t('1'), d=0.9, size=170, y=640, lt=t('every'), lsize=54)])
    # 2 · a product-based resin business: the shop on a phone
    whoosh(t('Well') - 0.1)
    T2.phone(t('Well') - 0.1, t('Well', 11) - 0.1, ['p031', 'p009', 'p022', 'p018', 'x056', 'x061'], title='RESIN BUSINESS',
             t_scroll=t('structured'), kind='rise')
    # 3 · what you could be selling
    whoosh(t('Well', 11) - 0.1)
    grid(t('Well', 11) - 0.1, t('You', 18) - 0.1,
         [('p012', 'MIRROR', t('mirror')), ('p008', 'WALL CLOCK', t('clock')), ('p004', 'TRAYS', t('trays')),
          ('x007', 'DECORATIVE PRODUCTS', t('decorative'))], cols=2, top=330, cell=360, kind='circle')
    bigword(t('lamp'), t('trays') - 0.05, 'RESIN LAMP', top(), y=760, size=130, light=False)
    # 4 · not one customer, not one product
    whoosh(t('You', 18) - 0.1)
    strike_pair(t('You', 18) - 0.1, t('You', 21.4) - 0.05, 'ONE CUSTOMER|ONE PRODUCT', '', t('one'), t('product', 21), t('product', 21) + 0.2,
                y=600, wsize=130)
    # 5 · who buys what
    whoosh(t('You', 21.4) - 0.05)
    listcards(t('You', 21.4) - 0.05, t('Now', 30) - 0.1,
              [('MIRRORS → HOME OWNERS', t('home')), ('WALL CLOCKS → GIFTS', t('gifts')), ('LAMPS → DECORATORS', t('interior')),
               ('TRAYS → GIFT SHOPS', t('gift', 29))], y0=420, step=150)
    # 6 · the numbers: 5 days x 200,000 = 1 million
    whoosh(t('Now', 30) - 0.1)
    T2.barchart(t('Now', 30) - 0.1, t('Well', 39) - 0.1,
                [('MON', 200000, t('200,000')), ('TUE', 200000, t('5') - 0.2), ('WED', 200000, t('5')), ('THU', 200000, t('selling', 36.8)),
                 ('FRI', 200000, t('days', 37))],
                dict(pre='₦', v=1000000, label='WEEKLY SALES', t=t('1', 37.5), d=0.8), title='THE NUMBERS', title_t=t('numbers'))
    # 7 · sounds simple / a combination of orders
    whoosh(t('Well', 39) - 0.1)
    T2.typewriter(t('Well', 39) - 0.1, t('through', 43.8) - 0.1, 'IT SOUNDS|SIMPLE', y=700, size=150, t_start=t('sounds'), cps=16)
    whoosh(t('through', 43.8) - 0.1)
    T2.toasts(t('through', 43.8) - 0.1, t('But', 49) - 0.1,
              [('Individual order', 'New order received', t('individual')), ('Repeat customer', 'Ordered again', t('repeated')),
               ('Bulk purchase', 'Large order request', t('bulk'))], y0=480, step=200, title='A COMBINATION', title_t=t('combination'))
    # 8 · more than making beautiful products
    whoosh(t('But', 49) - 0.1)
    listcards(t('But', 49) - 0.1, t('You', 56.8) - 0.1,
              [('UNDERSTAND YOUR COSTS', t('understand')), ('PRICE YOUR PRODUCTS', t('price'))], y0=620, step=160,
              title='MORE THAN MAKING', title_t=t('But', 49) + 0.15)
    # 9 · quality pictures, attractive offers
    whoosh(t('You', 56.8) - 0.1)
    L.ambient(t('You', 56.8) - 0.1, t('reach', 62) - 0.1, L.zn(8))
    photo_card(t('You', 56.8) - 0.1, t('reach', 62) - 0.1, 'x048', L.zn(8), top=280, h=880, w=860)
    T2.chips_over(t('You', 56.8) - 0.1, t('reach', 62) - 0.1, [('QUALITY PICTURES', t('quality')), ('ATTRACTIVE OFFERS', t('attractive'))],
                  top(), y0=1000, step=130)
    # 10 · reach potential customers
    whoosh(t('reach', 62) - 0.1)
    T2.strips(t('reach', 62) - 0.1, t('You', 67) - 0.1, 'x045', n=4, label='REACH POTENTIAL CUSTOMERS', label_t=t('potential', 62))
    # 11 · the channels as notifications, then website / ads / catalog
    whoosh(t('You', 67) - 0.1)
    T2.toasts(t('You', 67) - 0.1, t('You', 71.2) - 0.1,
              [('Instagram', 'New message', t('Instagram')), ('TikTok', 'New comment', t('TikTok')), ('WhatsApp', 'New chat', t('WhatsApp')),
               ('Referral', 'A friend recommended you', t('referrals'))], y0=380, step=190)
    whoosh(t('You', 71.2) - 0.1)
    flow(t('You', 71.2) - 0.1, t('And', 75) - 0.1,
         [('WEBSITE', t('website')), ('PAID ADVERTISING', t('paid')), ('YOUR CATALOG', t('catalog'))], y0=420, step=220)
    # 12 · Rema teaches making + the business
    whoosh(t('And', 75) - 0.1)
    photo_full(t('And', 75) - 0.1, t('And', 82) - 0.1, 'x055', kind='circle')
    bigword(t('Rema'), t('how', 78.8) - 0.05, 'REMA', top(), y=640, size=220)
    bigword(t('how', 78.8), t('And', 82) - 0.1, 'THE BUSINESS|BEHIND SELLING', top(), y=600, size=110)
    # 13 · several products for different customers
    whoosh(t('And', 82) - 0.1)
    grid(t('And', 82) - 0.1, t('This', 86) - 0.1, [('p042', '', t('several')), ('x040', '', t('products', 83)), ('p002', '', t('different', 84))],
         cols=3, top=560, cell=300, label=False, kind='circle', title='SEVERAL PRODUCTS', title_t=t('several'))
    # 14 · different aspects of one skill (typed)
    whoosh(t('This', 86) - 0.1)
    T2.typewriter(t('This', 86) - 0.1, t('If', 91.8) - 0.1, 'MAKING MONEY FROM|DIFFERENT ASPECTS', y=660, size=96, t_start=t('making'), cps=22)
    # 15 · the call to action
    whoosh(t('If', 91.8) - 0.1)
    T2.strips(t('If', 91.8) - 0.1, VO_END + 0.3, 'p017', n=4)
    T2.cta2(t('click'), VO_END + 0.3, 'CLICK THE LINK BELOW')
    return EMPH, SKIP
