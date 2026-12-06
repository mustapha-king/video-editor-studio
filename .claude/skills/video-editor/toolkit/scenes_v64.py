"""V64 'site' — commercial resin projects worth 90 million Naira (96.6 s)."""
from mtlib import *
import mtlib as L
import themes2 as T2

EMPH = {'projects', 'floors', 'walls', 'pop', 'ceilings', 'countertops', 'tables', 'furniture', 'installations', 'revenue', 'opportunity',
        'architects', 'contractors', 'portfolio', 'resin', 'mastery', 'academy', 'commercial', 'learn', 'more'}
SKIP = []


def top(): return L.Z[0] + 3


def build(VO_END):
    t = T
    # 1 · projects worth 90 million
    T2.strips(0.0, t('worth') - 0.1, 'st_house_9', n=4, label='PROJECTS', label_t=t('projects'))
    stat(t('worth') - 0.1, t('and') - 0.1, [dict(pre='₦', v=90000000, label='PROJECTS', t=t('90'), d=1.0, size=150, y=640, lt=t('projects'), lsize=60)])
    # 2 · not small key holders one after the other
    whoosh(t('and') - 0.1)
    strike_pair(t('and') - 0.1, t('Just') - 0.1, 'SMALL KEY|HOLDERS', '', t('small'), t('one'), t('one') + 0.2, y=600, wsize=150)
    # 3 · who has the big projects
    whoosh(t('Just') - 0.1)
    T2.strips(t('Just') - 0.1, t('all') - 0.1, 'ng_realestate_01', n=4, label='PROPERTY DEVELOPERS', label_t=t('property'))
    grid(t('all') - 0.1, t('These', 19.5) - 0.1,
         [('ng_realestate_10', 'LUXURY APARTMENTS', t('luxury')), ('ng_hotel_02', 'HOTELS', t('hotels')),
          ('ng_realestate_07', 'OFFICES', t('offices')), ('ng_realestate_06', 'COMMERCIAL BUILDINGS', t('commercial'))],
         cols=2, top=330, cell=360, kind='circle')
    # 4 · what they need: a plan draws itself, then fills with a real resin wall
    whoosh(t('These', 19.5) - 0.1)
    T2.blueprint(t('These', 19.5) - 0.1, t('Now') - 0.1, 'x002', t('floors'),
                 [('FLOORS', t('floors')), ('WALLS', t('walls')), ('POP CEILINGS', t('pop')), ('COUNTERTOPS', t('countertops')),
                  ('TABLES', t('tables')), ('FURNITURE', t('furniture'))])
    # 5 · handle these installations
    whoosh(t('Now') - 0.1)
    photo_full(t('Now') - 0.1, t("Let's") - 0.1, 'st_house_1', kind='circle')
    bigword(t('installations'), t("Let's") - 0.1, 'INSTALLATIONS', top(), y=640, size=130)
    # 6 · 3 projects x 30 million = 90 million: towers rise
    whoosh(t("Let's") - 0.1)
    T2.towers(t("Let's") - 0.1, t('And', 39.5) - 0.1, [('₦30M', t('commercial', 33.5)), ('₦30M', t('30')), ('₦30M', t('each'))],
              dict(pre='₦', v=90000000, label='TOTAL PROJECT REVENUE', t=t('90', 37), d=0.9))
    # 7 · what decides the real value
    whoosh(t('And', 39.5) - 0.1)
    listcards(t('And', 39.5) - 0.1, t('But') - 0.1,
              [('SIZE OF THE PROJECT', t('size')), ('MATERIALS', t('Materials')), ('LABOR', t('labor')), ('WHAT YOU CONTRACT TO DELIVER', t('contracted'))],
              y0=420, step=150, title='THE ACTUAL VALUE', title_t=t('actual'))
    # 8 · here is the opportunity
    whoosh(t('But') - 0.1)
    T2.strips(t('But') - 0.1, t('You', 51.5) - 0.1, 'st_floor_2', n=5)
    bigword(t('opportunity'), t('You', 51.5) - 0.1, 'THE|OPPORTUNITY', top(), y=640, size=140)
    # 9 · what you can learn to create
    whoosh(t('You', 51.5) - 0.1)
    grid(t('You', 51.5) - 0.1, t('Then') - 0.1,
         [('x001', 'RESIN FLOORS', t('floors', 53)), ('x044', 'RESIN WALL', t('wall')), ('p026', 'TABLES', t('tables', 55)),
          ('x035', 'CHAIRS', t('chairs')), ('p024', 'COUNTERTOPS', t('countertops', 57)), ('st_ceiling_8', 'DECORATIVE INSTALLATIONS', t('decorative', 58))],
         cols=3, top=330, cell=290, kind='circle')
    # 10 · build relationships
    whoosh(t('Then') - 0.1)
    listcards(t('Then') - 0.1, t('You', 68) - 0.1,
              [('INTERIOR DESIGNERS', t('interior')), ('ARCHITECTS', t('architects')), ('CONTRACTORS', t('contractors')),
               ('PROPERTY DEVELOPERS', t('property', 65))], y0=420, step=150,
              thumbs={0: 'st_ceiling_0', 1: 'st_house_4', 2: 'st_house_5', 3: 'ng_realestate_09'})
    # 11 · how to get the work
    whoosh(t('You', 68) - 0.1)
    flow(t('You', 68) - 0.1, t('At', 76) - 0.1,
         [('PROFESSIONAL PORTFOLIO', t('portfolio')), ('APPROACH COMPANIES', t('approach')), ('REFERRAL PARTNERSHIPS', t('referral')),
          ('TARGETED ADVERTS', t('targeted'))], y0=330, step=200)
    # 12 · the academy + what it teaches
    whoosh(t('At', 76) - 0.1)
    T2.strips(t('At', 76) - 0.1, t('costing') - 0.1, 'st_house_8', n=4, label='RESIN MASTERY ACADEMY', label_t=t('Resin', 76))
    photo_full(t('costing') - 0.1, t('Know') - 0.1, 'st_house_6', kind='circle')
    T2.chips_over(t('costing') - 0.1, t('Know') - 0.1,
                  [('COSTING', t('costing')), ('PRICING', t('pricing')), ('MARKETING', t('marketing')), ('BUSINESS DEVELOPMENT', t('business', 84))],
                  top(), y0=380, step=130)
    # 13 · small products -> the commercial side
    whoosh(t('Know') - 0.1)
    strike_pair(t('Know') - 0.1, t('Click') - 0.1, 'SMALL|PRODUCTS', 'THE COMMERCIAL|SIDE', t('small', 86), t('explore'), t('commercial', 90),
                y=430, wsize=150, rsize=130, rgap=340)
    # 14 · the call to action
    whoosh(t('Click') - 0.1)
    photo_full(t('Click') - 0.1, VO_END + 0.3, 'ng_realestate_02', kind='circle')
    T2.cta2(t('Click'), VO_END + 0.3, 'CLICK LEARN MORE BELOW')
    return EMPH, SKIP
