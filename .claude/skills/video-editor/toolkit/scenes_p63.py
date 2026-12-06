"""P63 'navy' (picture-first): ₦10M in bulk orders. Gold-framed photos drop onto a stack over the user's clips."""
import mtlib as L
import themes2 as T2
import pics as P
from pics import whoosh, hit

EMPH = {'10', 'million', 'naira', '30', 'days', 'lamp', 'trays', 'quantities', 'furniture', 'hotels', '20', 'bulk',
        '500,000', 'wholesale', 'corporate', 'package', 'cost', 'system', 'instagram', 'tiktok', 'whatsapp', 'adverts',
        'rema', 'sell', 'quantity', 'link'}
SKIP = []

GRID20 = ['p002', 'p004', 'p007', 'p008', 'p009', 'p010', 'p013', 'p014', 'p016', 'p017',
          'p020', 'p026', 'p027', 'p028', 'p030', 'p031', 'p033', 'p032', 'p043', 'p049']


def build(VO_END):
    DUR = VO_END + 1.0
    P.reel([(0, 'c26', 0), (14.0, 'c18', 0), (28.0, 'c03', 0), (42.0, 'c21', 0), (56.0, 'c17', 0),
            (70.0, 'c01', 0), (84.0, 'c09', 0)], DUR)
    # 1 · ₦10M in 30 days
    P.strips(0.0, 9.1, 'p034', n=5)
    P.tag(3.2, 6.2, '₦10,000,000', t_on=3.30, y=300, sub='IN 30 DAYS', sub_t=4.86)
    hit(3.30)
    # 2 · not 10,000 customers
    whoosh(8.7)
    P.pics([('st_party_0', '10,000 CUSTOMERS?', 8.80)], 14.0)
    P.stamp(11.42, 13.4, 'NO', y=640, size=150)
    # 3 · the products
    whoosh(13.5)
    P.pics([('p062', 'RESIN LAMPS', 13.64), ('p061', 'CUSTOMIZED TRAYS', 14.86), ('p059', 'DECORATIVE ACCESSORIES', 16.68), ('p001', 'PERSONALIZED HOME PRODUCTS', 17.94)], 20.6)
    # 4 · one item vs quantities
    whoosh(20.3)
    P.pics([('p042', 'ONE PERSON, ONE ITEM', 20.46), ('p056', 'SELL IN QUANTITIES', 22.80)], 25.9)
    # 5 · who buys in bulk
    whoosh(25.3)
    P.clipcard(25.3, 27.7, 'c06', 0, label='FURNITURE STORES', label_t=25.80)
    P.pics([('x054', 'INTERIOR DECORATORS', 27.24), ('ng_decor_05', 'EVENT PLANNERS', 28.80)], 30.5)
    P.clipcard(29.95, 31.6, 'b_flowershop_01', 0, label='GIFT SHOPS', label_t=30.08, i=1)
    P.pics([('st_hotel_8', 'HOTELS', 31.12), ('ng_corporate_08', 'CORPORATE ORGANIZATIONS', 31.68)], 34.5)
    # 6 · 20 bulk orders x ₦500,000 = ₦10M
    whoosh(34.1)
    P.tiles(34.1, 40.5, [(p, None, 34.42 + k * 0.07) for k, p in enumerate(GRID20)], layout='grid20',
            title='20 BULK ORDERS', title_t=34.90)
    P.tag(35.9, 38.5, '₦500,000 EACH', t_on=35.98, y=1640, size=86)
    P.tag(38.5, 40.4, '= ₦10,000,000', t_on=38.68, y=1640, size=92, sub='IN SALES', sub_t=39.6)
    hit(38.68)
    # 7 · small orders + wholesale + corporate
    whoosh(40.2)
    P.pics([('p051', 'SMALLER INDIVIDUAL ORDERS', 41.34), ('p057', 'WHOLESALE', 43.90), ('p036', 'CORPORATE ORDERS', 44.84)], 46.7)
    # 8 · the strategy
    whoosh(46.2)
    P.clipcard(46.2, 50.9, 'c07', 1, label='PRODUCTS PEOPLE WANT', label_t=47.40)
    P.pics([('p052', 'PACKAGED PROPERLY', 50.74)], 52.4)
    P.clipcard(52.0, 54.7, 'b_documentsfilesdesk_01', 0, label='PRODUCTION COST', label_t=52.82, i=1)
    P.clipcard(54.3, 57.4, 'c13', 2, label='A SYSTEM FOR ORDERS', label_t=54.76)
    # 9 · showcase + reach bulk buyers
    whoosh(56.9)
    P.tiles(56.9, 61.1, [('p011', 'INSTAGRAM', 58.38), ('x003', 'TIKTOK', 59.84)], layout='duo')
    P.phone(60.7, 62.9, ['p012', 'p044', 'p047', 'p035', 'p050', 'x061'], title='WHATSAPP CATALOG', t_scroll=61.2)
    P.pics([('ng_corporate_12', 'BULK BUYERS', 63.66)], 66.2)
    P.clipcard(65.6, 69.6, 'c12', 0, label='RUN ADVERTS', label_t=66.00, i=1)
    # 10 · what Rema teaches
    whoosh(69.2)
    P.fullclip(69.2, 73.6, 'c24', 0, label='AT REMA WE TEACH', label_t=69.80)
    P.pics([('p006', 'LAMPS', 73.36), ('p003', 'TRAYS', 74.56), ('x002', 'DECORATIVE PIECES', 75.50), ('x063', 'OTHER PRODUCTS', 77.12)], 78.9)
    P.fullclip(78.5, 82.2, 'c28', 0)
    T2.chips_over(78.5, 82.0, [('COSTING', 78.80), ('PRICING', 79.56), ('MARKETING', 80.64)], L.zn(4), y0=330, step=150)
    # 11 · make -> sell -> who -> quantity
    whoosh(81.7)
    P.clipcard(81.7, 85.8, 'c15', 0, label='WHAT YOU CAN MAKE?', label_t=82.82)
    P.pics([('p058', 'WHAT YOU CAN SELL', 85.42), ('ng_party_01', 'WHO YOU SELL TO', 87.14), ('p040', 'IN WHAT QUANTITY', 89.60)], 91.2)
    # 12 · call to action
    whoosh(90.8)
    P.fullpic(90.8, DUR, 'x037')
    T2.cta2(94.32, VO_END + 0.5, 'CLICK THE LINK BELOW')
    return EMPH, SKIP
