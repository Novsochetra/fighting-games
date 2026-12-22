"""The way into the Ravine's broken tower: a frame of pale stone with its two ringed posts, a lintel and the
arch over it carved with a lotus and leaves, nothing else, and through it the inside, where the sun that comes down the
open shaft lies on the brick and the floor.
"""
import numpy as np

from sp_zone_ravine_prasat_lay import CLAY, CORE, STONE

MIDDLE, SILL = 163, 144
# (left, top, right) of the opening
OPEN = (156, 112, 170)
# half of each carving, its middle on the right, turned over for the other: `#` stands out, `:` lies deepest
LINTEL = [
    '####################',
    '#..................:',
    '#.###:....###:...:##',
    '##:.##:.:##.##::##.#',
    '#:##.######:#.###:##',
    '#:.##:##.:##.:##:###',
    '#..:#:#.:.:#..:#:.##',
    '#...:.#....:.:#....#',
    '#:.:.:.:.:.:.:.:.:.:',
    '####################',
]
# a blank is the wall behind it
# an open lotus of seven petals, wider than it is tall
LOTUS = [
    '         #',
    '     #  :#',
    '     ##:##',
    ' #   :#:##',
    ' ##: :#::#',
    '  ###::#:#',
    '# :###:#:#',
    '###::##:##',
    ' :########',
    '    :#####',
]


def carved(tower, half, at, ramp=STONE, light=0.0):
    """relief by its height alone: an edge toward the sun is pale, one away from it dark"""
    rows = [row + row[::-1] for row in half]
    high = np.array([[{'#': 2, '.': 1, ':': 0, ' ': -1}[one] for one in row] for row in rows])
    left, top = at[0] - len(rows[0]) // 2, at[1]
    around = np.pad(high, 1, mode='edge')
    for y, row in enumerate(high):
        for x, one in enumerate(row):
            if one < 0:
                continue

            slope = one - around[y, x], one - around[y + 1, x]
            tone = tower.light(left + x, top + y) + light + (one - 1) * 0.8 + sum(slope) * 0.75
            tower.put(left + x, top + y, np.clip(tone, 0.6, 9), ramp)


def post(tower, left, top, foot):
    """a round post of stone, ringed at every fifth row"""
    for y in range(top, foot):
        ring = (y - top) % 6
        out = 1 if ring in (0, 1) or y > foot - 4 else 0
        for i, tone in enumerate((1.0, 1.4, 0.2, -1.2, -2.2)):
            step = 0.8 if ring == 0 else -1.4 if ring == 2 else 0
            if out or 0 < i < 4 or i == 0:
                tower.put(left + i, y, np.clip(tower.light(left, y) + tone + step, 0.5, 9), STONE)


def frame(tower):
    left, top, right = OPEN
    for y in range(top - 3, SILL):
        for x in range(left - 3, right + 3):
            # two steps in toward the opening
            deep = min(x - left + 3, right + 2 - x, y - top + 3)
            tone = {0: 1.2, 1: -0.6, 2: 0.6}.get(deep, 0) - (x >= right) * 0.9
            tower.put(x, y, np.clip(tower.light(x, y) + tone, 0.6, 9), STONE)

    for x in (left - 9, right + 4):
        post(tower, x, top - 2, SILL)
        tower.shade((x + 5, top - 2, x + 6, SILL), -1.5)

    # its blocks' joints
    for x, y in ((left - 3, 124), (right, 131)):
        for i in range(3):
            tower.add(x + i, y, -2)


def inside(tower):
    left, top, right = OPEN
    tower.slab((left, top - 1, right, SILL), -9, CORE, long=(4, 6), uneven=0.2)
    for y in range(top, SILL):
        row = y // 3 * 3
        # the sun's slant on its far wall, from brick to brick, and the floor under it
        for x in range(left, right):
            slant = left + 3 + (row - top) * 0.32 + (row % 2)
            if row > top + 6 and slant <= x < slant + 7:
                tower.add(x, y, 5.2)

            if y >= SILL - 2:
                tower.put(x, y, 7.4 if slant - 2 <= x < slant + 8 else 2.6, CORE)

    for y in range(top, SILL):
        tower.put(left, y, 0.3, CORE)

    for x in range(left, right):
        tower.put(x, top, 0.2, CORE)


def arch(tower):
    """brick laid round over the lintel, an open lotus in its field"""
    foot, tall, wide = 100, 18, 18
    for y in range(foot - tall, foot):
        up = (foot - y - 0.5) / tall
        half = wide * (1 - up ** 2.4) ** 0.5
        for x in range(MIDDLE - wide, MIDDLE + wide):
            away = abs(x + 0.5 - MIDDLE)
            if away > half:
                continue

            rim = (away / wide) ** 2 + up ** 2.4
            tone = tower.light(x, y)
            if rim > 0.66:
                # each brick of the ring stands on the round
                turn = int(np.degrees(np.arctan2(foot - y, x + 0.5 - MIDDLE)) // 13)
                edge = int(np.degrees(np.arctan2(foot - y, x - 0.5 - MIDDLE)) // 13) != turn
                tower.put(x, y, tone + (1.5 if x < MIDDLE else 0.4) + (rim > 0.88) * 0.5 - edge * 2.2, CLAY)
            else:
                shaded = x < MIDDLE - 8 or up > 0.6
                joint = y % 3 == 0 or (x + y // 3 * 4) % 7 == 0
                tower.put(x, y, max(1, tone - (3 if rim > 0.52 and shaded else 1.5) - joint * 0.9), CLAY)

    carved(tower, LOTUS, (MIDDLE, foot - 11), CLAY, 0.6)


def stairs(tower):
    for i, y in enumerate(range(SILL, SILL + 16, 4)):
        half = 11 + i
        for x in range(MIDDLE - half, MIDDLE + half):
            for down, tone in enumerate((2.0, 0.9, -0.9, -1.9)):
                joint = (x + i * 5) % 9 == 0 and down
                tower.put(x, y + down, np.clip(tower.light(x, y) + tone - joint * 1.1, 0.6, 9), CLAY if i else STONE)

    # the low walls it climbs between, a slab of stone on each
    for left, right, lit in ((143, 151, 1.0), (175, 183, 0.5)):
        tower.slab((left, SILL + 3, right, SILL + 18), lit, long=(4, 6))
        tower.band((left - 1, right + 1), SILL + 1, (1.8, 0.6, -1.4), STONE, joints=(20, 21))
        tower.shade((right, SILL + 5, right + 3, SILL + 18), -1.6)


def doorway(tower):
    left, top, right = OPEN
    arch(tower)
    carved(tower, LINTEL, (MIDDLE, top - 12), light=0.7)
    # what the lintel throws on the posts and the wall beside it
    frame(tower)
    tower.shade((left - 10, top - 2, right + 10, top - 1), -2.4)
    tower.shade((MIDDLE + 20, top - 11, MIDDLE + 22, top), -1.6)
    inside(tower)
    stairs(tower)
