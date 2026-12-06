"""V61 'festive' — make money from the December season (88 s)."""
from mtlib import *
import mtlib as L
import themes2 as T2

EMPH = {'december', 'millions', 'money', 'festive', 'weddings', 'birthdays', 'anniversaries', 'gifts', 'souvenirs', 'mirrors',
        'collections', 'package', 'rush', 'instagram', 'tiktok', 'whatsapp', 'facebook', 'rema', 'resin', 'mastery', 'academy',
        'consumer', 'supplying', 'link', 'below', '50'}
SKIP = []


def top(): return L.Z[0] + 3


def build(VO_END):
    t = T
    # 1 · millions spent this December
    T2.strips(0.0, t('let') - 0.1, 'ng_decor_01', n=4, label='THIS DECEMBER', label_t=t('December'))
    bigword(t('millions'), t('let') - 0.1, 'MILLIONS', top(), y=860, size=190)
    # 2 · make money from the festive season (typed)
    whoosh(t('let') - 0.1)
    T2.typewriter(t('let') - 0.1, t('You', 8) - 0.1, 'MAKE MONEY FROM|THE FESTIVE SEASON', y=640, size=96, t_start=t('make'), cps=24)
    # 3 · the celebrations hang like baubles
    whoosh(t('You', 8) - 0.1)
    T2.baubles(t('You', 8) - 0.1, t('And', 15) - 0.1,
               [('ng_wedding_09', 'WEDDINGS', t('weddings')), ('ng_birthday_02', 'BIRTHDAYS', t('birthdays')),
                ('ng_wedding_11', 'ANNIVERSARIES', t('anniversaries')), ('ng_corporate_10', 'CORPORATE', t('corporate')),
                ('x027', 'GIFT SHOPPING', t('gift'))])
    # 4 · customized gifts come out of a gift box
    whoosh(t('And', 15) - 0.1)
    T2.giftbox(t('And', 15) - 0.1, t('home') - 0.1, 'x020', t('gifts') - 0.05, label='CUSTOMIZED GIFTS', label_t=t('customized'))
    grid(t('home') - 0.1, t('Now', 22) - 0.1,
         [('x060', 'HOME DECORATION', t('home')), ('x022', 'SOUVENIRS', t('souvenirs')), ('x063', 'BEAUTIFUL ITEMS', t('beautiful'))],
         cols=3, top=520, cell=300, kind='circle')
    # 5 · what the business can offer
    whoosh(t('Now', 22) - 0.1)
    listcards(t('Now', 22) - 0.1, t('trays') - 0.15,
              [('RESIN MIRRORS', t('mirrors')), ('PHOTO FRAMES', t('photo')), ('NAME PLAQUES', t('name')), ('JEWELRY', t('jewelry'))],
              y0=420, step=150, thumbs={0: 'p060', 1: 'p055', 3: 'p035'}, title='A BUSINESS THAT OFFERS', title_t=t('business', 23))
    listcards(t('trays') - 0.15, t('You', 32) - 0.1,
              [('TRAYS', t('trays')), ('CANDLES', t('Candles')), ('DIFFUSERS', t('Diffusers'))], y0=480, step=150, thumbs={0: 'p003'})
    # 6 · December collections, packaged beautifully
    whoosh(t('You', 32) - 0.1)
    T2.giftbox(t('You', 32) - 0.1, t('Your', 39) - 0.1, 'p048', t('package') - 0.05, label='DECEMBER COLLECTIONS', label_t=t('collections'))
    # 7 · who buys
    whoosh(t('Your', 39) - 0.1)
    listcards(t('Your', 39) - 0.1, t('and', 45.8) - 0.1,
              [('INDIVIDUALS', t('individuals')), ('GIFT SHOPS', t('gift', 42)), ('EVENT PLANNERS', t('event')),
               ('CORPORATE ORGANIZATIONS', t('organizations'))],
              y0=420, step=150, thumbs={0: 'ng_birthday_08', 1: 'st_party_2', 2: 'ng_decor_05', 3: 'ng_corporate_09'})
    whoosh(t('and', 45.8) - 0.1)
    photo_full(t('and', 45.8) - 0.1, t('You', 50.5) - 0.1, 'ng_corporate_05', kind='circle')
    bigword(t('gifts', 47), t('You', 50.5) - 0.1, 'GIFTS FOR STAFF|AND CLIENTS', top(), y=520, size=100)
    # 8 · where to reach them (names only)
    whoosh(t('You', 50.5) - 0.1)
    flow(t('You', 50.5) - 0.1, t('And', 58) - 0.1,
         [('INSTAGRAM', t('Instagram')), ('TIKTOK', t('TikTok')), ('WHATSAPP STATUS', t('WhatsApp')), ('FACEBOOK', t('Facebook')),
          ('DIRECT PARTNERSHIP', t('direct'))], y0=300, step=175)
    # 9 · Rema
    whoosh(t('And', 58) - 0.1)
    T2.strips(t('And', 58) - 0.1, t('including') - 0.1, 'x028', n=5, label='RESIN MASTERY ACADEMY', label_t=t('Resin', 59))
    # 10 · what is taught
    whoosh(t('including') - 0.1)
    photo_full(t('including') - 0.1, t('Instead') - 0.1, 'st_ceiling_3', kind='circle')
    T2.chips_over(t('including') - 0.1, t('Instead') - 0.1,
                  [('RESIN CRAFT', t('craft')), ('CANDLES', t('candles', 64)), ('DIFFUSERS', t('diffusers', 65)),
                   ('MARKETING', t('marketing')), ('BUSINESS TRAINING', t('business', 68))], top(), y0=330, step=128)
    # 11 · consumer -> supplier
    whoosh(t('Instead') - 0.1)
    strike_pair(t('Instead') - 0.1, t('If') - 0.1, 'DECEMBER|CONSUMER', 'SUPPLYING', t('December', 71), t('you', 72.5), t('supplying'),
                y=520, wsize=140, rsize=170, rgap=340)
    # 12 · the call to action
    whoosh(t('If') - 0.1)
    photo_full(t('If') - 0.1, t('We', 81.5) - 0.1, 'x064', kind='circle')
    T2.cta2(t('click'), t('people', 82.8), 'CLICK THE LINK BELOW')
    # 13 · 50 people before the year ends
    L.seats(t('We', 81.5) - 0.1, VO_END + 0.3, t('50'), 0.9, label='PEOPLE BEFORE THE YEAR ENDS')
    T2.confetti(t('50') + 1.0, 540, 700, 36, z=L.zn(8))
    return EMPH, SKIP
