"""P61 'festive' (picture-first): make money from the December season. Glowing gold-framed photos over the user's clips."""
import mtlib as L
import themes2 as T2
import pics as P
from pics import whoosh, hit

EMPH = {'december', 'millions', 'money', 'festive', 'weddings', 'birthdays', 'anniversaries', 'gifts', 'souvenirs', 'mirrors',
        'collections', 'package', 'rush', 'instagram', 'tiktok', 'whatsapp', 'facebook', 'rema', 'resin', 'mastery', 'academy',
        'consumer', 'supplying', 'link', 'below', '50'}
SKIP = []


def build(VO_END):
    DUR = VO_END + 1.0
    P.reel([(0, 'c07', 0), (12.0, 'c09', 0), (24.0, 'c27', 0), (36.0, 'c03', 0), (48.0, 'c17', 0),
            (60.0, 'c14', 0), (72.0, 'c12', 0), (84.0, 'c23', 0)], DUR)
    # 1 · millions spent this December
    P.strips(0.0, 2.3, 'ng_decor_01', n=4)
    P.fullclip(2.0, 4.1, 'b_countingmoney_01', 2)
    P.tag(2.0, 4.0, 'MILLIONS', t_on=2.12, y=320, sub='THIS DECEMBER', sub_t=2.84)
    hit(2.12)
    # 2 · make money from the same season
    whoosh(3.7)
    P.clipcard(3.7, 10.2, 'c21', 3, label='MAKE MONEY THIS SEASON', label_t=5.68)
    # 3 · the celebrations
    whoosh(9.8)
    P.pics([('ng_wedding_09', 'WEDDINGS', 9.92), ('ng_birthday_02', 'BIRTHDAYS', 10.92), ('ng_wedding_11', 'ANNIVERSARIES', 11.70),
            ('ng_corporate_10', 'CORPORATE CELEBRATIONS', 12.72), ('p032', 'GIFT SHOPPING', 14.16)], 16.6)
    # 4 · what people buy
    whoosh(16.1)
    P.pics([('p036', 'CUSTOMIZED GIFTS', 16.28), ('x065', 'HOME DECORATION', 17.96), ('p056', 'SOUVENIRS', 19.36),
            ('x059', 'BEAUTIFUL ITEMS', 20.16), ('ng_wedding_17', 'FOR LOVED ONES', 21.44)], 24.9)
    # 5 · what your business can offer
    whoosh(24.2)
    P.pics([('p060', 'RESIN MIRRORS', 24.32), ('p055', 'PHOTO FRAMES', 26.16), ('p001', 'NAME PLAQUES', 27.48),
            ('p041', 'JEWELRY', 28.52), ('p061', 'TRAYS', 29.52)], 30.9)
    P.clipcard(30.3, 32.8, 'c22', 14, label='CANDLES & DIFFUSERS', label_t=30.50)
    # 6 · December collections, packaged, promoted early
    whoosh(32.3)
    P.tiles(32.3, 35.8, [('x039', None, 33.50), ('x038', None, 33.75), ('p057', None, 34.0), ('p050', None, 34.25)],
            layout='quad', title='DECEMBER COLLECTIONS', title_t=34.06)
    P.pics([('p045', 'PACKAGED BEAUTIFULLY', 35.36)], 37.1)
    P.clipcard(36.6, 41.4, 'c19', 2, label='PROMOTE BEFORE THE RUSH', label_t=36.78, i=1)
    # 7 · who buys
    whoosh(40.9)
    P.pics([('ng_birthday_08', 'INDIVIDUALS', 41.02)], 43.0)
    P.clipcard(42.5, 44.2, 'b_flowershop_01', 0, label='GIFT SHOPS', label_t=42.60)
    P.pics([('ng_decor_05', 'EVENT PLANNERS', 43.68), ('ng_corporate_09', 'CORPORATE ORGANIZATIONS', 44.86),
            ('p035', 'GIFTS FOR STAFF & CLIENTS', 47.88)], 51.3)
    # 8 · where to reach them (names only, no logos)
    whoosh(50.8)
    P.tiles(50.8, 57.0, [('p016', 'INSTAGRAM', 51.82), ('x043', 'TIKTOK', 53.70), ('p027', 'WHATSAPP STATUS', 54.62), ('x045', 'FACEBOOK', 55.82)])
    P.pics([('ng_party_07', 'DIRECT PARTNERSHIP', 56.64)], 58.7)
    # 9 · Rema
    whoosh(58.2)
    P.fullclip(58.2, 63.4, 'c24', 0, label='RESIN MASTERY ACADEMY', label_t=59.66)
    P.clipcard(63.0, 65.3, 'c26', 3, label='RESIN CRAFT', label_t=63.50)
    P.clipcard(64.9, 71.8, 'c18', 2, label='CANDLES & DIFFUSERS', label_t=65.02, i=1)
    T2.chips_over(67.4, 71.6, [('MARKETING', 67.60), ('BUSINESS TRAINING', 68.84)], L.zn(4), y0=300, step=150)
    # 10 · consumer -> supplier
    whoosh(71.4)
    P.pics([('ng_party_02', 'DECEMBER CONSUMER', 71.58), ('p034', 'THE SUPPLIER', 75.68)], 79.0)
    P.stamp(72.96, 75.5, 'NOT ONLY', y=620)
    # 11 · call to action
    whoosh(78.6)
    P.fullpic(78.6, 82.4, 'x064')
    T2.cta2(80.66, 82.2, 'CLICK THE LINK BELOW')
    # 12 · 50 people before the year ends
    L.seats(81.9, VO_END + 0.3, 82.62, 0.9, label='PEOPLE BEFORE THE YEAR ENDS')
    T2.confetti(83.6, 540, 700, 36, z=L.zn(8))
    return EMPH, SKIP
