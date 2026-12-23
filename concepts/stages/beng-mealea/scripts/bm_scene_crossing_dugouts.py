"""The raiders' two dugouts as they lie beside the raft, as deep in the water as it is, so they go by this side of
all that stands in the moat: the hull of bm_sets_dugout.py with a wash-strake over it, and lashed along its foot
the bamboo that keeps it from rolling. One is of new honey-coloured wood; the other has gone silver.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bm_scene_crossing_dugouts.py
"""
import numpy as np

from bm_art import onto, palette_of, save
from bm_kit_matter import noise
from bm_props_matter import blank, drawn, lay, put
from bm_props_parts import knot, shaded
from bm_props_wood import bamboo, twist
from bm_scene_crossing_likeness import with_likeness
from bm_sets_cut import in_zone, lined
from bm_sets_dugout import NEW, OLD, RAG, RAG_INKS, RIM, WIDE, inside, pole
from bm_sets_loads import carved_load, net_load
from bm_sets_parts import over

# rows of it over the water, and how many of the water under it are dark with it
FREE, UNDER = 19, 7
# rows under the rim: the edge of the plank it is built up with, the first of its two floats
STRAKE, FLOAT = 8, 12
# where each boat's floats begin and end, upper and lower, and the columns their lashings come down on
FLOATS = {'new': ((9, 80), (12, 84)), 'old': ((13, 83), (9, 78))}
LASHED = {'new': (20, 46, 71), 'old': (17, 40, 66)}


def rim_and_foot(spec):
    """Its sheer goes up to both ends, its foot comes up under them a long way before they do."""
    y, x = np.mgrid[0:spec['rise'] + FREE + 1, 0:WIDE]
    end = np.clip((np.abs(x - (WIDE - 1) / 2) / ((WIDE - 1) / 2) - spec['start']) / (1 - spec['start']), 0, 0.93) / 0.93
    out = np.abs(x - (WIDE - 1) / 2) / ((WIDE - 1) / 2)
    top = np.round(spec['rise'] - spec['rise'] * end ** spec['sharp'])
    foot = np.round(spec['rise'] + FREE - (FREE - 5) * np.clip((out - 0.7) / 0.3, 0, 1) ** 1.5)

    return x, y, end, top, foot


def side(spec):
    """Three planks one under the other, each darker than the one over it, adze marks and cracks along them."""
    x, y, end, top, foot = rim_and_foot(spec)
    under, size, seed = y - top, (WIDE, 40), spec['seed']
    solid = (y >= top) & (y <= foot)
    out = blank(WIDE, len(y))
    grain = noise(size, (13, 1.6), seed)[:len(y)]
    adze = noise(size, (4, 2.4), seed + 1)[:len(y)] > 0.5
    light = spec['base'] + 0.14 - under * 0.021 - (x / WIDE - 0.5) * 0.14 + grain * 0.13 - adze * 0.12
    for row, tone in ((1, 0.94), (2, 0.24), (STRAKE, 0.14), (STRAKE - 1, spec['base'] - 0.1), (STRAKE + 1, spec['base'] + 0.2)):
        light = np.where(under == row, tone, light)

    light = np.where((under == STRAKE) & (x % 13 == 5), 0.86, light)
    out.light[solid], out.ink[solid] = np.clip(light, 0.14, 0.98)[solid], spec['ink']
    banded(out, spec, (under, end), solid)
    prow = solid & (x < np.maximum(3, 9 - under)) & (under > 0) & (under < STRAKE)
    out.light[prow] = np.clip(out.light[prow] + 0.2, 0, 0.96)
    gilded = solid & (under == 1) & (x < WIDE * 0.42)
    out.light[gilded], out.ink[gilded] = 0.9, 'straw'

    return lined(out)


