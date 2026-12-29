"""The decks of the Sangker bridge that are pictures: the fishermen's stage on its legs, the rope walk on
two posts in the river, the raft on jars. Each picture's middle is its span's middle."""
import numpy as np
from PIL import Image

from pb_dress_day_tools import columns, trim
from pb_kit_day_bamboo import drawn, soaked
from pb_kit_day_poles import blank, cut_end, lashing, pole, put, sag, weeds
from pb_zone_bridge_poles import CORD, FAR, GOLD, POLE, keep, standing
from pb_zone_bridge_things import bridge_bit

SLAT = 5


def split_floor(sheet, box, random, sagging=None):
    """Long lengths of split bamboo laid along the way, nodes showing, each lashed to what bears it;
    `box` is (left, walk row, wide). `sagging` moves a column down."""
    left, top, wide = box
    x = left
    down = sagging or (lambda _: 0)
    while x < left + wide:
        long = min(int(random.integers(26, 52)), left + wide - x)
        ring = x + int(random.integers(5, 14))
        for column in range(x, x + long):
            base = 6.2 if column != ring else 3.2
            if column == x:
                base = 2.4
            for row, tone in enumerate((base, base - 0.9, 3.2, 4.4, 1.6)):
                put(sheet, (column, top + row + down(column)), tone + 0.35 * np.sin(column * 0.3), GOLD)
            if column == ring:
                ring += int(random.integers(12, 20))
        x += long


def stage(width=192, seed=4):
    """Its floor over a bearer and two rows of legs that stand on the landing, 48 rows down; long braces
    only in the end bays, so that the river shows through the middle."""
    random = np.random.default_rng(seed)
    tall = 48
    sheet = blank((width, tall))
    spots = (3, 51, 97, 142, width - 8)

    pole(sheet, ((0, 12), (width - 1, 12)), (3, -1.4, FAR), random)
    for x in (24, 74, 120, 168):
        pole(sheet, ((x, 13), (x, tall - 1)), (3, -1.3, FAR), random)
    for left, right in ((spots[0], spots[1]), (spots[-1], spots[-2])):
        pole(sheet, ((left + 2, tall - 4), (right + 2, 14)), (3, -0.9, POLE), random)

    for x in spots[1:-1]:
        for reach in (-11, 12):
            pole(sheet, ((x + 2 + reach, 11), (x + 2 + reach // 6, 23)), (3, -1.1, POLE), random)
    for x in spots:
        pole(sheet, ((x, 9), (x, tall - 1)), (5, -0.1, POLE), random)
        lashing(sheet, (x - 1, tall - 4, 7, 4), random)

    for y, tone, kind in ((SLAT, -0.4, GOLD), (SLAT + 4, -1.6, POLE)):
        pole(sheet, ((0, y), (width - 1, y)), (4 if kind == GOLD else 3, tone, kind), random)
    split_floor(sheet, (0, 0, width), random)

    for x in spots:
        lashing(sheet, (x, 3, 5, 9), random, tail=int(random.integers(0, 6)))
    for x in (0, width - 4):
        cut_end(sheet, (x, SLAT), 4, 4.6)

    return drawn(sheet)


def rope_walk(width=96, seed=11):
    """A narrow walk slung between two posts that stand in the river: its floor hangs a little, the hand
    ropes hang more, short cords hold the one to the other."""
    random = np.random.default_rng(seed)
    walk, water = 20, 20 + 68
    sheet = blank((width, water + 16))
    hangs = lambda x: 1 if 22 < x < width - 22 else 0
    posts = (1, width - 6)

    for x in posts:
        pole(sheet, ((x + (5 if x < 9 else -3), walk + 8), (x + (6 if x < 9 else -4), water + 15)), (3, -1.4, FAR), random)
    pole(sheet, ((4, water - 8), (posts[0] + 17, walk + 9)), (3, -1, POLE), random)
    pole(sheet, ((width - 7, water - 8), (posts[1] - 15, walk + 9)), (3, -1, POLE), random)

    sag(sheet, ((4, walk - 13), (width - 5, walk - 13)), 9, 5.4, CORD)
    sag(sheet, ((4, walk - 6), (width - 5, walk - 6)), 5, 4, CORD)

    for x in range(14, width - 10, 11):
        share = (x - 4) / (width - 9)
        top = walk - 13 + round(9 * 4 * share * (1 - share))
        for row in range(top, walk + 3):
            put(sheet, (x, row), 4.2 - (row % 3 == 0), CORD)

    for x in range(4, width - 4):
        for row, tone in enumerate((3.4, 1.8)):
            put(sheet, (x, walk + 6 + row + hangs(x)), tone - 0.8 * ((x // 2) % 2), CORD)

    split_floor(sheet, (3, walk, width - 6), random, hangs)
    for x in range(16, width - 14, 15):
        lashing(sheet, (x, walk + hangs(x), 3, 7), random, tail=int(random.integers(0, 7)))

    for x in posts:
        standing(sheet, x, 0, water + 15, (5, 0.1, POLE), random)
        for row in (walk - 14, walk - 1):
            lashing(sheet, (x - 1, row, 7, 5), random, tail=int(random.integers(0, 6)))
        weeds(sheet, (x, water - 3), 10, random)

    soaked(sheet, 184 - 56 - walk)

    return drawn(sheet)


def raft():
    """The ordered raft of long bamboo on clay jars, a hand of it taken out between each two jars."""
    whole = bridge_bit(2)
    short = columns(whole, (0, 22), (30, 50), (58, whole.width))
    values = np.asarray(short).copy()
    pale = values[..., :3].min(axis=-1) > 190
    values[13:][pale[13:]] = 0

    return trim(Image.fromarray(values))


def build():
    keep('brStage192', Image.fromarray(stage()), 'decks')
    keep('brRopeWalk96', Image.fromarray(rope_walk()), 'decks')
    keep('brRaft64', raft(), 'decks')


if __name__ == '__main__':
    build()
