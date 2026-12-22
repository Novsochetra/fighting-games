"""Where the first terrace has washed out beside its great vault: two blocks of it gone down to the flood, so
that the way is broken and has to be jumped. The vault's ring stands bare on one side, the landing hangs over
the hole on the other, and what fell lies in the water between them."""
import numpy as np

from pd_kit_matter import noise
from pd_kit_terrace import BRICK, PAVING
from pd_zone_terraces_fallen import greened, loose, soaked
from pd_zone_terraces_openings import broken
from pd_zone_terraces_wall import GROUND, shifted

# the first line of the flood
FLOOD = 200
# how far each bank stands into the hole, [rise, offset] from the picture's foot up: the landing's broken end
# is undercut, the terrace's leans on the pier of its vault
LANDING_ENDS = ((-56, 252), (-14, 250), (2, 245), (24, 243), (36, 247), (48, 248))
TERRACE_STARTS = ((-56, 262), (-6, 263), (14, 266), (30, 268), (40, 275), (56, 281), (64, 280))
BRICKS = ((253, 197, 11, 5, -18), (262, 199, 11, 5, 14), (257, 203, 12, 5, -4), (246, 202, 10, 5, 30))
STONES = ((259, 193, 9, 6, 32),)


def breached(wall, left, right, vault, seed=6):
    """The bricks between the two banks are gone, whole ones, but for the ring of the `vault` beside them."""
    keep_ring(wall, vault)
    up = GROUND - wall.row
    wander = noise((64, max(wall.height, 16)), (6, 7), seed)[:wall.height, :1] * 2
    ends, starts = (np.interp(up, *zip(*line)) for line in (LANDING_ENDS, TERRACE_STARTS))
    gone = (wall.x >= ends + wander) & (wall.x < starts + wander)
    broken(wall, gone & (wall.under >= 7), 0.5)
    hole = (wall.x >= left) & (wall.x < right)
    # no crumb hangs in the way he jumps
    wall.solid &= ~(hole & (up > 40))
    wall.stairs |= hole

    return wall


def keep_ring(wall, vault):
    """Its ring is one stone to `broken`, so that none of it goes with the wall."""
    middle, wide, spring, crown = vault
    across, up = wall.x + 0.5 - middle, GROUND - wall.row - 0.5 - spring

    def inside(by):
        return (across / (wide / 2 + by)) ** 2 + (np.maximum(up, 0) / (crown - spring + by)) ** 2 < 1

    wall.stone[inside(6) & ~inside(-5) & (up > 0)] = wall.stone.max() + 1


def banks(wall, left, right):
    """Once it is paved: the end of the paving on either side, the one turned to the light pale, and the bricks and
    the stone that lie at the bottom."""
    slab = (wall.under >= 0) & (wall.under < 7) & wall.solid
    wall.lay(slab & (wall.x == right), np.full(slab.shape, 5.4), PAVING)
    wall.darken(slab & (wall.x == left - 1), 0.5)
    corner = (wall.under == 0) & ((wall.x == right) | (wall.x == left - 1))
    wall.solid &= ~corner
    pixels = np.zeros((*wall.solid.shape, 4))
    for x, row, long, tall, turn in BRICKS:
        loose(pixels, (x - wall.left, row - wall.top), (long, tall), turn, BRICK, 3)
    for x, row, long, tall, turn in STONES:
        loose(pixels, (x - wall.left, row - wall.top), (long, tall), turn, PAVING, 3)
    greened(pixels, seed=9)
    soaked(pixels, FLOOD - wall.top)
    laid = pixels[..., 3] == 255
    wall.darken(shifted(laid, (2, 2)) & ~laid & wall.solid, 0.45)
    wall.rgb[laid], wall.solid[laid] = pixels[laid, :3], True

    return wall
