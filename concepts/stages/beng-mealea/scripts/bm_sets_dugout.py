"""The raiders' dugouts, drawn as they lie in the water: one of new honey-coloured wood with a painted
band, and an older, blunter one gone silver, built up with a plank along its side and grown with lichen.
Low over the water, the foam broken along them, what is under it dim in the moat's own dark."""
import numpy as np

from bm_kit_matter import noise
from bm_props_matter import blank, drawn, lay, put
from bm_props_wood import bamboo, upright
from bm_sets_loads import net_load
from bm_sets_cut import lined
from bm_sets_parts import over

# two columns of prow over each end of its deck of 88
WIDE = 92
# the row of the picture the raiders stand on, how much of the hull is over the water, and how much of
# the water under it is dark with it
RIM, FREE, UNDER = 34, 9, 7

# `band`: how much of its painted stripe is left; `strake`: the row under its rim a plank's edge runs on
NEW = dict(ink='new_timber', rise=11, sharp=1.7, start=0.7, base=0.6, band=0.7, strake=8, lichen=0, seed=4)
OLD = dict(ink='old_timber', rise=6, sharp=1.2, start=0.76, base=0.54, band=0.44, strake=7, lichen=0.3, seed=9)


def hull(spec, tall=FREE + 3):
    """One hull side on: its sheer goes up to both ends, its foot comes up under them, adze marks along
    it, a lip of light on its rim. Row 0 is as high as its prow stands over its rim."""
    rise = spec['rise']
    out = blank(WIDE, rise + tall)
    y, x = np.mgrid[0:out.height, 0:WIDE]
    end = np.clip((np.abs(x - (WIDE - 1) / 2) / ((WIDE - 1) / 2) - spec['start']) / (1 - spec['start']), 0, 0.93) / 0.93
    top = np.round(rise - rise * end ** spec['sharp'])
    foot = np.round(rise + tall - 1 - (tall - 1) * end ** 2.4)
    down = (y - top) / np.maximum(1, foot - top)

    size = (WIDE, 32)
    grain = noise(size, (13, 2), spec['seed'])[:out.height] * 0.1
    adze = noise(size, (4, 3), spec['seed'] + 1)[:out.height] > 0.52
    light = spec['base'] + 0.12 - down * 0.32 - (x / WIDE - 0.5) * 0.14 + grain - adze * 0.13
    light = np.where(y == top + 1, 0.94, np.where(y == top + 2, 0.24, light))
    solid = (y >= top) & (y <= foot)
    out.light[solid], out.ink[solid] = np.clip(light, 0.16, 0.98)[solid], spec['ink']

    # one band of paint under the rim, worn through where the pole has rubbed it
    worn = noise(size, (6, 2), 21 + spec['seed'])[:out.height] * 0.5 + 0.5 < spec['band']
    paint = solid & (y >= top + 4) & (y <= top + 5) & (end < 0.62) & worn
    out.ink[paint], out.light[paint] = 'krama', np.where(y == top + 4, 0.62, 0.42)[paint]
    planked(out, spec, y - top, solid)

    # the sun comes from the left: it lies along the whole of that prow
    prow = solid & (x < np.maximum(3, 9 - (y - top))) & (y > top)
    out.light[prow] = np.clip(out.light[prow] + 0.2, 0, 0.96)
    gilded = solid & (y == top + 1) & (x < WIDE * 0.42)
    out.light[gilded], out.ink[gilded] = 0.9, 'straw'

    return lined(out)


def planked(out, spec, under, solid):
    """The edge of the plank it is built up with, its pegs, short cracks along the grain, lichen."""
    y, x = np.mgrid[0:out.height, 0:out.width]
    seam = solid & (under == spec['strake'])
    out.light[seam] = 0.16
    out.light[solid & (under == spec['strake'] + 1)] += 0.12
    out.light[seam & (x % 17 == 8)] = 0.8

    size = (WIDE, 32)
    cracks = noise(size, (11, 1.1), spec['seed'] + 5)[:out.height]
    out.light[solid & (cracks > 0.42) & (under > 2)] -= 0.15
    out.light[solid & (cracks < -0.55) & (under > 2)] += 0.12

    grown = noise(size, (5, 2), spec['seed'] + 8)[:out.height] * 0.5 + 0.5 < spec['lichen']
    here = solid & grown & (under > 1) & (out.ink != 'krama')
    out.ink[here] = 'moss'
    out.light[here] = np.clip(out.light[here] - 0.06, 0.2, 0.62)


def afloat(body, spec, seed):
    """The hull with the water over its foot: a torn bright line, then the dark it lies in."""
    rise = spec['rise']
    out = blank(WIDE, RIM + FREE + UNDER)
    lay(out, body, 0, RIM - rise)
    line = RIM + FREE
    foot = np.flatnonzero(~np.isnan(out.light[line - 1]))
    first, last = foot.min(), foot.max()
    out.light[line:], out.ink[line:] = np.nan, ''

    random = np.random.default_rng(seed)
    for row in range(UNDER):
        x = first - 2 + row * 2
        while x < last + 2 - row * 2:
            long = int(random.integers(5, 17))
            if row < 4 or random.uniform() < 0.6:
                out.light[line + row, x:min(x + long, last + 3 - row)] = (0.0, 0.0, 0.14, 0.14, 0.28, 0.14, 0.28)[row]
                out.ink[line + row, x:min(x + long, last + 3 - row)] = 'water_moat'

            x += long + int(random.integers(1, 3) if row > 1 else 0)

    x = first - 3
    while x < last + 3:
        long = int(random.integers(3, 10))
        up = int(random.uniform() < 0.3)
        spot = (line - up, slice(max(0, x), min(WIDE, x + long)))
        out.light[spot], out.ink[spot] = (0.86 if random.uniform() < 0.7 else 0.7), 'water_moat'
        x += long + int(random.integers(2, 6))

    return out


def pole(long):
    return put(blank(4, long), upright(bamboo, 4, long, 7, base=0.62), 'bamboo')


RAG = ('kkkkkk..', 'krwrrwkk', 'krrwrrrk', 'kdrrwrk.', '.kdrrk..', '..kkk...')
RAG_INKS = dict(k=('krama', 0.0), r=('krama', 0.62), d=('krama', 0.38), w=('lotus', 0.7))


def inside(out, spec):
    """The far side of its rim over the near one, and the dark in it between the two."""
    reach = round(WIDE * (1 - spec['start']) * 0.33)
    for x in range(reach, WIDE - reach):
        out.light[RIM - 2:RIM + 1, x], out.ink[RIM - 2:RIM + 1, x] = (0.5, 0.1, 0.16), spec['ink']

    return out


def dugout():
    """A krama tied to its pole tells whose it is; its net and its basket lie at the other end."""
    out = inside(over((WIDE, RIM + FREE + UNDER), (pole(44), 12, 0), (drawn(RAG, RAG_INKS), 15, 7)), NEW)
    lay(out, net_load(), 50, RIM + 1 - net_load().height)

    return lay(out, afloat(hull(NEW), NEW, 3), 0, 0)
