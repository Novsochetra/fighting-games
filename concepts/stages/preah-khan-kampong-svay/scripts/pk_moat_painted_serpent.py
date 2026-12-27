"""The serpent with seven heads on what is left of its bridge (`moat/serpent`), and both of them on the water (`moat/serpent-glass`):
`moat-scene`, cut along its own outline. The serpent keeps every pixel of its form and takes the honey of our sandstone; the blocks
of the bridge take the kinds of stone of the approved walls, so that no two red ones lie side by side.

    ~/flux3-env/bin/python pk_moat_painted_serpent.py
"""
import numpy as np

from pk_hall_painted_east_tones import in_tones
from pk_moat_painted_keep import kept
from pk_moat_painted_scene import FOOT, SHORE, SLAB, scene, serpent, still, without_specks
from pk_moat_painted_tones import HONEY, graded, water_at
from pk_wall_painted_cut import LUMA
from pk_wall_painted_sheets import numbered

# the box of it in the painting, and how many rows higher than there it stands on the screen: its foot in water that is as far
# away as 0.7 of the raft
LEFT, TOP, PAST, UP = 29, 49, 261, 4
TONES = 18
# nobody walks on the bridge, so its stones have no edge as light as a road's, and the slab in its first rows none at all
LIGHTEST, SLABS, COURSE = 8, 4, 7
# where feet have worn the slab's upper edge between two of the serpent's posts: column and past it, in the painting, and how deep
WORN = ((59, 72, 1), (59, 65, 2), (59, 61, 3), (107, 115, 1), (110, 113, 2), (128, 139, 1), (131, 137, 2), (153, 158, 1), (178, 189, 1), (184, 189, 2))
# the bridge's stones by a pixel of each, column and row of the painting, and the kind it takes
STONES = (((78, 153), 'sand'), ((116, 153), 'pale'), ((148, 153), 'sand'), ((221, 153), 'pale'),
          ((43, 160), 'rust'), ((55, 162), 'sand'), ((70, 162), 'wine'), ((89, 160), 'sand'), ((108, 160), 'pale'),
          ((125, 161), 'umber'), ((140, 163), 'rust'), ((160, 162), 'sand'), ((182, 163), 'wine'), ((205, 163), 'pale'),
          ((228, 163), 'rust'), ((245, 162), 'umber'),
          ((35, 173), 'umber'), ((48, 172), 'rust'), ((62, 172), 'sand'), ((82, 165), 'umber'), ((78, 169), 'sand'),
          ((75, 174), 'brown'), ((116, 165), 'sand'), ((119, 169), 'umber'), ((121, 174), 'pale'), ((135, 174), 'umber'),
          ((156, 172), 'pale'), ((178, 174), 'brown'), ((217, 174), 'umber'), ((241, 172), 'sand'))
# its light on the water: the rows of the painting, from how far off the still water a pixel belongs to it, and how many of them
# are no speck; the last columns of it are the sun's
MIRROR, OFF, SPECK, STRONG, SUNS = (FOOT, 206), 7, 6, 0.8, 8


def cut(first, past):
    box = slice(first, past), slice(LEFT, PAST)

    return np.dstack([scene()[box], serpent()[box] * 255.0]) * serpent()[box][..., None]


def bridge():
    """What is left of the bridge, every stone in the tones of its kind."""
    part = cut(SLAB, FOOT)
    numbers = numbered(np.pad(part, ((3, 3), (3, 3), (0, 0))), np.pad(part[..., :3] @ LUMA, 3))[0][3:-3, 3:-3]
    kinds = {numbers[row - SLAB, column - LEFT]: kind for (column, row), kind in STONES}

    tones = [kinds.get(number, 'brown') for number in range(1, numbers.max() + 1)]
    out = in_tones(part, numbers, tones, most=LIGHTEST, lonely=1)
    out[:COURSE] = in_tones(part, numbers, tones, most=SLABS, lonely=1)[:COURSE]
    for first, past, deep in WORN:
        out[:deep, first - LEFT:past - LEFT] = 0

    return out


def whole():
    return np.concatenate([graded(cut(TOP, SLAB), HONEY, TONES, rounds=0), bridge()])


def glass():
    """Its light on the water, on the tones of our own water there."""
    first, past = MIRROR
    off = scene()[first:past, LEFT:PAST - SUNS] - still()[first - SHORE:past - SHORE, None]
    base = water_at(np.arange(*MIRROR) - UP)[:, None]
    there = without_specks(np.abs(off).max(2) > OFF, SPECK)

    tones = np.clip(base + off * STRONG, 0, 255)
    # the shade of the red stones is as grey as the water, never pink
    tones[..., 2] = np.minimum(tones[..., 2], tones[..., 1])

    return np.dstack([tones, there * 255.0]) * there[..., None]


if __name__ == '__main__':
    kept('serpent', whole())
    kept('serpent-glass', glass(), 40)
