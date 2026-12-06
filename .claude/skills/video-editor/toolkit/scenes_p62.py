"""P62 'ledger' (picture-first): ₦1M every week. Photos swipe up like a feed over the user's clips."""
import mtlib as L
import themes2 as T2
import pics as P
from pics import whoosh, hit

EMPH = {'1', 'million', 'naira', 'week', 'mirror', 'clock', 'lamp', 'trays', 'numbers', '200,000', '5', 'weekly',
        'individual', 'repeated', 'bulk', 'costs', 'price', 'quality', 'offers', 'instagram', 'tiktok', 'whatsapp',
        'referrals', 'website', 'rema', 'several', 'link', 'below'}
SKIP = []


def build(VO_END):
    DUR = VO_END + 1.0
    P.reel([(0, 'c21', 0), (14.0, 'c26', 0), (28.0, 'c18', 0), (42.0, 'c03', 0), (56.0, 'c17', 0),
            (70.0, 'c22', 0), (84.0, 'c09', 0)], DUR)
    # 1 · an extra ₦1M every week
    P.fullclip(0.0, 4.7, 'b_countingmoney_01', 0, kind=None)
    P.tag(0.0, 4.5, '₦1,000,000', t_on=1.88, y=300, sub='EVERY WEEK', sub_t=2.56)
    hit(1.88)
    # 2 · a product-based business
    whoosh(4.3)
    P.phone(4.3, 11.6, ['p008', 'p013', 'p016', 'p021', 'p026', 'p032', 'x003', 'p044'], title='RESIN BUSINESS', t_scroll=6.0)
    # 3 · what you sell
    whoosh(11.2)
    P.pics([('x059', 'RESIN MIRRORS', 12.38), ('x061', 'WALL CLOCKS', 13.40), ('p006', 'RESIN LAMPS', 14.38),
            ('p003', 'TRAYS', 15.56), ('x053', 'DECORATIVE PRODUCTS', 16.66)], 18.9)
    # 4 · not one customer, not one product
    whoosh(18.4)
    P.clipcard(18.4, 22.9, 'c23', 1, label='NOT JUST ONE CUSTOMER', label_t=19.42)
    # 5 · each product, its buyer
    whoosh(22.4)
    P.pics([('p012', 'MIRRORS FOR HOME OWNERS', 22.98), ('x047', 'WALL CLOCKS AS GIFTS', 24.70),
            ('p062', 'LAMPS FOR DECORATORS', 26.32), ('p061', 'TRAYS FOR GIFT SHOPS', 28.34)], 31.2)
    # 6 · the numbers (the one chart in this video)
    whoosh(30.7)
    T2.barchart(30.7, 40.4,
                [('MON', 200000, 34.26), ('TUE', 200000, 36.50), ('WED', 200000, 36.70), ('THU', 200000, 37.00), ('FRI', 200000, 37.24)],
                dict(pre='₦', v=1000000, label='WEEKLY SALES', t=37.94, d=0.8), title='THE NUMBERS', title_t=31.70)
    # 7 · how you get there
    whoosh(39.9)
    P.clipcard(39.9, 45.6, 'c06', 0, label='YOU CAN WORK TOWARDS IT', label_t=43.12)
    P.pics([('p042', 'INDIVIDUAL ORDERS', 45.22), ('p058', 'REPEAT CUSTOMERS', 46.62), ('p034', 'BULK PURCHASE', 48.56)], 50.0)
    # 8 · what you need besides making
    whoosh(49.6)
    P.clipcard(49.6, 54.0, 'c14', 2, label='BEAUTIFUL PRODUCTS', label_t=52.12)
    P.clipcard(53.7, 56.1, 'b_documentsfilesdesk_01', 0, label='UNDERSTAND YOUR COSTS', label_t=54.44, i=1)
    P.pics([('p015', 'PRICE YOUR PRODUCTS', 55.80)], 57.9)
    P.clipcard(57.5, 59.8, 'c16', 0, label='QUALITY PICTURES', label_t=57.70)
    P.pics([('p052', 'ATTRACTIVE OFFERS', 59.42), ('ng_corporate_03', 'REACH CUSTOMERS', 62.10), ('p059', 'MORE ORDERS', 65.66)], 67.7)
    # 9 · where to promote (names only, no logos)
    whoosh(67.3)
    P.tiles(67.3, 72.3, [('p027', 'INSTAGRAM', 67.86), ('x043', 'TIKTOK', 68.72), ('x042', 'WHATSAPP', 69.30), ('p041', 'REFERRALS', 70.44)])
    P.pics([('x045', 'WEBSITE', 72.04)], 73.2)
    P.clipcard(72.7, 75.6, 'c12', 0, label='PAID ADVERTISING', label_t=72.76, i=1)
    # 10 · Rema teaches making + the business
    whoosh(75.1)
    P.fullclip(75.1, 79.3, 'c24', 0, label='AT REMA WE TEACH YOU', label_t=75.52)
    P.clipcard(78.9, 82.9, 'c13', 1, label='THE BUSINESS BEHIND IT', label_t=80.48)
    # 11 · several products, different customers
    whoosh(82.4)
    P.tiles(82.4, 85.1, [('x037', None, 83.08), ('x063', None, 83.3), ('p049', None, 83.5), ('p036', None, 83.7)],
            layout='quad', title='SEVERAL PRODUCTS', title_t=83.08)
    P.pics([('ng_wedding_19', 'DIFFERENT CUSTOMERS', 84.76), ('x007', 'DIFFERENT ASPECTS', 89.00)], 92.4)
    # 12 · call to action
    whoosh(91.9)
    P.fullpic(91.9, DUR, 'p064')
    T2.cta2(93.68, VO_END + 0.5, 'CLICK THE LINK BELOW')
    return EMPH, SKIP
