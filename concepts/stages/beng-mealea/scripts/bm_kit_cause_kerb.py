"""The causeway's kerb from the side: slabs of uneven length with a moulded lip, and the long blocks they lie on.
Six hundred years have been at them: a slab is a pixel thicker or thinner than the next, one has lost its lip for
as long as a man's arm, one a corner. The two rows of light over it are the atlas's."""
import numpy as np

from bm_kit_ashlar import block
from bm_kit_ashlar_courses import lengths

# the rows of a slab from the third under its walk line on: its face, the roll of its lip, the dark under that
WHOLE = (4.5, 3.8, 5.3, 2.7, 0.4)
THICK = (4.7, 4.2, 3.7, 5.3, 2.7, 0.4)
THIN = (4.3, 5.2, 2.6, 0.4)
LOST = (4.2, 3.4, 2.5, 1.2, 0.5)
KINDS = (WHOLE, THICK, WHOLE, LOST, THIN, WHOLE, LOST, THICK)
FIRST = 2
# the shade a slab throws on the block under it
CAST = (1.7, 1.1, 0.6)


def roads(ground):
    """The walk lines over the water; those under it are only the moat's bed."""
    return [edge for edge in ground.tops if edge.y + ground.skip < 200]


def slab(wall, box, kind, random):
    """`box` is (its first column, the row of the walk line, how long)."""
    left, top, long = box
    columns = np.arange(left, left + long) % wall.tones.shape[1]
    rows = np.arange(top + FIRST, top + FIRST + len(kind))
    art = np.repeat(np.array(kind)[:, None], long, 1)
    rough = wall.small[np.ix_(rows, columns)]
    much = 1.4 if kind is LOST else 0.8
    art[:2] += np.select([rough > 0.45, rough < -0.45], [much, -much], 0)[:2] * 0.7
    # the light on the roll breaks off where it is worn
    roll = len(kind) - 3
    art[roll] -= np.where(wall.bed[rows[roll], columns] < -0.2, 1.2, 0)
    if kind is LOST:
        art[2:4] += np.where(rough[2:4] > 0.1, 1, -0.6)

    art[:, 0] += 0.5
    art[:, -1] = 0.4
    if long > 12 and random.random() < 0.45:
        deep, turn = int(random.integers(2, 4)), random.random() < 0.5
        for i in range(deep):
            reach = slice(0, deep - i) if turn else slice(long - 1 - deep + i, long - 1)
            art[-2 - i, reach] = 0.5

    wall.tones[np.ix_(rows, columns)] = art
    for down, dark in enumerate(CAST):
        under = rows[-1] + 1 + down
        wall.tones[under, columns] = np.maximum(wall.tones[under, columns] - dark, 0.5)


def kerb(wall, ground):
    """The slabs of every walk line, none the kind of the one before it."""
    random = wall.random
    for edge in roads(ground):
        reach = [5 if end == 'wall' else 0 for end in edge.ends]
        left, kind = edge.left - reach[0], int(random.integers(len(KINDS)))
        for long in lengths(edge.right + reach[1] - left, (15, 45), random):
            slab(wall, (left, edge.y, long), KINDS[kind], random)
            left += long
            kind = (kind + int(random.integers(1, 4))) % len(KINDS)


def beams(wall, ground, look):
    """The long blocks a road over the water is laid on, from its kerb down past its underside, no two as deep."""
    random = wall.random
    for under in ground.undersides:
        for edge in roads(ground):
            left, right = max(edge.left, under.left - 16), min(edge.right, under.right + 16)
            # a floor half a block thick is its slabs and no more
            if right - left < 8 or under.y - edge.y < 12:
                continue

            for long in lengths(right - left, (17, 40), random):
                deep = under.y - edge.y - 6 + int(random.choice((-2, -1, 0, 0, 1, 2, 3)))
                block(wall, (left, edge.y + 6, long, deep), dict(look, base=look['base'] - 0.1))
                left += long
