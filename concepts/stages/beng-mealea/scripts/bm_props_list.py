"""Every prop by the name the game knows it by: how it is drawn, in which zone's light, and how deep
its contact shadow is. A thing that stands in two zones is in here twice."""
import bm_props_chips as chips
import bm_props_flowers as flowers
import bm_props_lamps as lamps
import bm_props_posts as posts
import bm_props_puddles as puddles
import bm_props_roof as roof
import bm_props_small as small
import bm_props_tarps as tarps
from bm_props_tables import FALLING, FLAMED, GROUND, HIDING, MOSSY, PLAYING, STANDING
from bm_props_worn import swapped

STANDS, FLAT = 2, 0
# lamps that hang or are let into a wall
HUNG = ('lamp-hang', 'lamp-shelf')
# in the court every other carved stone is of the odd sort, so they stand off the ground and each other
ODD_IN_COURT = ('pedestal', 'finial-fallen', 'stone-lotus', 'stone-lotus-broken', 'stones-1')


def of_the_court(name, draw):
    return (lambda: swapped(draw())) if name in ODD_IN_COURT else draw


def by_zone(table):
    return {f'{zone}-{name}': (of_the_court(name, draw) if zone == 'heap' else draw, zone)
            for name, (draw, zones) in table.items() for zone in zones.split()}


def in_the_court(table):
    """The loose stones of the Passages once more, for the ones the Ap lifts."""
    kinds = ('stone-loose', 'stone-corbel', 'stone-lotus')

    return {f'heap-{name}{state}': (of_the_court(name + state, table[name + state][0]), 'heap') for name in kinds for state in ('', '-broken')}


def frames(name, drawings, zone, depth):
    return {f'{name}-{i}': (drawing, zone, depth) for i, drawing in enumerate(drawings)}


def lamp_frames():
    """Each lamp lit; dark; and low, as it burns while her light is near."""
    out = {}
    for name, (draw, zones, spots) in FLAMED.items():
        depth = FLAT if name in HUNG else STANDS
        for zone in zones.split():
            out |= frames(f'{zone}-{name}', lamps.lit(draw(), spots), zone, depth)
            out[f'{zone}-{name}-dark'] = (draw(), zone, depth)
            if zone in ('pass', 'heap'):
                out |= frames(f'{zone}-{name}-low', lamps.lit(draw(), spots, flames=lamps.LOW, ink='her_light'), zone, depth)

    return out


def moving():
    out = lamp_frames()
    for name, draw, zones in PLAYING:
        for zone in zones.split():
            out |= frames(f'{zone}-{name}', draw(), zone, STANDS)

    for wide, zones in ((28, 'moat field pass heap'), (42, 'field pass')):
        for zone in zones.split():
            out |= frames(f'{zone}-puddle-{wide}', puddles.puddle(wide, zone), zone, FLAT)

    return out


def still(table, depth):
    return {name: (draw(), zone, depth) for name, (draw, zone) in table.items()}


def everything():
    """name: (drawing, zone, depth of its contact shadow)."""
    out = still({f'hide-{name}': made for name, made in HIDING.items()}, STANDS) | still(by_zone(STANDING), STANDS)
    out |= {name: (small.grown(name), name.split('-')[0], STANDS) for name in small.GROWN}
    out |= {name: (draw(), name.split('-')[0], STANDS) for name, draw in GROUND.items()}
    out |= {name: (draw(), name.split('-')[0], FLAT) for name, draw in MOSSY.items()}
    out |= {f'{zone}-chips-{kind}': (chips.chips(zone, kind), zone, STANDS) for zone, kind in chips.SCATTERS}
    out |= still(FALLING | in_the_court(FALLING), FLAT)
    out |= frames('roof-weak', roof.roof_weak(), 'roof', FLAT) | frames('roof-break', roof.roof_break(), 'roof', FLAT)
    out |= {f'{zone}-garland': (flowers.garland_hung(), zone, FLAT) for zone in ('moat', 'field', 'pass')}
    for name, post in (('span-post', posts.braced_post), ('span-post-lean', posts.leaning_post), ('span-post-bare', posts.bare_post)):
        out |= {f'{zone}-{name}': (post(48), zone, FLAT) for zone in ('moat', 'field', 'roof')}

    for name, shapes in (('flame', lamps.FLAMES), ('wick', lamps.WICKS)):
        out |= frames(name, [lamps.flame(rows) for rows in shapes], 'pass', FLAT)

    out |= frames('tarp-off', tarps.tarp_flying(), 'roof', FLAT)

    return out | moving()
