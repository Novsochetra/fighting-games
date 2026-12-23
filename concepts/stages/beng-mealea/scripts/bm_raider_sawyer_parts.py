"""The Sawyer's frame, his painted poses, and what he wears above the shoulders where it belongs on him."""
from bm_raider_inks import INKS
from bm_raider_kept import poses_of
from bm_raider_layers import moved, stacked
from bm_raider_rig import Stage
from bm_raider_sawyer_heads import AHEAD, HAT, KEY, SCARVES, TAILS

STAGE = Stage((160, 104), (72, 100), INKS['sawyer'])
SKIN = ('light', 'skin', 'skin_mid', 'skin_shade')


def pose(name):
    return STAGE.stood(poses_of('sawyer')[name])


def head(along=0, up=0, face=AHEAD, kind='rest'):
    """His head as it stands on the walking chest, and the ends of his krama behind it."""
    ends = STAGE.painted(TAILS[kind], -9, 54, KEY)

    return moved(stacked(ends, STAGE.painted(face, -6, 56, KEY)), along, up)


def scarf(along=0, up=0, blown='ahead'):
    return moved(STAGE.painted(SCARVES[blown], -6, 45, KEY), along, up)


def hat(along=0, up=0):
    return moved(STAGE.painted(HAT, -20, 52, KEY), along, up)
