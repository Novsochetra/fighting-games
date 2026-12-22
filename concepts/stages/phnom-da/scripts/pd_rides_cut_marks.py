"""What lies buried in the Laterite Cut's rock beside the old shaft, so no part of the fall is only
stone: sawn blocks the quarrymen left under their own rubble, a wet seam the rain has found, and the
roots of the knoll's trees come down to it. Rows count from the shaft picture's head."""
import numpy as np

from pd_fx_tools import wavy
from pd_rides_roots import painted
from pd_zone_cut_sawn import STONE
from pd_zone_cut_stone import MOSS

# `(left from the shaft's middle, row, wide, tall, seed)`
BLOCKS = [(-216, 62, 58, 26, 3), (-150, 96, 40, 22, 5), (108, 44, 52, 28, 8), (176, 118, 44, 20, 9)]
# roots by the row they come in at, the same five numbers as the shaft's other roots
ROOTS = [(8, [(-262, 6.2, 0.05, 150, 23), (-96, 4.2, 0.02, 120, 37)]), (22, [(96, 5.4, -0.04, 140, 41), (232, 6.0, -0.05, 150, 57)])]
# the seam: `(first column, last, row it starts at, how far it dips)`
SEAMS = [(-310, -72, 138, 14), (92, 330, 92, -12)]
WET = [(128, 74, 56), (178, 124, 98)]


def chipped(spot, rng):
    """Which pixels of a block are left: its corners knocked off, a bite out of its top edge."""
    _, _, wide, tall, seed = spot
    row, column = np.mgrid[0:tall, 0:wide]
    across, down = np.minimum(column, wide - 1 - column), np.minimum(row, tall - 1 - row)
    left = across + down >= 3 + (seed + (column > wide / 2) + 2 * (row > tall / 2)) % 4
    bite, reach = int(wide * rng.uniform(0.25, 0.7)), int(rng.integers(5, 9))
    left &= ~(row < 2.6 - np.abs(column - bite) / reach * 2.6)

    return left


def block(picture, spot):
    """A sawn block on its bed: pitted as the quarry's others are, a lit top edge, its corners chipped, a
    crack down it and moss along its top; the rock's own shade over its upper side."""
    left, top, wide, tall, seed = spot
    rng = np.random.default_rng(seed)
    kept = chipped(spot, rng)
    patch = wavy((tall, wide), 13, 9, seed)
    crack = int(wide * rng.uniform(0.35, 0.65))
    for row in range(tall):
        crack += int(rng.integers(-1, 2))
        for column in np.flatnonzero(kept[row]):
            first = row == 0 or not kept[row - 1, column]
            tone = 3.2 - row * 0.06 + patch[row, column] * 0.7 - 1.6 * (column > wide - 3) - 1.6 * (row > tall - 3)
            tone += 0.8 * (column < 2) - 1.5 * (rng.random() < 0.07) - 2.4 * (column == crack and row > 3)
            picture[top + row, left + column, :3] = STONE[6 if first else int(np.clip(round(tone), 0, 6))]
        picture[top + row, left + wide:left + wide + 2, :3] = STONE[0]
    picture[top + tall:top + tall + 2, left + 3:left + wide - 2, :3] = STONE[0]
    picture[top - 2:top, left + 3:left + wide - 3, :3] = picture[top - 2:top, left + 3:left + wide - 3, :3] * 0.55
    mossed(picture, top, range(left + 3, left + round(wide * 0.6)), rng)


def mossed(picture, top, columns, rng):
    """Moss in clumps along a top, hanging a few rows, bare stone between."""
    long = 0
    for i, column in enumerate(columns):
        if i % 3 == 0:
            long = int(rng.integers(0, 6)) * int(rng.random() < 0.7)
        for down in range(long - int(rng.integers(0, 2))):
            picture[top + down, column, :3] = MOSS[3 if down == 0 else 2 if down < 2 else 1 if down < 4 else 0]


def seam(picture, first, last, row, dip):
    """A line of wet along the rock's own joint in runs of its own length, and a few drips off it, no
    two as long or as far apart."""
    rng = np.random.default_rng(abs(first) + row)
    y, gap, drip = float(row), 0, int(rng.integers(8, 30))
    for column in range(first, last):
        y += dip / (last - first) + rng.normal(0, 0.45)
        gap = gap - 1 if gap > -int(rng.integers(8, 26)) else int(rng.integers(5, 18))
        if gap > 0:
            continue
        at = round(y)
        picture[at, column, :3] = STONE[0]
        picture[at + 1, column, :3] = WET[int(rng.random() < 0.2)]
        drip -= 1
        if drip < 0:
            for down in range(2, int(rng.integers(5, 26))):
                picture[at + down, column, :3] = WET[1 if down < 4 else 0]
            drip = int(rng.integers(12, 52))


def let_in(picture, before, middle, row, half, seed):
    """A root comes out from behind the rock: its head goes up into a crack between two stones, narrower
    row by row, their shade on it, and the crack runs on up the wall."""
    rng = np.random.default_rng(seed)
    reach = round(half) + 5
    ragged = np.repeat(rng.integers(0, 4, reach), 3)
    for i, column in enumerate(range(middle - reach, middle + reach)):
        down = 2 + round(abs(i - reach) * 1.9) + int(ragged[i])
        picture[row - 4:row + down, column] = before[row - 4:row + down, column]
        picture[row + down:row + down + 3, column, :3] = picture[row + down:row + down + 3, column, :3] * 0.5
    x = middle
    for up in range(-3, 16):
        picture[row - up, x:x + (2 if up < 6 else 1), :3] = STONE[0]
        x += int(rng.integers(-1, 2))


def capped(picture, before, shaft, roots, up, clear):
    """The near roots come out of the wall: each one's cut head behind the stones it grew between, and a
    pad of moss where it breaks out."""
    row = shaft.foot - up
    for across, half, _, _, seed in roots:
        middle = shaft.deck + across
        let_in(picture, before, middle, row, half, seed)
        rng = np.random.default_rng(seed + 1)
        for side in (-1, 1):
            columns = [middle + side * step for step in range(2, round(half) + 9)]
            top = [row + 1 + round(abs(column - middle) * 1.3) for column in columns]
            for column, start in zip(columns, top):
                if not clear[start, column]:
                    mossed(picture, start, (column,), rng)


def lay_buried(shaft, picture, cut):
    """All of it, on the red rock (`cut`) alone and never in the shaft he falls down."""
    before = picture.copy()
    head = shaft.over
    for left, row, wide, tall, seed in BLOCKS:
        block(picture, (shaft.deck + left, head + row, wide, tall, seed))
    for first, last, row, dip in SEAMS:
        seam(picture, shaft.deck + first, shaft.deck + last, head + row, dip)
    for row, roots in ROOTS:
        rock = picture.copy()
        painted(shaft, picture, roots, 'near', ~cut, shaft.foot - head - row)
        for across, half, _, _, seed in roots:
            let_in(picture, rock, shaft.deck + across, head + row, half, seed)
    picture[~cut] = before[~cut]

    return picture
