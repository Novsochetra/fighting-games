"""The Thorn Bearer's hood, club and hurdle where they belong, and the one chest that leans into the hurdle as he
walks."""
import numpy as np

from bm_raider_hurdle import PIVOT, STARTS, hurdle, point_of
from bm_raider_kept import poses_of
from bm_raider_layers import moved, stacked
from bm_raider_thornman_cloth import STAGE, uncaned
from bm_raider_thornman_gear import CLUBS, MITT
from bm_raider_thornman_heads import AHEAD, KEY, TAILS

# his side of the hurdle stands this far ahead of his feet, and he holds it this far up
AHEAD_OF_HIM = 15
HOLD = 43


def pose(name):
    return STAGE.stood(poses_of('thornman')[name])


def head(along=0, up=0, face=AHEAD, tail='rest', late=0):
    """His head as it stands on the walking chest, and the ends of his krama behind it, still `late` rows higher as it
    sinks."""
    return moved(stacked(STAGE.painted(TAILS[tail], -3, 56 + late, KEY), STAGE.painted(face, 0, 61, KEY)), along, up)


def club(kind, along=0, up=0):
    return moved(STAGE.painted(CLUBS[kind], -16, 35, KEY), along, up)


def carried(along=0, up=0, tilt=0):
    """The hurdle before him, its foot moved and leaning `tilt` degrees back to him, or away if less than none."""
    off_floor = up + round(max(-STARTS[-1] * np.sin(np.radians(tilt)), 0))

    return STAGE.placed(hurdle(STAGE.inks, tilt), AHEAD_OF_HIM + along - PIVOT, off_floor + PIVOT - 1)


def rocking(along, by):
    """The hurdle upright before him, its foot where it stands and its top `by` pixels further: it gives at the rope
    he has it by, whose dark hides the step in the canes."""
    whole = carried(along)
    top = STAGE.box(-60, HOLD + 1, 80, 90)

    return stacked(STAGE.without(whole, top), (moved(STAGE.cut(whole, top), by, 0), False))


def without_club(layer):
    """The painted club out of a body whose belt stands as the walking one's: his own swings."""
    club_ = STAGE.area((-18, 21), (-12, 20), (0, 33), (0, 37), (-4, 37), (-18, 27))
    out = STAGE.without(layer, club_)
    skirt = club_ & STAGE.area((-10, 20), (-8, 26), (-4, 31), (4, 31), (0, 20))
    vest = club_ & STAGE.area((-8, 32), (-9, 38), (2, 38), (2, 32))
    belt = club_ & STAGE.box(-7, 31, 2, 32)
    for place, name in ((skirt, 'red_shade'), (vest, 'tan_shade'), (belt, 'line')):
        out[place] = STAGE.inks.at[name]

    return out


def walking_chest():
    """Vest, belt and the arm that holds the hurdle: `(chest, arm)`, without the hood."""
    layer = pose('wide')
    sleeve = STAGE.area((-5, 44), (-3, 50), (2, 50), (8, 48), (10, 46), (17, 47), (17, 36), (8, 36), (-3, 41))
    arm = uncaned(STAGE.cut(layer, sleeve))
    knot = STAGE.box(-12, 28, -7, 36) & np.isin(layer, [STAGE.inks.at[name] for name in ('red', 'red_shade')])
    chest = STAGE.without(STAGE.cut(layer, STAGE.box(-12, 31, 16, 56)), STAGE.box(3, 54, 16, 62), STAGE.box(8, 49, 16, 56), knot)

    return without_club(moved(uncaned(chest), -1, 0)), moved(arm, -1, 0)


def grip(along=0, up=0, tilt=0):
    """His fist round the hurdle's edge, over the rope, wherever that is once it leans."""
    x, y = point_of(tilt, HOLD)

    return STAGE.painted(MITT, AHEAD_OF_HIM + along + x - 1, up + y + 3, KEY)
