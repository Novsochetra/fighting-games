"""The yard's ways over the lanes: planks laid from one stack of sorted temple stones to the next, big calm
stones with cut edges, and the slab that hangs from the crane. What is over a man's head is lit, what is
under the planks lies in their shade.
"""
import numpy as np
from PIL import Image

from bc_kit_shade_matter import ramp
from bc_zone_yard_tools import (ROPE, TIMBER, beams, finished, laid_on, lashing, piece, ringed, rope, shaded_toward, stones, tones_of)

DUSK = (52, 74, 88)
OCHRE = ramp('#7c4a34', '#a8603c')


def planks(width, seed):
    """Seven rows of boards seen from their side, on beams whose ends show, tied down here and there."""
    random = np.random.default_rng(seed)
    size = (width, 14)
    parts, left = [((6, 9.5), (width - 6, 9.5), 5, 2.6)], 0
    while left < width:
        wide = int(random.integers(22, 40))
        end = width if width - left - wide < 16 else left + wide
        parts.append(((left + 0.5, 3.5), (end - 0.5, 3.5), 7, float(random.choice((3.7, 4.1, 4.5)))))
        left = end

    ties = tones_of(*size)
    for x in random.choice(np.arange(12, width - 14), 2, replace=False):
        lashing(ties, (int(x), 0, int(x) + 5, 13))

    return piece((beams(size, parts, seed), TIMBER), (ringed(ties), ROPE))


def tally(picture, spots):
    """The sorter's marks in ochre: strokes to count by, never letters."""
    values = np.asarray(picture).copy()
    for x, y, strokes in spots:
        for i in range(strokes):
            values[y + i % 2:y + 6 + i % 2, x + i * 3, :3] = OCHRE[1]
            values[y + 5 + i % 2, x + i * 3, :3] = OCHRE[0]

    return Image.fromarray(values, 'RGBA')


def pier(width, height, boxes, seed, marks=()):
    """One stack of stones on two bearers, its upper courses darker under the planks."""
    layer = stones((width, height), boxes, seed)
    feet = beams((width, height), [((4, height - 2.5), (12, height - 2.5), 5, 3.4), ((width - 13, height - 2.5), (width - 5, height - 2.5), 5, 3.0)], seed)
    shade = np.clip(0.5 - np.arange(height) / 30, 0.12, 0.5)

    return shaded_toward(tally(piece((feet, TIMBER), layer), marks), DUSK, shade)


def walk(width, tall, piers, seed):
    out = Image.new('RGBA', (width, tall))
    for picture, x in piers:
        out = laid_on(out, (picture, x, tall - picture.height))

    return laid_on(out, (planks(width, seed), 0, 0))


def walk_112():
    """From the sorted stones to the crane's foot: a low stack, an open bay one goes through, a high one."""
    left = pier(42, 46, [(0, 27, 41, 14), (3, 13, 22, 14), (25, 13, 14, 14), (5, 0, 32, 13)], 21, [(9, 17, 4)])
    right = pier(38, 46, [(0, 26, 24, 15), (24, 26, 13, 15), (1, 12, 35, 14), (4, 0, 18, 12), (22, 0, 12, 12)], 24, [(12, 16, 3)])

    return walk(112, 56, [(left, 2), (right, 73)], 3)


def walk_96():
    """Its left end lies on the crane's own footing, its right end runs out over the wash pit."""
    left = pier(20, 38, [(0, 20, 19, 13), (1, 7, 17, 13), (3, 0, 14, 7)], 31)
    right = pier(40, 38, [(0, 18, 26, 15), (26, 18, 13, 15), (2, 4, 14, 14), (16, 4, 20, 14), (4, 0, 30, 4)], 33, [(19, 8, 2)])

    return walk(96, 48, [(left, 1), (right, 44)], 8)


def slab():
    """A dressed lintel in the crane's sling, its walk 20 rows down."""
    size = (48, 34)
    block = stones(size, [(0, 20, 47, 13)], 40, 5.1, edge=2.8)
    sling = tones_of(*size)
    for x, foot in ((22, 7), (23, 39)):
        rope(sling, [(x, 1), (foot, 20)], 2)
        rope(sling, [(foot, 20), (foot, 33)], 2)

    return piece(block, (ringed(sling), ROPE))


def cover_stack():
    """What the last wave hides behind: three stones, the top one aslant."""
    layer = stones((62, 46), [(1, 27, 33, 18), (34, 28, 27, 17), (3, 11, 25, 16), (28, 12, 28, 16), (12, 0, 34, 12, 4)], 51)

    return tally(piece(layer), [(35, 16, 5)])


def pieces():
    decks = {'bcStackWalk112': walk_112(), 'bcStackWalk96': walk_96(), 'bcRopeSlab48': slab()}
    drawn = {
        'yd-hide-stack': cover_stack(), 'yd-block-b': piece(stones((26, 17), [(0, 0, 25, 17)], 63)),
    }

    return {name: {'frames': finished([picture])} for name, picture in {**decks, **drawn}.items()}
