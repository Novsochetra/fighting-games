"""What a wall is dressed with: bands of sandstone, a foot of laterite, corner stones and buttresses."""
import numpy as np
from PIL import Image

from pd_art import BACKDROPS
from pd_kit_terrace import BRICK, PAVING
from pd_zone_terraces_wall import GOLD, GROUND, ZONE_LEFT

# the joint rows of the court's laterite, in its tile of 96
LATERITE_JOINTS = (7, 18, 31, 43, 55, 66, 80, 91)


def band(wall, left, right, rise, tall=4, gold=0, out=0):
    """A course of dressed sandstone, its top lit, a shadow under it."""
    mask = (wall.x >= left - out) & (wall.x < right + out) & (wall.row >= GROUND - rise) & (
        wall.row < GROUND - rise + tall) & (wall.solid | (out > 0))
    cuts, at = [], left - out
    while at < right + out:
        cuts.append(at)
        at += int(wall.random.integers(13, 23))
    stone = np.searchsorted(cuts, wall.x, 'right')
    own = wall.random.normal(0, 0.35, len(cuts) + 1)[stone]
    joint = np.isin(wall.x, cuts[1:])
    deep = wall.row - (GROUND - rise)
    tones = 3.9 + own - deep * 0.45 + np.where(deep == 0, 1.4, 0) + wall.random.normal(0, 0.3, mask.shape)
    tones = np.where(deep == tall - 1, 1.2, tones)
    wall.lay(mask, np.where(joint, 1.0, tones), PAVING)
    wall.solid |= mask
    if gold:
        wall.lay(mask & (deep == 0) & ~joint, np.full(mask.shape, 3), GOLD, gold)
    for by, alpha in ((0, 0.6), (1, 0.42), (2, 0.22)):
        wall.darken(wall.solid & (wall.row == GROUND - rise + tall + by) & (wall.x >= left) & (wall.x < right), alpha)


def base(wall, rise, bright=0.86):
    """Under `rise` the wall stands on big blocks of laterite, a step nearer than its brick."""
    tile = np.asarray(Image.open(BACKDROPS / 'fill-pd-court.png').convert('RGB')).astype(float)
    mask = wall.solid & (wall.row >= GROUND - rise)
    wall.blocks |= mask
    stone = tile[wall.row % tile.shape[0], (wall.x + ZONE_LEFT) % tile.shape[1]] * bright
    wall.rgb[mask] = stone[mask]
    top = mask & (wall.row == GROUND - rise)
    wall.lay(top, np.full(mask.shape, 5.2), BRICK, 0.8)
    wall.darken(wall.solid & (wall.row == GROUND - rise - 1), 0.45)


def quoins(wall, left):
    """The corner of a wall of great blocks: long ones and short in turn, a joint where each ends, its
    corner in the light."""
    course = np.searchsorted(LATERITE_JOINTS, wall.row % 96)
    joint = np.isin(wall.row % 96, LATERITE_JOINTS)
    ends = left + np.array((21, 11, 19, 12, 23, 10, 20, 13, 21))[course]
    wall.darken(wall.solid & (wall.x == ends), 0.6)
    wall.darken(wall.solid & ~joint & (wall.x < ends) & (wall.x > left + 2), 0.1, (232, 176, 112))
    for step, glow in enumerate((0.62, 0.3, 0.14)):
        wall.darken(wall.solid & ~joint & (wall.x == left + step), glow, (232, 176, 112))


def pilaster(wall, left, right, top, foot):
    """A buttress: its bricks nearer the light and toothed at both ends, long and short in turn, so that
    neither side is a ruled line; the long ones catch the light, and it throws a shade to its right."""
    course = wall.course()
    own = wall.random.uniform(0, 1, course.max() + 2)[course]
    from_x, to_x = left + (course % 2) * 3 + (own > 0.6), right - ((course + 1) % 2) * 3 - (own < 0.3)
    high = wall.solid & (wall.row >= GROUND - top) & (wall.row < GROUND - foot)
    mask = high & (wall.x >= from_x) & (wall.x < to_x)
    wall.rgb[mask] = np.minimum(wall.rgb[mask] * 1.1 + 5, 235)
    joint = wall.is_joint()
    wall.darken(mask & (wall.x == from_x) & ~joint, np.where(course % 2 == 0, 0.16 + own * 0.3, 0.1), (226, 158, 112))
    wall.lay(mask & (wall.x == to_x - 1), np.full(mask.shape, 0.8), BRICK, 0.75)
    for by in range(6):
        cast = high & (wall.x == to_x + by) & (wall.row >= GROUND - top + by + 2)
        wall.darken(cast, 0.5 - by * 0.07)
