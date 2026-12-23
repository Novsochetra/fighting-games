"""Flowers left for the spirits: lotus in a clay pot, marigolds in a bowl and on a thread. Each head is cut by
hand: at this size a petal is one or two pixels, and only its place in the fan says which flower it is."""
import numpy as np

from bm_props_bits import cord
from bm_props_lines import grow
from bm_props_matter import blank, drawn, lay, put
from bm_props_parts import jar
from bm_props_shapes import turned

BLOOM = ('.khk.', 'khoom', 'kooom', '.kmk.')
BLOOM_INKS = dict(k=('marigold', 0.3), h=('marigold', 1.0), o=('marigold', 0.78), m=('marigold', 0.52))
SMALL_BLOOM = ('.hh.', 'hoom', '.mm.')

# open lotus heads, wide and low over a gold heart, no line round them but the leaf's own dark on the shade side
OPEN = ('.....h.....', '..h.hho.o..', '..hhhhooom.', 'h.hohhomom.', 'hhoohhommoo', '.hhogggomk.', '..oogggmk..', '...ommkk...')
TILTED = ('....h....', '.h.hho.o.', '.hhhhoom.', 'hohhhomoo', 'hhoggomom', '.oogggmk.', '..ommkk..')
CLOSED = ('..h..', '..h..', '.hho.', '.hoom', 'hhoom', 'hhomk', 'hoomk', '.omk.', '.ek..')
LOTUS_INKS = dict(h=('lotus', 1.0), o=('lotus', 0.8), m=('lotus', 0.56), g=('marigold', 0.78), k=('leaf', 0.0), e=('leaf', 0.5))
# a leaf standing over the pot like a shallow bowl, and one lying on the water, both edge on
STANDING = ('ll......lll.', 'mllllllllmmd', '.dmmmmmmmdk.', '...ddkkdk...')
AFLOAT = ('.lllllll..', 'lmmmmmmmdk', '.kkddkkk..')
LEAF_INKS = dict(l=('leaf', 0.72), m=('leaf', 0.5), d=('leaf', 0.32), k=('leaf', 0.0))


def lotus_pot():
    """Two open heads and a bud, a leaf over the rim and one standing behind."""
    out = blank(29, 35)
    for path in (((14, 26), (13, 18), (15, 8)), ((12, 26), (9, 21), (6, 17)), ((16, 26), (20, 21), (22, 15)), ((17, 26), (22, 24), (23, 22))):
        grow(out, path, (1.6, 1.2), 3, 'leaf', base=0.46, press=False, swell=0)

    lay(out, drawn(STANDING, LEAF_INKS), 17, 20)
    lay(out, drawn(CLOSED, LOTUS_INKS), 20, 7)
    lay(out, drawn(TILTED, LOTUS_INKS), 1, 12)
    lay(out, drawn(OPEN, LOTUS_INKS), 9, 2)
    pot = jar([7, 8, 7, 8, 9, 9, 8.4, 7.2, 6], 5, base=0.56, gloss=0.2)
    lay(out, pot, 13 - pot.width // 2, 35 - pot.height)

    return lay(out, drawn(AFLOAT, LEAF_INKS), 4, 25)


def marigold_bowl():
    """A clay bowl heaped with marigolds."""
    out = blank(20, 17)
    # the dark between the heads, or the wall would show through the heap
    put(out, np.where(np.abs(np.arange(20) - 9.5)[None] < np.array([1, 3, 4, 5, 6, 7, 7, 7, 7])[:, None], 0.12, np.nan), 'marigold', 0, 2)
    for x, y in ((2, 5), (12, 5), (7, 4), (4, 1), (10, 1), (7, -1), (13, 3), (1, 3), (7, 6)):
        lay(out, drawn(BLOOM, BLOOM_INKS), x, y + 1)

    face = turned([9.4, 10, 9, 8, 6.6, 5, 5], 9, base=0.56, gloss=0.16)

    return put(out, face, 'clay', 0, 10)


def garland(out, start, end, sag, every=4):
    """Marigolds on a thread that hangs between two points."""
    (left, top), (right, foot) = start, end
    count = max(2, round(abs(right - left) / every))
    for i in range(count + 1):
        share = i / count
        x, y = left + (right - left) * share, top + (foot - top) * share + sag * 4 * share * (1 - share)
        lay(out, drawn(BLOOM, BLOOM_INKS), round(x) - 2, round(y) - 2)

    return out


def tassel(out, x, top, long):
    """What hangs from the knot at each end: a thread, two small heads, a leaf at the tip."""
    cord(out, (x, top), (x, top + long), 'leaf', 0.6)
    lay(out, drawn(SMALL_BLOOM, BLOOM_INKS), x - 1, top + 2)
    lay(out, drawn(SMALL_BLOOM, BLOOM_INKS), x - 2, top + 6)

    return lay(out, drawn(('gd', 'gd', '.d'), dict(g=('leaf', 0.72), d=('leaf', 0.36))), x, top + long - 1)


def garland_hung():
    """For the breast of a naga hood or over an empty niche: a leaf between every two heads, tied at both
    ends, its tassels never quite one length."""
    out = blank(35, 19)
    for step in range(24):
        share = (step + 0.5) / 24
        y = 3 + 9 * 4 * share * (1 - share)
        if step % 3 == 1:
            lay(out, drawn(('gd', '.d'), dict(g=('leaf', 0.6), d=('leaf', 0.3))), 3 + 28 * share, y + 1)

    tassel(out, 3, 4, 12)
    tassel(out, 31, 4, 10)

    return garland(out, (3, 3), (31, 3), 9)