def banded(out, spec, place, solid):
    """A band of paint under the rim, worn through where the pole has rubbed it, and lichen on the old one."""
    (under, end), size = place, (WIDE, 40)
    rows = slice(0, out.height)
    worn = noise(size, (6, 2), 21 + spec['seed'])[rows] * 0.5 + 0.5 < spec['band']
    paint = solid & (under >= 4) & (under <= 5) & (end < 0.62) & worn
    out.ink[paint], out.light[paint] = 'krama', np.where(under == 4, 0.62, 0.42)[paint]
    grown = noise(size, (5, 2), spec['seed'] + 8)[rows] * 0.5 + 0.5 < spec['lichen']
    here = solid & grown & (under > 2) & (out.ink != 'krama')
    out.ink[here] = 'moss'
    out.light[here] = np.clip(out.light[here] - 0.06, 0.2, 0.62)


def floated(out, which, base):
    """Two canes along its foot, one lower and nearer than the other, tied up to its rim in three places."""
    top = RIM + FLOAT
    for number, (first, last) in enumerate(FLOATS[which]):
        put(out, bamboo(last - first, 4, 40 + number * 7 + len(which), base=base - number * 0.04, every=(11, 19)), 'bamboo', first, top + number * 3)

    shaded(out, (FLOATS[which][0][0], top - 1, FLOATS[which][0][1], top), 0.16)
    for x in LASHED[which]:
        rope = twist(FLOAT + 5, 2).T
        shaded(out, (x + 2, RIM + 2, x + 3, RIM + FLOAT + 6), 0.3)
        put(out, rope, 'rope', x, RIM + 2)
        knot(out, x - 1, top - 2)

    return out


def watered(out, seed):
    """The moat over its foot: a torn bright line, then the dark it lies in."""
    line, random = RIM + FREE, np.random.default_rng(seed)
    foot = np.flatnonzero(~np.isnan(out.light[line - 1]))
    first, last = foot.min(), foot.max()
    out.light[line:], out.ink[line:] = np.nan, ''
    for row in range(UNDER):
        x = first - 2 + row * 2
        while x < last + 2 - row * 2:
            long = int(random.integers(5, 17))
            if row < 4 or random.uniform() < 0.6:
                spot = (line + row, slice(max(0, x), min(x + long, last + 3 - row)))
                out.light[spot], out.ink[spot] = (0.0, 0.0, 0.14, 0.14, 0.28, 0.14, 0.28)[row], 'water_moat'

            x += long + int(random.integers(1, 3) if row > 1 else 0)

    x = first - 3
    while x < last + 3:
        long, up = int(random.integers(3, 10)), int(random.uniform() < 0.3)
        spot = (line - up, slice(max(0, x), min(WIDE, x + long)))
        out.light[spot], out.ink[spot] = (0.86 if random.uniform() < 0.7 else 0.7), 'water_moat'
        x += long + int(random.integers(2, 6))

    return out


def afloat(behind, spec, which):
    """`behind` is what stands in it: its near side goes over that."""
    out = lay(blank(WIDE, RIM + FREE + UNDER), behind)
    lay(out, side(spec), 0, RIM - spec['rise'])

    return watered(floated(out, which, 0.62 if which == 'new' else 0.46), 3 if which == 'new' else 8)


def new_boat():
    """A krama tied to its pole tells whose it is; its net and its basket lie at the other end."""
    out = inside(over((WIDE, RIM + FREE + UNDER), (pole(44), 12, 0), (drawn(RAG, RAG_INKS), 15, 7)), NEW)
    lay(out, net_load(), 50, RIM + 1 - net_load().height)

    return afloat(out, NEW, 'new')


def old_boat():
    """What it carries has come off the temple: two carved stones under a rope."""
    out = inside(blank(WIDE, RIM + FREE + UNDER), OLD)
    lay(out, pole(30), 8, 6)
    load = carved_load()
    lay(out, load, 48, RIM + 2 - load.height)

    return afloat(out, OLD, 'old')


BOATS = {'bm-dugout': new_boat, 'bm-dugout-old': old_boat}


if __name__ == '__main__':
    for name, make in BOATS.items():
        picture = with_likeness(name, in_zone(make(), 'moat'))
        print(save(onto(picture, palette_of([picture], 40)), f'sprites/boats/{name}.png', 40), picture.size)
