"""P60 'atlas' (picture-first): sell your resin work worldwide. Postcard-style photo cards over the user's clips."""
import mtlib as L
import themes2 as T2
import pics as P
from pics import whoosh, hit

EMPH = {'nigeria', 'uk', 'us', 'canada', 'world', 'gifts', 'jewelry', 'plaques', 'mirrors', 'online', 'brand', 'catalog',
        'instagram', 'pinterest', 'tiktok', 'website', 'pricing', 'shipping', 'quality', 'better', 'more', 'resin', 'mastery',
        'academy', 'clients', 'street', 'learn'}
SKIP = []


def build(VO_END):
    DUR = VO_END + 1.0
    P.reel([(0, 'c26', 0), (12.0, 'c18', 0), (24.0, 'c03', 0), (36.0, 'c17', 0), (48.0, 'c21', 0),
            (60.0, 'c09', 0), (72.0, 'c27', 0), (84.0, 'c14', 0)], DUR)
    # 1 · sitting in Nigeria, creating beautiful products
    P.strips(0.0, 2.5, 'x057', n=4, label='NIGERIA', label_t=1.40)
    P.clipcard(2.2, 5.6, 'c15', 0, label='BEAUTIFUL PRODUCTS', label_t=2.88)
    # 2 · orders from the UK, US, Canada and the world
    whoosh(5.2)
    P.pics([('p036', 'ORDERS', 5.44)], 7.4)
    P.fullclip(7.0, 12.8, 'b_manhattannight_02', 0)
    T2.chips_over(7.0, 12.6, [('UK', 7.24), ('US', 8.16), ('CANADA', 9.06), ('THE WORLD', 10.62)], L.zn(4), y0=360, step=150)
    # 3 · the products
    whoosh(12.3)
    P.pics([('p045', 'CUSTOMIZED GIFTS', 12.46), ('p051', 'RESIN JEWELRY', 13.86), ('x007', 'DECORATIVE PIECES', 14.66),
            ('p001', 'NAME PLAQUES', 15.72), ('p025', 'MIRRORS', 17.24), ('p044', 'HANDMADE PRODUCTS', 18.20)], 20.4)
    # 4 · showcase online, build a brand, sell beyond your location
    whoosh(19.8)
    P.phone(19.8, 23.0, ['p008', 'p013', 'p016', 'p060', 'x063', 'p010'], title='SHOWCASE ONLINE', t_scroll=20.6)
    P.pics([('p049', 'BUILD A BRAND', 22.58)], 24.9)
    P.clipcard(24.4, 31.4, 'b_manhattannight_01', 0, label='BEYOND YOUR LOCATION', label_t=24.94, i=1)
    P.stamp(29.1, 31.2, 'NO LIMITS', y=600)
    # 5 · not just your neighbourhood or city
    whoosh(30.9)
    P.pics([('ng_realestate_01', 'YOUR NEIGHBORHOOD', 31.08), ('ng_realestate_08', 'YOUR CITY', 32.14)], 34.4)
    # 6 · catalog, online presence, handmade + customized
    whoosh(33.7)
    P.tiles(33.7, 36.5, [('x037', None, 34.22), ('x059', None, 34.45), ('p062', None, 34.68), ('p061', None, 34.9)],
            layout='quad', title='PRODUCT CATALOG', title_t=34.22)
    P.clipcard(35.9, 39.9, 'c11', 0, label='ONLINE PRESENCE', label_t=36.04)
    P.pics([('p012', 'HANDMADE', 39.48), ('x064', 'CUSTOMIZED', 40.28)], 42.2)
    # 7 · where to show it (names only, no logos)
    whoosh(41.8)
    P.tiles(41.8, 49.3, [('p015', 'INSTAGRAM', 42.40), ('p027', 'PINTEREST', 43.42), ('x045', 'TIKTOK', 44.26), ('p011', 'WEBSITE', 45.68)])
    # 8 · who to partner with
    whoosh(48.9)
    P.clipcard(48.9, 52.1, 'b_flowershop_01', 0, label='GIFT SHOPS', label_t=50.58)
    P.pics([('x054', 'INTERIOR DECORATORS', 51.64), ('ng_corporate_09', 'BUSINESSES', 53.20)], 57.3)
    # 9 · what international sales need
    whoosh(56.8)
    P.pics([('x006', 'INTERNATIONAL SALES', 56.98)], 59.0)
    P.clipcard(58.6, 60.4, 'b_countingmoney_01', 0, label='PRICING', label_t=58.74, i=1)
    P.pics([('p052', 'SHIPPING', 59.80)], 61.5)
    P.clipcard(61.0, 62.7, 'c16', 0, label='PRODUCT QUALITY', label_t=61.16)
    P.pics([('p040', 'RELIABLE FULFILLMENT', 62.20), ('x056', 'A WIDER MARKET', 64.92)], 67.3)
    # 10 · it pays better
    whoosh(66.9)
    P.fullclip(66.9, 69.0, 'c04', 0)
    P.tag(66.9, 68.9, 'IT PAYS BETTER', t_on=67.12, y=320, sub='AND IT PAYS MORE', sub_t=67.78)
    hit(67.12)
    # 11 · what Resin Mastery Academy teaches
    whoosh(68.6)
    P.clipcard(68.6, 74.1, 'c24', 0, label='RESIN MASTERY ACADEMY', label_t=69.48)
    P.pics([('p041', 'JEWELRY', 73.72), ('p047', 'CUSTOMIZED CRAFTS', 75.02), ('x041', 'LARGER DECORATIVE PIECES', 76.24)], 78.3)
    P.fullclip(77.9, 82.4, 'c05', 0)
    T2.chips_over(77.9, 82.2, [('BUSINESS', 78.70), ('MARKETING', 79.58), ('HOW TO GET CLIENTS', 80.72)], L.zn(4), y0=360, step=150)
    # 12 · your market doesn't stop at your street
    whoosh(81.8)
    P.pics([('p005', 'BEYOND YOUR STREET', 81.94)], 84.8)
    # 13 · call to action
    whoosh(84.5)
    P.fullpic(84.5, DUR, 'x039')
    T2.cta2(84.64, VO_END + 0.5, 'CLICK LEARN MORE BELOW')
    return EMPH, SKIP
