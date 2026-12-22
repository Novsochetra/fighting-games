"""The raiders' own cuts that the fall passes (sp_ride_fall.py), each hacked into the earth and shored in a way of its
own, none of them a framed picture on the wall: the stones it was cut through are its sides, its timbers have snapped or
sunk, and the figs' roots have come over them. Each holds one thing:

burst    boards a limb of the great root beside it has pushed out of its way
nailed   planks nailed across half of it; in the other somebody's mat, his cloth on a peg and his candle
kept     baskets of spoil under a beam that a root has taken hold of
stolen   blocks out of the temple, on their rollers, one post of its shoring gone
"""
import numpy as np

import sp_ride_hollow as inside
from sp_ride_fall_kit import board, dug, laid, limb
from sp_zone_dig_room_kit import numbers, pictured, stand
from sp_zone_dig_rooms import splintered
from sp_layers_east import toned
from sp_layers_east_walls import beam, post

# where the candle stands in `nailed`, from its left end and its top
CANDLE = (78, 53)
# a krama's threads: neither, one or both
CHECKS = [(190, 172, 138), (142, 92, 72), (104, 62, 54)]
# boards that have been down here for a season
AGED = np.array([0.8, 0.78, 0.78, 1])


def painted(timber, light, box=None):
    """a timber out of the zone's own painting, in this shade"""

    return numbers(toned(timber.crop(box) if box else timber, light))


def canvas(width, height, hollow, at):
    values = np.zeros((height, width, 4))
    laid(values, hollow, *at)

    return values


def burst(width=92, height=96):
    rng = np.random.default_rng(41)
    hollow, _, _ = dug(76, 62, 'stone', 12)
    out = canvas(width, height, hollow, (2, 4))
    for x, y, long, wide, snapped, lean in ((9, 9, 53, 8, (0, 3), 0), (18, 9, 44, 7, (0, 9), 0.02), (58, 38, 26, 8, (8, 2), 0.12), (47, 10, 15, 7, (0, 8), 0)):
        laid(out, board(long, wide, rng, snapped), x, y, lean)

    # the limb, out of the great root's side, and where it goes when it has found the wall again
    limb(out, [(58, 30, 3), (60, 45, 2.4), (54, 59, 1.9), (57, 72, 1.2), (53, 82, 0.6)], rng)
    limb(out, [(40, 47, 2.4), (28, 58, 1.9), (20, 70, 1.3), (22, 80, 0.6)], rng)
    limb(out, [(91, 6, 5.6), (84, 13, 6), (74, 19, 6), (60, 28, 5.4), (46, 39, 4.6), (37, 54, 4), (33, 70, 2.8), (36, 84, 1.8), (32, 95, 0.6)], rng)
    # the rail the boards were nailed to, snapped where it came through, and the board that still hangs from it
    laid(out, splintered(painted(beam(56), 0.72), rng), -2, 3, 0.05, across=True)
    laid(out, board(38, 7, rng, (0, 6)), 31, 9, -0.16)

    return pictured(out)


