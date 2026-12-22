"""The raiders' openings with nobody's lamp in them, as the fall, the second hoist and the Gallery pass them
(sp_ride_fall.py, sp_zone_terrace_shaft.py, sp_layers_east_gallery.py). A lit booth is seen three times on the whole way; each of
these is dug and shored in a way of its own, and holds a thing of its own:

fallen   its roof has come in: the beam broken, earth and stone out over the sill and down the wall
jars     a low cut under one raw log, clay jars stacked on a plank
roost    a small one long empty, a board across it, a dove asleep on her straw
"""
import numpy as np

from sp_layers_east import toned
from sp_layers_east_walls import beam, post
from sp_zone_dig_draw import LOG, lay, log
from sp_zone_dig_heap import bats, fresh
from sp_zone_dig_jars import CLAY, GLAZE, ROUND, TALL, jar, sleeper
from sp_zone_dig_room_kit import numbers, pictured, plank, ragged_rim, room, shored, stand


def jars(width, height):
    values, floor = room(width, height, 'stone', 7)
    shelf = floor - 23
    plank(values, 30, width - 8, shelf)
    for size, tones, shape, lid, x in (((14, 13), CLAY, ROUND, None, 34), ((16, 11), GLAZE, TALL, 'cream', 49), ((12, 13), CLAY, ROUND, 'red', 61)):
        stand(values, jar(size, tones, shape, lid), x, shelf - 1)

    for size, tones, shape, lid, x in (((21, 19), CLAY, ROUND, None, 9), ((17, 17), GLAZE, ROUND, None, 31), ((18, 16), CLAY, TALL, 'ochre', 50)):
        stand(values, jar(size, tones, shape, lid), x, floor)

    # a third on the two of the row, and a dipper left on the big one
    stand(values, jar((13, 14), CLAY, ROUND, 'cream'), 20, floor - 18)
    ragged_rim(values, 4)
    trunk, _ = log(width - 5, 8, 2, np.random.default_rng(5))
    lay(values, trunk * np.array([0.8, 0.84, 0.86, 1]), (-7, -4))

    return pictured(values)


def fallen(width, height, spill=16):
    """`spill` is how far its earth has run down the wall under it."""
    values, floor = room(width - 22, height - 6, 'stone', 5, 0.62)
    random = np.random.default_rng(31)
    out = np.zeros((height + spill, width, 4))
    lay(out, values, (6, 11))
    lay(out, numbers(toned(post(height - 4), 0.6).crop((3, 0, 14, height - 4))), (4, 1))

    # the roof's own earth, down from the right in a slope and out over the sill
    xs = np.arange(width)
    slope = np.interp(xs, [0, 10, 24, 46, 66, 78, width], [height + 4, height - 3, height - 13, 34, 16, 5, 3])
    slope += np.repeat(random.integers(-2, 3, width // 3 + 1), 3)[:width]

    foot = np.interp(xs, [0, 12, 30, 50, 70, width - 1], [height + 2, height + 3, height + spill - 3, height + spill - 1, height + 6, height + 1])
    foot -= np.repeat(random.integers(0, 4, width // 4 + 1), 4)[:width]
    rows = np.arange(height + spill)[:, None]

    # its right side is the wall it came out of, stone by stone
    ends = width - np.repeat(random.integers(0, 9, (height + spill) // 5 + 1), 5)[:height + spill, None]
    shape = (rows >= slope[None]) & (rows < foot[None]) & (xs[None] < ends)
    earth = fresh(shape, (100, 300))
    bats(earth, shape, random, 12)
    earth[..., :3] *= np.linspace(0.84, 1.1, height + spill)[:, None, None]

    lay(out, earth, (0, 0))
    broken(out, width, height, random)

    return pictured(out)


def broken(out, width, height, random):
    """The beam gone in the middle, its right half down in the earth, and the post it stood on pushed out."""
    whole = numbers(toned(beam(width), 0.66))
    lay(out, splintered(whole[:, :width // 2 - 2], random), (0, 0))

    fell, _ = log(38, 9, 38, random)
    lay(out, fell * np.array([0.72, 0.74, 0.76, 1]), (14, width // 2 - 1))

    prop, _ = log(34, 8, 74, random)
    lay(out, prop * np.array([0.6, 0.63, 0.66, 1]), (height - 38, width - 22))

    # half a hoe's shaft out of the heap
    for i in range(17):
        y, x = height - 12 - i, 26 + i // 2
        out[y, x], out[y, x + 1] = (*LOG[4], 255), (*LOG[2], 255)


def splintered(piece, random):
    """Its right end snapped: splinters of unlike length, the raw wood pale at their tips."""
    out = piece.copy()
    height, width = out.shape[:2]
    for y in range(height):
        lost = int(random.integers(0, 9))
        out[y, width - lost:] = 0
        if out[y, width - lost - 1, 3]:
            out[y, width - lost - 3:width - lost, :3] = LOG[4] if y % 3 else LOG[3]

    return out


def roost(width, height):
    values, floor = room(width - 22, height - 5, 'stone', 15, 0.86)
    lay(values, sleeper(), (floor - 13, 3))
    out = shored(values, width, height, (2, 0))
    board, _ = log(width - 12, 5, 24, np.random.default_rng(8))
    board = board[:, ::-1] * np.array([0.74, 0.76, 0.8, 1])
    lay(out, board, (3, 3))

    return pictured(out)


ROOMS = {'fallen': fallen, 'jars': jars, 'roost': roost}
