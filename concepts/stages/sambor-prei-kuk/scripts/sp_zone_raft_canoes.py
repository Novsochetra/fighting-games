"""The canoes that paddle after the Old Moat's ferry, whole, empty and broken: the teak hull of sp_zone_raft_hull.py
with its paddle and the water round it. Called by sp_rides.py (`boats`).
"""
import numpy as np
from PIL import Image

from sp_zone_raft_hull import HEIGHT, HULL, WATER, WIDTH, hull, ink, sheer
from sp_zone_raft_logs import FOAM, ROPE, WET, put

BLADE = [HULL[5], HULL[4], HULL[2]]


def steering(out):
    # over the stern, its blade in the water
    for y in range(6, WATER + 5):
        x = 13 - round((y - 6) * 0.42)
        for dx, tone in enumerate((ROPE[0], HULL[4])) if y < WATER - 3 else enumerate((*BLADE, HULL[1])):
            put(out, x + dx - (y >= WATER - 3), y, tone)

    for dx, tone in ((-1, ROPE[2]), (0, ROPE[0]), (1, ROPE[1]), (2, ROPE[2])):
        put(out, 9 + dx, sheer(9), tone)
        put(out, 9 + dx, sheer(9) + 1, ROPE[2])


def shipped(out):
    # the paddle laid down in the hull, its blade over the stern
    for x in range(3, 52):
        y = sheer(20) - 4 + round((x - 3) * 0.075)
        rows = range(-1, 2) if x < 14 else range(0, 1)
        for dy in rows:
            if y + dy < sheer(x):
                put(out, x, y + dy, BLADE[dy + 1] if x < 14 else ROPE[0] if x % 7 else ROPE[1])

        if y + 1 < sheer(x) and x >= 14:
            put(out, x, y + 1, HULL[3])


def runs(rng, start, end, open_from, open_to):
    """foam along a hull: runs of 2 to 11, gaps of 2 to 8, wide open amidships"""
    x = start
    while x < end:
        middle = open_from < x < open_to
        long = int(rng.integers(2, 6 if middle else 12))
        yield x, min(end, x + long)
        x += long + int(rng.integers(5, 12) if middle else rng.integers(2, 6))


def in_water(out, rng):
    # the hull under its own waterline, in broken level strokes
    for down in range(1, 5):
        x = 13 + down * 2 + int(rng.integers(0, 5))
        while x < 84 - down * 2:
            long = int(rng.integers(5, 15))
            for i in range(x, min(x + long, 84 - down * 2)):
                put(out, i, WATER + down, WET[(down + long) % 2])

            x += long + int(rng.integers(1, 3 + down * 3))

    for number, (x0, x1) in enumerate(runs(rng, 9, 90, 30, 66)):
        row = WATER + (1, 0, 1, 0, 0)[number % 5]
        for x in range(x0, x1):
            put(out, x, row, FOAM[0] if x > 70 or (x - x0) % 5 else FOAM[1])

        if x0 > 66 or number % 3 == 0:
            for x in range(x0 + 1, max(x0 + 1, x1 - 2)):
                put(out, x, row + 1, FOAM[1] if x > 74 else FOAM[2])

    # a lip of it at the stem
    for x, y in ((82, 32), (83, 32), (84, 32), (85, 33), (86, 33), (87, 34), (88, 34)):
        put(out, x, y, FOAM[0])


def canoe(crewed=True):
    """`crewed`: the paddle steers; without anybody it lies in the hull"""
    out = np.zeros((HEIGHT, WIDTH, 4), np.uint8)
    if not crewed:
        shipped(out)

    planked = hull()
    seen = planked[..., 3] > 0
    out[seen] = planked[seen]
    in_water(out, np.random.default_rng(3))
    if crewed:
        steering(out)

    return Image.fromarray(out, 'RGBA')


# the columns the wreck parts at, how far its broken ends have gone down and how steeply its halves stand up from there
BREAK, DOWN, STEEP = 50, 9, (0.19, 0.24)


def wreck():
    """broken in two over a rock, both ends up: each half its own planks, a column's drop at a time, splintered where
    it parted"""
    planked = hull()
    out = np.zeros((HEIGHT + 8, WIDTH, 4), np.uint8)
    splinters = (0, 3, 1, 4, 2, 0, 2, 5, 3, 1, 4, 1, 0, 3, 2)
    for x in range(WIDTH):
        aft = x < BREAK
        drop = DOWN - round(abs(x - BREAK) * STEEP[0 if aft else 1])
        for y in range(HEIGHT):
            torn = splinters[(y - sheer(x)) // 2 % len(splinters)]
            gone = BREAK - 1 - torn <= x if aft else x < BREAK + 5 - torn
            if planked[y, x, 3] and not gone:
                near = x >= BREAK - 4 - torn if aft else x < BREAK + 7 - torn
                out[y + drop, x] = (*ink(6), 255) if near and (y + x) % 3 == 0 else planked[y, x]

    return Image.fromarray(out, 'RGBA')


def wake():
    # drawn faint by the game (lake-water.js), so its lines are white: two arms opening behind the
    # stern, the churned water right behind it, and the lapping between them
    out = np.zeros((9, 84, 4), np.uint8)
    for x in range(84):
        spread = (83 - x) / 83 * 3.6
        for y in (4 - spread, 4 + spread):
            if (x + int(y) * 3) % 9 < 7:
                put(out, x, int(round(y)), FOAM[0] if x > 30 else FOAM[1])

        if x > 58 and x % 3:
            put(out, x, 4 + (x // 2) % 2 - (x % 5 == 0), FOAM[0])
        elif x % 7 < 3:
            put(out, x, 4, FOAM[2])

    return Image.fromarray(out, 'RGBA')


def inked(bird):
    # the egret seen against pale trees and sky: a blue-grey edge to its wings and body, the far wing a
    # solid grey, so nothing of what is behind seems to show through it
    values = bird.copy()
    for frame in range(values.shape[1] // 23):
        cell = values[:, frame * 23:(frame + 1) * 23]
        solid = cell[..., 3] > 0
        light = cell[..., :3].astype(float) @ (0.3, 0.59, 0.11)
        cell[solid & (light > 140) & (light < 190), :3] = (118, 128, 134)
        rim = solid & ~(np.roll(solid, -1, 0) & np.roll(solid, 1, 1) & np.roll(solid, -1, 1))
        cell[rim & (light < 235), :3] = (106, 128, 146)

    return values
