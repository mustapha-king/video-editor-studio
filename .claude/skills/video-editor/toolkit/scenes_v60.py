"""V60 'atlas' — selling resin products from Nigeria to the UK, US, Canada (90 s)."""
from mtlib import *
import mtlib as L
import themes2 as T2

EMPH = {'nigeria', 'uk', 'us', 'canada', 'world', 'gifts', 'jewelry', 'mirrors', 'online', 'brand', 'beyond', 'catalog',
        'instagram', 'pinterest', 'tiktok', 'website', 'international', 'wider', 'market', 'resin', 'mastery', 'academy',
        'clients', 'street', 'learn', 'more', 'below', 'rema', 'neighborhood', 'city'}
SKIP = []


def top(): return L.Z[0] + 3


def build(VO_END):
    t = T
    # 1 · sitting in Nigeria: the Nigeria-shaped resin piece as a postcard
    T2.postcard(0.0, t('receiving') - 0.35, 'x057', label='NIGERIA', kind=None)
    # 2 · orders from the UK, US, Canada: routes fly out of Nigeria
    whoosh(t('receiving') - 0.35)
    T2.route_map(t('receiving') - 0.35, t('I') - 0.1, ('NIGERIA', (560, 1110)),
                 [('UK', t('UK'), (600, 470)), ('US', t('US'), (210, 760)), ('CANADA', t('Canada'), (250, 420))],
                 title='THE WORLD', title_t=t('world'))
    # 3 · the products
    whoosh(t('I') - 0.1)
    grid(t('I') - 0.1, t('These', 19) - 0.1,
         [('x012', 'CUSTOMIZED GIFTS', t('gifts')), ('p041', 'RESIN JEWELRY', t('jewelry')), ('p043', 'DECORATIVE PIECES', t('decorative')),
          ('x010', 'NAME PLAQUES', t('plaques')), ('x031', 'MIRRORS', t('mirrors')), ('p049', 'HANDMADE', t('handmade'))],
         cols=3, top=330, cell=290, kind='circle')
    # 4 · showcase online, sell beyond your location: a phone catalog + a passport stamp
    whoosh(t('These', 19) - 0.1)
    T2.phone(t('These', 19) - 0.1, t('Well', 26) - 0.1, ['p007', 'p016', 'p027', 'x009', 'x003', 'x047'], title='ONLINE',
             t_scroll=t('brand'), kind='push')
    T2.stamp(t('beyond'), t('Well', 26) - 0.1, 'BEYOND', x=620, y=1060, rot=-14, sub='YOUR LOCATION')
    # 5 · don't limit it to your neighbourhood or city
    whoosh(t('Well', 26) - 0.1)
    strike_pair(t('Well', 26) - 0.1, t('Imagine') - 0.1, 'NEIGHBORHOOD|CITY', '', t("don't"), t('city'), t('city') + 0.2,
                y=600, wsize=150)
    # 6 · catalog, online presence, showcasing
    whoosh(t('Imagine') - 0.1)
    listcards(t('Imagine') - 0.1, t('You', 41) - 0.1,
              [('PRODUCT CATALOG', t('catalog')), ('ONLINE PRESENCE', t('presence')), ('SHOWCASE YOUR WORK', t('showcasing')),
               ('HANDMADE + CUSTOMIZED', t('handmade', 39))], y0=420, step=150, title='IMAGINE', title_t=t('Imagine'))
    # 7 · the platforms (names only, no logos)
    whoosh(t('You', 41) - 0.1)
    flow(t('You', 41) - 0.1, t('You', 48) - 0.1,
         [('INSTAGRAM', t('Instagram')), ('PINTEREST', t('Pinterest')), ('TIKTOK', t('TikTok')), ('YOUR OWN WEBSITE', t('website'))],
         y0=330, step=200)
    # 8 · gift shops, interior decorators, businesses over the flower-shop footage
    whoosh(t('You', 48) - 0.1)
    full(t('You', 48) - 0.1, t('Of', 55) - 0.1, 'b_flowershop_01', 0.0, kind='circle')
    T2.chips_over(t('You', 48) - 0.1, t('Of', 55) - 0.1,
                  [('GIFT SHOPS', t('gift')), ('INTERIOR DECORATORS', t('interior')), ('BUSINESSES', t('businesses'))], top(), y0=380, step=130)
    # 9 · what international sales need
    whoosh(t('Of', 55) - 0.1)
    listcards(t('Of', 55) - 0.1, t('but', 63) - 0.1,
              [('PROPER PRICING', t('pricing')), ('SHIPPING ARRANGEMENTS', t('shipping')), ('PRODUCT QUALITY', t('quality')),
               ('RELIABLE FULFILLMENT', t('reliable'))], y0=420, step=150, title='INTERNATIONAL SALES', title_t=t('international'))
    # 10 · a wider market: night city footage
    whoosh(t('but', 63) - 0.1)
    full(t('but', 63) - 0.1, t('And', 68) - 0.1, 'b_manhattannight_01', 0.5, kind='circle')
    bigword(t('wider'), t('It', 66.5) - 0.05, 'A WIDER|MARKET', top(), y=560, size=150)
    bigword(t('It', 66.5), t('And', 68) - 0.1, 'IT PAYS|MORE', top(), y=560, size=170)
    # 11 · Resin Mastery Academy
    whoosh(t('And', 68) - 0.1)
    T2.postcard(t('And', 68) - 0.1, t('from', 72.5) - 0.1, 'p005', label='RESIN MASTERY ACADEMY', tilt=3, kind='corner', postmark=False)
    # 12 · jewelry, crafts, larger decorative pieces
    whoosh(t('from', 72.5) - 0.1)
    grid(t('from', 72.5) - 0.1, t('alongside') - 0.1,
         [('p033', 'JEWELRY', t('jewelry', 73)), ('x026', 'CUSTOMIZED CRAFTS', t('customized', 74)), ('x042', 'DECORATIVE PIECES', t('decorative', 76))],
         cols=3, top=520, cell=300, kind='circle')
    # 13 · business + marketing training
    whoosh(t('alongside') - 0.1)
    flow(t('alongside') - 0.1, t('Your', 81.5) - 0.1,
         [('BUSINESS', t('business', 78)), ('MARKETING', t('marketing')), ('GET CLIENTS', t('get', 80))], y0=420, step=210)
    # 14 · the line to remember, typed
    whoosh(t('Your', 81.5) - 0.1)
    T2.typewriter(t('Your', 81.5) - 0.1, t('Click') - 0.05, "YOUR MARKET DOESN'T|STOP WHERE YOUR|STREET ENDS", y=620, size=96,
                  t_start=t('Your', 81.5), cps=26)
    # 15 · the call to action
    whoosh(t('Click') - 0.05)
    photo_full(t('Click') - 0.05, VO_END + 0.3, 'x065', kind='circle')
    T2.cta2(t('Click'), VO_END + 0.3, 'CLICK LEARN MORE BELOW')
    return EMPH, SKIP
