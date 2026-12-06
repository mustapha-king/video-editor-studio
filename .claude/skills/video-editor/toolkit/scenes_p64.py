"""P64 'site' (picture-first): resin for ₦90M commercial projects. Every product/place named gets its picture on the word."""
import mtlib as L
import themes2 as T2
import pics as P
from pics import whoosh, hit

EMPH = {'90', 'million', 'naira', 'floors', 'walls', 'ceilings', 'countertops', 'tables', 'furniture', 'commercial',
        'revenue', 'chairs', 'portfolio', 'resin', 'mastery', 'academy', 'learn', 'more'}
SKIP = []


def build(VO_END):
    DUR = VO_END + 1.0
    P.reel([(0, 'c21', 0), (12.5, 'c09', 0), (24.5, 'c27', 0), (33.0, 'c06', 0), (43.5, 'c26', 0),
            (58.0, 'c22', 0), (72.0, 'c18', 0), (86.0, 'c14', 0)], DUR)
    # 1 · hook: a resin floor, then ₦90M
    P.strips(0.0, 4.1, 'x004', n=5)
    P.fullclip(4.0, 9.1, 'c17', 0)
    P.tag(4.0, 7.0, '₦90,000,000', t_on=5.30, y=300, sub='PROJECTS', sub_t=6.0)
    hit(5.30)
    # 2 · not small key holders
    whoosh(8.8)
    P.pics([('p030', 'SMALL KEY HOLDERS', 8.92), ('p029', 'ONE AFTER THE OTHER', 10.28)], 13.9)
    P.stamp(9.6, 12.5, 'NOT THIS', y=640)
    # 3 · who has big projects
    whoosh(13.3)
    P.pics([('ng_realestate_06', 'PROPERTY DEVELOPERS', 13.42), ('ng_realestate_09', 'LUXURY APARTMENTS', 14.78),
            ('st_hotel_7', 'HOTELS', 16.34), ('ng_realestate_10', 'OFFICES', 17.20),
            ('ng_realestate_07', 'COMMERCIAL BUILDINGS', 18.30)], 22.6)
    # 4 · what those projects need
    whoosh(22.0)
    P.pics([('x001', 'FLOORS', 22.10), ('x046', 'DECORATIVE WALLS', 23.22), ('p018', 'POP CEILINGS', 24.62),
            ('p021', 'COUNTERTOPS', 25.72), ('p066', 'TABLES', 26.54), ('p019', 'CUSTOMIZED FURNITURE', 27.76)], 29.2)
    # 5 · installations
    whoosh(28.6)
    P.clipcard(28.6, 33.6, 'c03', 2, label='INSTALLATIONS', label_t=31.96)
    # 6 · 3 x ₦30M = ₦90M
    whoosh(33.2)
    P.tiles(33.2, 42.6, [('x040', '₦30M', 34.04), ('x055', '₦30M', 35.56), ('x053', '₦30M', 36.34)], layout='trio')
    P.tag(36.7, 42.4, '= ₦90,000,000', t_on=37.20, y=1640, size=92, sub='TOTAL PROJECT REVENUE', sub_t=38.44)
    hit(37.20)
    # 7 · value depends on size, materials, labor, contract
    whoosh(42.2)
    P.pics([('st_house_5', 'SIZE OF THE PROJECT', 42.34), ('st_house_1', 'MATERIALS', 44.44), ('st_floor_1', 'LABOR', 45.14)], 46.9)
    P.clipcard(46.2, 49.9, 'b_documentsfilesdesk_02', 1, label='WHAT YOU CONTRACTED', label_t=46.32, i=1)
    # 8 · the opportunity: what you can learn to make
    whoosh(49.3)
    P.clipcard(49.3, 53.6, 'c01', 1, label='THE OPPORTUNITY', label_t=50.47)
    P.pics([('p063', 'RESIN FLOORS', 53.21), ('x062', 'RESIN WALLS', 54.23), ('p067', 'TABLES', 55.41), ('p023', 'CHAIRS', 56.41),
            ('p024', 'COUNTERTOPS', 57.41), ('x044', 'DECORATIVE INSTALLATIONS', 58.55)], 62.1)
    # 9 · who to build relationships with
    whoosh(61.5)
    P.pics([('st_ceiling_5', 'INTERIOR DESIGNERS', 61.67), ('st_house_4', 'ARCHITECTS', 62.95), ('st_house_6', 'CONTRACTORS', 63.95),
            ('ng_realestate_02', 'PROPERTY DEVELOPERS', 65.07)], 68.8)
    # 10 · portfolio, companies, referrals, adverts
    whoosh(68.3)
    P.phone(68.3, 71.7, ['x041', 'x045', 'x047', 'p011', 'x061', 'p065', 'x059', 'p026'], title='PORTFOLIO', t_scroll=68.9)
    P.pics([('ng_corporate_08', 'APPROACH COMPANIES', 71.31), ('ng_corporate_03', 'REFERRAL PARTNERSHIPS', 73.61)], 75.9)
    P.clipcard(75.2, 77.4, 'c13', 1, label='TARGETED ADVERTS', label_t=75.35, i=1)
    # 11 · Resin Mastery Academy + what else is taught
    whoosh(76.9)
    P.fullclip(76.9, 81.3, 'c24', 0, label='RESIN MASTERY ACADEMY', label_t=76.99)
    P.fullclip(80.9, 87.8, 'c12', 0)
    T2.chips_over(80.9, 87.6, [('COSTING', 81.01), ('PRICING', 82.47), ('MARKETING', 83.53), ('BUSINESS DEVELOPMENT', 84.79)], L.zn(4), y0=300, step=150)
    # 12 · not limited to small products
    whoosh(87.3)
    P.pics([('p033', 'SMALL PRODUCTS', 87.40), ('p064', 'THE COMMERCIAL SIDE', 90.41)], 93.0)
    P.stamp(87.9, 90.2, 'NOT LIMITED', y=620, size=86)
    # 13 · call to action
    whoosh(92.5)
    P.fullpic(92.5, DUR, 'x065')
    T2.cta2(92.65, VO_END + 0.5, 'CLICK LEARN MORE BELOW')
    return EMPH, SKIP
