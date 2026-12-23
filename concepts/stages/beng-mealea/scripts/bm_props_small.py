"""Small growth and litter for every ground, off the `tile-*-dress` paintings, which were painted at
game size: their forms, in each zone's own greens. And what is drawn here: stones, mushrooms, sawdust."""
import numpy as np

from bm_props_bits import heap
from bm_props_cast import cast, own
from bm_props_hides import rubble
from bm_props_matter import blank, drawn, lay, put
from bm_props_shapes import turned
from bm_props_worn import chipped, shouldered, sunlit

WOODY = [('leaf', 'leafy', (0.06, 0.88)), ('root', None, (0.04, 0.85))]
LITTER = [('straw', 'golden', (0.35, 1.0)), ('rust_cloth', None, (0.04, 0.95))]

# name: (sheet, its number there, the inks it is folded into)
GROWN = {
    'moat-fern-1': ('tile-cause-dress-r2b', 1, [('leaf', None, (0.06, 0.86))]),
    'field-fern-0': ('tile-rubble-dress-r2b', 0, 'leaf'),
    'field-fern-1': ('tile-rubble-dress-r2', 0, 'leaf'),
    'field-fern-2': ('tile-heap-dress-r2', 2, 'leaf'),
    'field-grass-0': ('tile-rubble-dress-r2', 2, 'moss'),
    'field-grass-1': ('tile-rubble-dress-r2b', 2, 'leaf'),
    'field-sapling-0': ('tile-rubble-dress-r2', 6, WOODY),
    'field-sapling-1': ('tile-rubble-dress-r2b', 6, WOODY),
    'roof-grass-1': ('tile-roof-dress-r2b', 3, 'straw'),
    'roof-sapling-0': ('tile-roof-dress-r2', 8, WOODY),
    'roof-sapling-1': ('tile-roof-dress-r2b', 8, WOODY),
    'roof-branch': ('tile-roof-dress', 9, 'bark'),
    'pass-leaves-0': ('tile-pass-dress-r2', 0, LITTER),
    'pass-leaves-1': ('tile-pass-dress-r2b', 0, LITTER),
    'heap-fern-0': ('tile-heap-dress-r2', 2, 'leaf'),
    'heap-fern-1': ('tile-heap-dress-r2b', 2, 'leaf'),
    'heap-grass': ('tile-heap-dress-r2b', 4, 'straw'),
    'field-hat': ('tile-heap-dress-r2b', 9, 'straw'),
}


# rows off the foot of what was painted round, as if seen from above, so that it grows out of its ground
FEET = {'moat-fern-1': 5, 'heap-fern-1': 5, 'heap-grass': 3}


def grown(name):
    sheet, number, inks = GROWN[name]
    painting = own(sheet, number)
    painting = painting.crop((0, 0, painting.width, painting.height - FEET.get(name, 0)))

    return cast(painting, inks)


STONES = (
    ((0, 4, 13, 9), (12, 7, 9, 6), (20, 9, 5, 4)),
    ((3, 0, 15, 9), (0, 7, 12, 8), (11, 6, 16, 9), (27, 10, 6, 5)),
    ((0, 6, 10, 7), (9, 2, 13, 11), (22, 8, 7, 5)),
)
# the corner each heap has lost: (x, y, how far)
KNOCKED = ((20, 7, 2.6), (17, 0, 3.4), (21, 2, 3.4))


def stones(kind, moss=0.5):
    """A few loose blocks, one of another stone."""
    blocks = STONES[kind]
    out = blank(max(left + wide for left, _, wide, _ in blocks), max(top + tall for _, top, _, tall in blocks))
    rubble(out, blocks, 200 + kind * 7, odd=(1,))
    chipped(out, KNOCKED[kind], seed=kind)
    left, _, wide, _ = blocks[0]

    return shouldered(sunlit(out, kind + 2), left, round(wide * (0.4 + moss * 0.6)), kind + 2, deep=2)


CLUMPS = (((0, 4.4, 4), (11, 3.4, 2), (5, 6, 7)), ((6, 3.2, 3), (0, 4.8, 5)))


def mushroom(half, stem, ink):
    """One mushroom from the side: a round cap, its pale stem in the cap's shade."""
    cap = turned([half * share for share in (0.45, 0.75, 0.92, 1)] + [half], 3, base=0.66, gloss=0.2, tilt=0.4)
    out = blank(cap.shape[1], cap.shape[0] + stem)
    put(out, np.tile([[0.05, 0.95, 0.7, 0.05]], (stem + 1, 1)), 'lotus', cap.shape[1] // 2 - 2, cap.shape[0] - 1)
    out.light[cap.shape[0], cap.shape[1] // 2 - 1:cap.shape[1] // 2 + 1] = 0.4

    return put(out, cap, ink)


def mushrooms(kind, ink='rope'):
    """A clump of them on one foot."""
    clump = [(x, mushroom(half, stem, ink)) for x, half, stem in CLUMPS[kind]]
    tall = max(each.height for _, each in clump)
    out = blank(max(x + each.width for x, each in clump), tall)
    for x, each in clump:
        lay(out, each, x, tall - each.height)

    return out


# shavings a plane or an adze curls off
CURL = ('.hh.', 'hkkm', 'h.km', '.mm.')
SHAVING = ('h...h.', '.hhhmm')


def sawdust():
    """A drift of it, one curled shaving and one flat where it runs out."""
    out = lay(blank(31, 7), heap(26, 7, 4, 'straw', base=0.76, lean=-0.2), 0, 0)
    tones = dict(h=('new_timber', 0.95), m=('new_timber', 0.6), k=('new_timber', 0.1))
    lay(out, drawn(CURL, tones), 21, 3)
    lay(out, drawn(SHAVING, tones), 25, 5)

    return out
