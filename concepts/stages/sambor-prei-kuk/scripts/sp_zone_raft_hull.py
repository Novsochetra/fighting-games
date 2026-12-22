"""The raiders' teak canoe, drawn plank by plank on the world's pixels: a gunwale that sweeps up into the stem, three
strakes with their seams, lashings where the thwarts lie, the water broken along it. Its deck is 4 rows under the
gunwale, so whoever rides in it stands inside, drawn before the hull
(`inside` in src/data/boats.js). Called by sp_zone_raft_canoes.py.

The rows match `spCanoe` there: deck from column 10, its row 21, the waterline 12 under it.
"""
import numpy as np

from sp_zone_raft_logs import ROPE, put

WIDTH, HEIGHT, WATER = 96, 40, 33
# deep teal to the sun on oiled wood
HULL = [(20, 44, 56), (36, 54, 62), (66, 50, 46), (96, 60, 42), (126, 78, 48), (158, 104, 62), (194, 142, 88), (230, 190, 128)]
STRAKES = 3
STEM = 88


def sheer(x):
    """the gunwale's row: level amidships, up a little to the stern and in a long sweep to the stem"""
    aft, fore = max(0, 22 - x) / 22, max(0, x - 58) / (STEM - 58)

    return round(17 - 3 * aft ** 1.8 - 8 * fore ** 1.9)


def ends(y):
    """the hull's first and last column on a row: both ends come in under the turn of the bilge"""
    down = np.clip((y - 13) / (WATER - 13), 0, 1)

    return round(2 + 11 * down ** 1.7), round(92 - 10 * down ** 1.8)


def ink(tone):
    return HULL[int(np.clip(round(tone), 0, len(HULL) - 1))]


def grain(rng, strake):
    # long strokes along a plank, a tone up or down, no two of a length
    line = np.zeros(WIDTH)
    x = -int(rng.integers(0, 6))
    while x < WIDTH:
        long = int(rng.integers(5, 15))
        line[max(0, x):x + long] = rng.choice((0, 0, 0.55, -0.6)) * (0.8 if strake else 1)
        x += long + int(rng.integers(1, 5))

    return line


def planks(out, rng):
    lines = [[grain(rng, strake) for _ in range(5)] for strake in range(STRAKES)]
    butts = {0: (37,), 1: (61, 24), 2: (47,)}
    for x in range(WIDTH):
        top = sheer(x) + 3
        # the sun stands over the stern: the bow turns out of it
        turn = 0.35 - 1.1 * max(0, (x - 60) / 32) ** 1.5
        for y in range(top, WATER + 1):
            first, last = ends(y)
            if not first <= x <= last:
                continue

            deep = (y - top) / (WATER + 1 - top) * STRAKES
            strake = min(STRAKES - 1, int(deep))
            above = min(STRAKES - 1, int((y - 1 - top) / (WATER + 1 - top) * STRAKES)) if y > top else -1
            within = y - top - round(strake * (WATER + 1 - top) / STRAKES)
            tone = 4.1 - 1.2 * strake + turn + lines[strake][min(4, max(0, within))][x]
            if above != strake and strake:
                tone = 1.2 if (x * 7 + strake * 5) % 13 else 2.6
            elif within <= 1:
                tone += 0.9

            if x in butts[strake] or x == first or x == last:
                tone = min(tone, 2.2 - strake * 0.6) if x != first else tone + 0.4

            put(out, x, y, ink(tone))


def gunwale(out):
    for x in range(1, STEM + 2):
        top = sheer(x)
        worn = (x * 5) % 17 in (3, 4) or (x * 3) % 29 == 7
        fore = 1 if x > 76 else 0
        put(out, x, top, ink((6 if worn else 7) - fore))
        put(out, x, top + 1, ink(5 - fore))
        put(out, x, top + 2, ink(2 if x % 9 else 3))

    for y in range(sheer(1), sheer(1) + 4):
        put(out, 1, y, ink(3))


def stem(out):
    # the plank ends are let into it; it stands up over them, its head notched for the mooring rope
    for y in range(3, 24):
        left = STEM + round(3 * np.sin(max(0, 24 - y) / 24 * 1.5)) - (y < 6)
        wide = 5 if y < 6 else 4
        for dx in range(wide):
            tone = (6.4, 5, 3.4, 1.4, 0.6)[dx] - (y > 14) * 0.7
            put(out, left + dx, y, ink(7 if y == 3 and dx < 3 else tone))

    for dx, tone in enumerate((ROPE[0], ROPE[1], ROPE[1], ROPE[2])):
        for y in (8, 9):
            put(out, STEM + 2 + dx, y + (dx > 1), tone if y == 8 else ROPE[2])


def lashings(out):
    for x in (30, 63):
        top = sheer(x)
        for dx in range(3):
            for dy in range(4):
                put(out, x + dx, top + dy, ROPE[(dx + dy) % 2 + (dy == 3)])

            put(out, x + dx, top + 4, ink(1))


def hull():
    """the canoe itself, without its paddle or the water round it"""
    out = np.zeros((HEIGHT, WIDTH, 4), np.uint8)
    planks(out, np.random.default_rng(6))
    stem(out)
    gunwale(out)
    lashings(out)

    return out
