"""The second set of breakables, the camps' own: palm-sugar pots, a crate of water jugs in straw, a
basket of fruit, a bundle of canes. And both sheets laid out."""
import numpy as np

from bm_props_bits import beam, shards, straw, torn
from bm_props_breaks import (
    FRAME, camp_crate, camp_crate_broken, framed, rack_broken, rack_frame, rice_sacks, rice_sacks_broken, water_jar, water_jar_broken,
)
from bm_props_breaks_sugar import sugar_pots, sugar_pots_broken
from bm_props_matter import blank, drawn, lay, put
from bm_props_parts import crate, girt, knot
from bm_props_wood import bamboo, upright

# three clay jugs as they were packed: upright with its spout to the right, fallen over to the left, and one whose
# dark mouth looks at us
JUGS = (
    ('..kkkkk....', '..kooook...', '...khmk.kk.', '..khhmmkomk', '.khhmmmmmk.', '.khhmmmmdk.', '.khmmmmddk.', '..kmmmddk..', '...kkkkk...'),
    ('...kkkkk...', '..khhhhmk..', 'kkkhhmmmmk.', 'kookhmmmmdk', 'kookmmmmmdk', 'kkkkmmmmddk', '...kmmmddk.', '....kkkkk..'),
    ('..kkkkkk..', '.khhhhmmk.', 'khhkkkkmdk', 'khkoooookk', 'khkoooookk', 'kmmkkkkmdk', '.kmmmmddk.', '..kkkkkk..'),
)
CLAY_INKS = dict(k=('clay', 0), h=('clay', 0.9), m=('clay', 0.62), d=('clay', 0.38), o=('clay', 0.16))
MANGO = ('.kkk.', 'khhmk', 'khmdk', '.kkk.')


def jug_crate():
    """Water jugs on their way in, bedded in straw to their shoulders, no two the same way up."""
    out = blank(30, 26)
    for x, y, jug in ((1, 3, 1), (11, 0, 0), (20, 3, 2)):
        lay(out, drawn(JUGS[jug], CLAY_INKS), x - (jug == 2), y)

    lay(out, crate(30, 18, 12), 0, 8)
    straw(out, (1, 9), 28, 5, tall=3)
    for x in (2, 10, 19, 26):
        straw(out, (x, 8), 3, x, tall=4)

    return out


def jug_crate_broken():
    out = blank(*FRAME)
    lay(out, torn(crate(30, 18, 12), 7, 3, 7, 3), 9, 12)
    beam(out, (3, 28), (17, 18), 4.4, 'new_timber', 3)
    straw(out, (8, 29), 34, 9, tall=5)
    lay(out, drawn(JUGS[1], CLAY_INKS), 19, 21)

    return shards(out, ((2, 0), (0, 40), (3, 33)), 29)


def woven(width, height, seed):
    """A basket's weave: strands over and under, its foot narrower than its rim."""
    y, x = np.mgrid[0:height, 0:width]
    inset = (y / height * 3).round()
    light = 0.56 - (x / width - 0.5) * 0.36 + np.where((x // 3 + y // 2) % 2 == 0, 0.13, -0.15) - y / height * 0.1
    light[:2] = 0.9
    light[2] = 0.2
    inside = (x >= inset) & (x < width - inset)
    out = put(blank(width, height), np.where(inside, np.clip(light, 0.14, 1), np.nan), 'rope')
    ring = np.isnan(np.pad(out.light, 1, constant_values=np.nan))
    out.light[inside & (ring[1:-1, :-2] | ring[1:-1, 2:] | (y == height - 1))] = 0.0

    return out


def fruit(out, places, inks=('marigold', 'bamboo')):
    for i, (x, y) in enumerate(places):
        ink = inks[i % len(inks)]
        lay(out, drawn(MANGO, dict(k=(ink, 0), h=(ink, 0.92), m=(ink, 0.64), d=(ink, 0.4))), x, y)

    return out


def fruit_basket():
    out = blank(30, 24)
    fruit(out, ((4, 4), (9, 2), (14, 1), (19, 3), (22, 5), (7, 5), (12, 5), (17, 5)))

    return lay(out, woven(30, 16, 3), 0, 8)


def fruit_basket_broken():
    """Burst and flat, its fruit rolled away."""
    out = blank(*FRAME)
    lay(out, torn(woven(30, 16, 3), 6, 5, 5, 3), 8, 14)

    return fruit(out, ((1, 26), (6, 25), (36, 26), (42, 26), (31, 24), (18, 22), (24, 25)))


def cane_bundle():
    """Green canes on their ends, tied twice."""
    out = blank(20, 30)
    for i, (x, top) in enumerate(((2, 3), (14, 2), (6, 0), (10, 1), (0, 6), (15, 7), (4, 4), (8, 3), (12, 5))):
        put(out, upright(bamboo, 5, 30 - top, 20 + i, base=0.48 + 0.05 * (i % 4)), 'bamboo', x, top)
        out.light[top + 1, x + 1:x + 4] = 0.95

    for y in (9, 21):
        girt(out, y, 0, 20, thick=3)

    knot(out, 8, 8)

    return out


def cane_bundle_broken():
    out = blank(*FRAME)
    for i, (start, end) in enumerate((((3, 27), (44, 27)), ((1, 24), (39, 22)), ((10, 20), (46, 25)), ((5, 29), (30, 18)))):
        beam(out, start, end, 4, 'bamboo', 5 + i, base=0.5 + 0.05 * i)

    girt(out, 20, 20, 25, thick=3)

    return out


CAMP = ((water_jar, water_jar_broken), (camp_crate, camp_crate_broken), (rack_frame, rack_broken), (rice_sacks, rice_sacks_broken))
STORES = ((sugar_pots, sugar_pots_broken), (jug_crate, jug_crate_broken), (fruit_basket, fruit_basket_broken),
          (cane_bundle, cane_bundle_broken))


def in_a_row(frames):
    out = blank(sum(frame.width for frame in frames), frames[0].height)
    x = 0
    for frame in frames:
        lay(out, frame, x, 0)
        x += frame.width

    return out


def breakables(pairs):
    frames = []
    for whole, broken in pairs:
        thing = whole()
        frames += [framed((thing, -(thing.width // 2))), broken()]

    return in_a_row(frames)


def camp_sheet():
    return breakables(CAMP)


def stores_sheet():
    return breakables(STORES)