def krama():
    """a checked cloth hung up by its middle: drawn together at the peg, its two ends falling one lower than the other"""
    out = np.zeros((27, 15, 4))
    for y in range(27):
        half = min(7, 1 + y // 2)
        for x in range(7 - half, 8 + half):
            low = 27 if x < 7 else 21
            if y < low - (x * 5) % 3 and not (x == 7 and y > 9):
                fold = round((x - 7) * 7 / max(1, half))
                check = (fold % 4 == 0) + (y % 5 == 4)
                out[y, x] = (*CHECKS[min(2, check)], 255)
                if fold in (-3, 2, 6, 7):
                    out[y, x, :3] *= 0.66

    return out


def nailed_and_bare():
    """the cut, and the same before anything stood in it: where the two are alike its candle finds the wall"""
    rng = np.random.default_rng(23)
    hollow, floor, _ = dug(116, 58, 'brick', 7)
    out = canvas(128, 92, hollow, (6, 9))
    bare, foot = out.copy(), floor + 9
    laid(out, krama(), 90, 18)
    stand(out, inside.dressed('rd-roll', (0, 0, 27, 13), 1.1), 86, foot)
    # the brick the candle stands on
    out[foot - 3:foot + 1, CANDLE[0] - 3:CANDLE[0] + 5] = [[(*tone, 255)] * 8 for tone in ((156, 108, 78), (126, 84, 64), (112, 76, 60), (60, 54, 54))]
    # the planks lie one over another, no two of a length, the third sunk off its nail
    for y, long, x, lean in ((15, 62, 4, 0), (26, 54, 9, 0.02), (36, 66, 1, 0.09), (53, 58, 6, -0.02)):
        plank = board(long, 9, rng, (int(rng.integers(0, 3)), 5)) * AGED
        laid(out, np.rot90(plank, 1), x, y, lean, across=True)

    for at, x, long, lean in ((0, 9, 62, 0.03), (1, 53, 60, -0.04)):
        laid(out, painted(post(long + 10 * at), 0.62, (3 + at, 10 * at, 13, long + 10 * at)), x, 6, lean)

    laid(out, splintered(painted(beam(106), 0.7), rng), -1, 2, 0.03, across=True)
    limb(out, [(31, 24, 2), (22, 38, 1.6), (19, 54, 1.2), (22, 66, 0.6)], rng)
    limb(out, [(41, 0, 1), (37, 7, 2.8), (31, 18, 3), (36, 32, 2.8), (31, 48, 2.4), (34, 64, 1.8), (29, 82, 0.6)], rng)
    limb(out, [(103, 1, 1), (110, 7, 2.4), (114, 17, 2.6), (109, 33, 2.4), (116, 49, 2), (111, 65, 1.4), (115, 80, 0.6)], rng)

    return out, bare


def nailed():
    return pictured(nailed_and_bare()[0])


def by_the_candle():
    """in `nailed`, the wall its candle lights with nothing before it, and what stands before it, to the floor"""
    out, bare = nailed_and_bare()
    solid = out[..., 3] > 0
    alike = (out == bare).all(axis=2)
    solid[CANDLE[1] + 13:] = False

    return solid & alike, solid & ~alike


def kept(width=88, height=96):
    rng = np.random.default_rng(5)
    hollow, floor, _ = dug(72, 64, 'stone', 31)
    empty = hollow.copy()
    inside.baskets(hollow[:, :66], floor)

    # the wall behind is as pale as they are, so they are warmer than it
    woven = (hollow != empty).any(axis=2)
    hollow[woven, :3] *= (1.24, 1.02, 0.78)
    out = canvas(width, height, hollow, (8, 8))
    laid(out, painted(post(66), 0.62, (3, 0, 14, 66)), 3, 8, 0.05)

    # the other one snapped at the height of a man's knee, and what is left of it leans off
    laid(out, splintered(painted(post(42), 0.62, (3, 0, 14, 42)).transpose(1, 0, 2), rng).transpose(1, 0, 2), 70, 10, -0.04)
    laid(out, splintered(painted(beam(88), 0.66), rng), 0, 1, 0.045, across=True)
    limb(out, [(60, 16, 2.4), (48, 24, 1.8), (42, 36, 1.3), (45, 47, 0.6)], rng)
    limb(out, [(50, 0, 1), (57, 5, 3.2), (62, 12, 3.6), (57, 22, 3.2), (65, 38, 3), (72, 54, 2.6), (70, 72, 2), (75, 88, 1.2), (73, 95, 0.6)], rng)

    return pictured(out)


def stolen(width=70, height=80):
    rng = np.random.default_rng(9)
    hollow, floor, _ = dug(60, 54, 'brick', 18)
    stand(hollow, inside.dressed('di-lintels', (0, 0, 32, 30), 0.94), 13, floor)
    out = canvas(width, height, hollow, (5, 7))
    laid(out, painted(post(54), 0.62, (3, 0, 13, 54)), 4, 6, 0.03)
    laid(out, splintered(painted(beam(60), 0.66), rng), -1, 0, 0.06, across=True)
    limb(out, [(46, 20, 1.8), (56, 31, 1.4), (58, 44, 0.6)], rng)
    limb(out, [(38, 0, 0.8), (43, 5, 2.4), (45, 13, 2.8), (50, 26, 2.4), (47, 42, 2), (52, 58, 1.4), (49, 74, 0.6)], rng)

    return pictured(out)


CUTS = {'burst': burst, 'nailed': nailed, 'kept': kept, 'stolen': stolen}
