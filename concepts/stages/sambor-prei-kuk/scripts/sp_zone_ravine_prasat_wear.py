"""What the years took off the Ravine's broken tower (`sp_zone_ravine_prasat_walls.py`): bricks gone, its facing
away in patches, the rains' stains, its sides worn course by course.
"""
import numpy as np

from sp_zone_ravine_prasat_lay import CLAY, CORE, COURSE


def without(tower, spots):
    """bricks gone from the face: [(x, row, how long)]"""
    for x, y, long in spots:
        for i, tone in enumerate((0.6, 1.4, 1.8)):
            for column in range(x, x + long):
                tower.put(column, y + i, tone if column > x else 0.4, CLAY)

        for column in range(x, x + long):
            tower.add(column, y + 3, 1.6)


def bared(tower, rows):
    """where its facing came away: raw core, set in a little, {top row: (from, to)}"""
    for top, (left, right) in rows.items():
        tower.slab((left, top, right, top + COURSE), -1.1, CORE, long=(3, 6), uneven=0.7)
        if top - COURSE not in rows:
            tower.shade((left, top, right, top + 1), -2.2)

        if top + COURSE not in rows:
            tower.shade((left, top + COURSE, right, top + COURSE + 1), 1.6)

        for y in range(top, top + COURSE):
            tower.add(left, y, -1.4)
            tower.add(right, y, 1.3)


def stained(tower, streaks):
    """the rains' dark runs under its ledges: [(x, top, how long)]"""
    for x, top, long in streaks:
        for i in range(long):
            tower.add(x, top + i, -1.1 * (1 - 0.6 * i / long))
            tower.add(x + 1, top + i, -0.7 if i < long * 0.6 else 0)


def weathered(tower):
    bared(tower, {93: (181, 187), 96: (179, 189), 99: (178, 191), 102: (180, 192), 105: (182, 190), 108: (184, 188)})
    bared(tower, {126: (127, 132), 129: (127, 137), 132: (128, 139), 135: (131, 138)})
    bared(tower, {48: (181, 186), 51: (179, 188), 54: (182, 187)})
    without(tower, [(186, 117, 5), (192, 87, 4), (184, 132, 6), (135, 117, 5), (177, 60, 4)])
    stained(tower, [(188, 82, 22), (196, 82, 16), (178, 82, 12), (185, 44, 14), (192, 44, 10), (194, 108, 18), (127, 104, 14)])


def ragged(tower, stretches, seed=4):
    """no side of it is a ruled line: a brick end gone here, a few courses worn back there"""
    chance = np.random.default_rng(seed)
    for top, foot in stretches:
        for y in range(top, foot, COURSE):
            there = np.flatnonzero(~np.isnan(tower.tone[y]))
            for side, inward in ((there[0], 1), (there[-1], -1)):
                gone = int(chance.choice((0, 0, 0, 1, 1, 1, 2)))
                for i in range(gone):
                    tower.tone[y:y + COURSE, side + i * inward] = np.nan

                tower.shade((side + gone * inward, y + 2, side + gone * inward + 1, y + 3), -1.5)
