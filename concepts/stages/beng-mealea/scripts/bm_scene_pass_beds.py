"""Every stone of the passages by a number, so a lamp lights it as one: the wall's own as they were laid
(bm_scene_pass_bond.py), the ground's and the ledges' between their dark lines, and in a painted bay what its joints
leave. `joints` are the lines between the wall's own, which are too faint in the gloom to be told by their colour.
"""
from functools import lru_cache

import numpy as np
from scipy.ndimage import binary_erosion, label, uniform_filter

from bm_kit_pass_bond import bond
from bm_kit_pass_wear import corners_off
from bm_scene_pass_bond import COURSES, LAID, SEED, SIZE
from bm_scene_pass_parts import TALL
from bm_scene_pass_road import CELLARS, ROAD, columns, floor_rows, underside
from bm_scene_pass_seen import BREACH
from bm_scene_pass_stone import PANELS, PILASTERS
from bm_scene_pass_things import built
from bm_scene_pass_wall import BAYS, FOOT, HALL
from bm_scene_pass_whole import by_lines, nearest

# where the wall's stones start in their own pattern (bm_scene_pass_wall.py, `back_wall`)
FROM = 40
# a joint is darker than what lies round it, and the greatest stone that is lit as one
JOINT, ROUND_IT, WHOLE = 0.97, (9, 13), 900
# and how dark one is under the vault
DIM = 0.1
LEDGES = ('pass-cornice', 'pass-walk', 'pass-shelf', 'pass-buried', 'pass-shoring', 'pass-heap')


@lru_cache(maxsize=1)
def laid():
    """The wall's stones by their own numbers, over the whole canvas."""
    pattern = corners_off(bond(SIZE, COURSES, LAID, SEED), 0.05, SEED + 1)

    return pattern[np.ix_(np.arange(TALL) % SIZE[1], (columns() + FROM) % SIZE[0])]


def plain():
    """Where that wall is seen, with no painted bay, opening, ground or ledge before it."""
    x, y = columns()[None], np.arange(TALL)[:, None]
    out = (x >= 0) & (y < floor_rows()[None]) & ~roof()
    for name, kind, which, left, rise in BAYS:
        first, last = PILASTERS[name][which] if kind == 'pilaster' else PANELS[name][which]
        out &= ~((x >= left) & (x < left + last - first) & (y >= ROAD - rise - FOOT[name]) & (y < ROAD - rise))

    left, right, top, foot = HALL
    out &= ~((x >= left) & (x < right) & (y >= top) & (y < foot))
    out &= ~((x >= CELLARS[0][0] - 10) & (x < CELLARS[-1][1]) & (y >= CELLARS[0][2] - 12))
    out &= ~((x >= BREACH[0] - 6) & (x < BREACH[1] + 6) & (y >= BREACH[2] - 6))
    for _, there in built():
        out &= ~there

    return out


def roof():
    """The vault over it."""
    return np.arange(TALL)[:, None] < underside()[None]


def by_joints(light):
    """The stones of a painted bay, each by a number, 0 where one is too great to be lit as one."""
    joint = (light < uniform_filter(light, ROUND_IT) * JOINT) | (light <= 0)
    names, count = label(binary_erosion(~joint, np.ones((2, 3))))
    names = nearest(names, light > 0)

    return np.where(np.bincount(names.ravel(), minlength=count + 1)[names] < WHOLE, names, 0)


class Beds:
    """`names` and `count` of all of them, the wall's own `joints` and where its bays are `painted`; from how
    light the zone is, and the wall alone."""
    def __init__(self, light, wall_light):
        self.names = by_joints(np.nan_to_num(wall_light))
        ground = np.arange(TALL)[:, None] >= floor_rows()[None]
        masks = [ground, *(there for file, there in built() if any(name in file for name in LEDGES))]
        for there in masks:
            self.over(by_lines(light, np.broadcast_to(there, light.shape)), there)

        self.over(by_lines(light, roof(), DIM), roof())
        wall, own = plain(), laid()
        # what no joint of its own divides goes by the wall's courses too
        self.over(np.where(own >= 0, own + 1, 0), wall | (self.names == 0))
        self.wall, self.painted = wall, ~np.logical_or.reduce([wall, roof(), *masks])
        self.joints = wall & ((own != np.roll(own, -1, 1)) | (own != np.roll(own, -1, 0)))
        self.count = int(self.names.max()) + 1

    def over(self, names, there):
        """More of them, by numbers none has yet."""
        self.names = np.where(there, np.where(names > 0, names + self.names.max(), 0), self.names)
