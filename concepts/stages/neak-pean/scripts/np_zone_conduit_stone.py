"""All the stone of the Conduit's road in one picture, `dress/cz-stone`: floors, vault and the mouths of
the old drain, painted stones laid where the road has its ground and its roof, in the zone's own light.
"""
import numpy as np
from PIL import Image

from np_zone_conduit_break import broken_through
from np_zone_conduit_cells import few
from np_zone_conduit_drains import drains
from np_zone_conduit_floor import floor, laid
from np_zone_conduit_ground import FROM, TALL, TO, stone
from np_zone_conduit_tone import day, toned
from np_zone_conduit_vault import base, vault

# the picture's columns on the road
LEFT, RIGHT = -48, 1156
COLOURS = 192
# what light the stone has of its own, by the rows it lies under a floor or up over the vault's edge
UNDER_FLOOR = ([0, 3, 6, 18, 34, 64], [0.62, 0.52, 0.42, 0.34, 0.27, 0.18])
OVER_VAULT = ([0, 12, 34, 80], [0.36, 0.3, 0.2, 0.12])
OF_DAY = 0.5
BASE_LIGHT = 0.02


def blank():
    return np.zeros((TALL, TO - FROM, 4), np.uint8)


def rows_from_edge(mask, down):
    """How many rows of `mask` lie between each pixel and its edge, above it (`down`) or below."""
    lines = mask if down else mask[::-1]
    out = np.zeros(mask.shape, int)
    run = np.zeros(mask.shape[1], int)
    for row, line in enumerate(lines):
        run = np.where(line, run + 1, 0)
        out[row] = run

    return out if down else out[::-1]


def floors():
    ground, _, hollow = stone()
    canvas = blank()
    floor(canvas)
    drains(canvas)
    under = rows_from_edge(ground | hollow, True)

    return toned(canvas, np.interp(under, *UNDER_FLOOR) + day() * OF_DAY * np.interp(under, [0, 40], [1, 0.5]))


def roofs():
    _, roof, _ = stone()
    back = toned(base(roof), BASE_LIGHT)
    canvas = blank()
    vault(canvas)
    # no wall but where a stone of the vault carries it
    carried = canvas[..., 3] > 0
    for row in range(TALL - 2, -1, -1):
        carried[row] |= carried[row + 1] & (back[row, :, 3] > 0)

    back[~carried] = 0
    over = rows_from_edge(canvas[..., 3] > 0, False)
    front = toned(canvas, np.interp(over, *OVER_VAULT) + day() * OF_DAY)
    behind = broken_through()
    laid(behind, back, FROM, 0)
    laid(behind, front, FROM, 0)

    return behind


def picture():
    canvas = floors()
    laid(canvas, roofs(), FROM, 0)

    return Image.fromarray(few(canvas[:, LEFT - FROM:RIGHT - FROM], COLOURS))


def crown(over=40):
    """The vault's uppermost courses, over the screen's top, ragged where the painting's own roof ends: what
    the hoist's shaft comes down onto (np_rides_hoist.py). Its first column is the offset LEFT."""
    canvas = np.zeros((TALL + over, TO - FROM, 4), np.uint8)
    vault(canvas, over)
    lit = toned(canvas[:over], OVER_VAULT[1][-1])

    return Image.fromarray(few(lit[:, LEFT - FROM:RIGHT - FROM], COLOURS))


def build():
    return {'cz-stone': picture()}
