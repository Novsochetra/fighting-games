"""The raiders' cuts that the first hoist passes (sp_ride_hoist.py), hacked into the earth as the fall's are
(sp_ride_fall_kit.py) and none of them a framed picture on the wall: the stones it was cut through are its sides, one
timber or two still hold it, and the figs' roots have come over them. What each holds is found in no other:

washing  the raiders' cloths on a sagging line, a straw hat, and a pile folded on a chest
bricks   what the hoist goes up with, stacked and waiting, the boards before them down on one side
ropes    a coil on its peg and the mattocks, the beam over them slid off its post
"""
import numpy as np

import sp_ride_hollow as inside
from sp_layers_east import toned
from sp_layers_east_walls import beam, post
from sp_ride_fall_kit import board, dug, laid, limb
from sp_zone_dig_draw import LOG, lay, log
from sp_zone_dig_jars import folded, hat, hung
from sp_zone_dig_room_kit import numbers, pictured, stand
from sp_zone_dig_rooms import splintered

LINE = (124, 108, 80)
# the figs' roots here, as grey as the great one that comes down the way beside them
GREY = [(152, 150, 128), (128, 126, 106), (106, 104, 88), (78, 82, 74), (38, 50, 54)]
# boards that have been down here for a season, and a raw trunk in this shade
AGED, DIM = np.array([0.8, 0.78, 0.78, 1]), np.array([0.78, 0.8, 0.82, 1])


def begun(size, hollow, at):
    values = np.zeros((size[1], size[0], 4))
    laid(values, hollow, *at)

    return values


def prop(long, light=0.62):
    return numbers(toned(post(long).crop((3, 0, 14, long)), light))


def chest():
    out = np.zeros((9, 24, 4))
    out[...] = (*LOG[2], 255)
    out[0, :, :3], out[1:, ::6, :3], out[-1, :, :3], out[1:, -4:, :3] = LOG[4], LOG[1], LOG[0], (44, 46, 48)

    return out


def washing(size=(106, 96)):
    rng = np.random.default_rng(61)
    hollow, floor, way = dug(90, 60, 'brick', 21)
    # it sags between two pegs, and the cloths hang as low as it does where they are
    for x in range(8, 84):
        row = round(11 + 5 * (1 - ((x - 46) / 38) ** 2))
        if way[row, x]:
            hollow[row, x, :3], hollow[row + 1, x, :3] = LINE, inside.WALL_DARK

    for cloth, name, x, down in (((26, 14), 'red', 14, 14), ((19, 11), 'cream', 31, 16)):
        lay(hollow, hung(cloth, name, x), (down, x))

    lay(hollow, hat(17), (25, 45))
    stand(hollow, chest(), 52, floor)
    lay(hollow, folded(20, ('teal', 'ochre', 'red')), (floor - 20, 54))

    out = begun(size, hollow, (8, 9))
    laid(out, prop(58), 4, 11, 0.04)
    trunk, _ = log(92, 9, -3, rng)
    laid(out, trunk * DIM, 1, 0)
    limb(out, [(82, 20, 2.2), (72, 30, 1.7), (69, 44, 1.2), (73, 56, 0.6)], rng, GREY)
    limb(out, [(101, 0, 0.8), (96, 6, 3), (87, 13, 3.6), (80, 24, 3.2), (88, 40, 2.8), (92, 58, 2.4), (87, 76, 1.6), (90, 94, 0.6)], rng, GREY)

    return pictured(out)


def bricks(size=(100, 88)):
    rng = np.random.default_rng(62)
    hollow, floor, _ = dug(84, 52, 'stone', 33)
    stand(hollow, inside.dressed('di-bricks', (0, 0, 35, 25), 1.1), 32, floor)
    stand(hollow, inside.dressed('di-baskets', (3, 0, 17, 14), 1.16), 67, floor)
    out = begun(size, hollow, (8, 8))
    # what was nailed over it: two still up, one hung by its last nail, one down across the sill
    for x, long, wide, snapped, lean in ((11, 50, 8, (0, 3), 0), (20, 43, 7, (0, 8), 0.02), (31, 30, 7, (0, 7), -0.2)):
        laid(out, board(long, wide, rng, snapped) * AGED, x, 7, lean)

    fallen = np.rot90(board(46, 7, rng, (4, 5)) * AGED, 1)
    laid(out, fallen, 44, 55, 0.12, across=True)
    laid(out, splintered(numbers(toned(beam(70), 0.68)), rng), 2, 2, 0.04, across=True)
    limb(out, [(13, 27, 2), (6, 40, 1.6), (9, 54, 1.2), (5, 66, 0.6)], rng, GREY)
    limb(out, [(33, 0, 1), (27, 5, 3), (19, 13, 3.4), (13, 26, 3), (19, 43, 2.6), (16, 60, 2), (22, 76, 1.2), (19, 87, 0.6)], rng, GREY)

    return pictured(out)


def ropes(size=(78, 88)):
    rng = np.random.default_rng(63)
    hollow, floor, _ = dug(64, 56, 'brick', 9)
    lay(hollow, inside.coil(17, 27, inside.ROPE, inside.WALL_DARK).astype(float), (13, 12))

    hollow[10:13, 18:23] = (*inside.JAMB[0], 255)
    stand(hollow, inside.dressed('di-hoes', (0, 0, 32, 26), 0.96), 26, floor)
    out = begun(size, hollow, (6, 9))
    laid(out, prop(50), 60, 15, -0.03)

    # off its post at the left, where the earth has come down on it
    laid(out, numbers(toned(beam(72), 0.66)), 2, 12, -0.13, across=True)
    limb(out, [(48, 20, 1.8), (42, 30, 1.3), (43, 40, 0.6)], rng, GREY)
    limb(out, [(54, 0, 1), (49, 6, 2.8), (46, 14, 3), (53, 27, 2.8), (61, 42, 2.4), (57, 60, 1.8), (62, 78, 0.8)], rng, GREY)

    return pictured(out)


HOIST_CUTS = {'washing': washing, 'bricks': bricks, 'ropes': ropes}
