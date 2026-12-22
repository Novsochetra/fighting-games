"""The Moat's still water and what it gives back (`sp_zone_moat_water.py` puts the strips together): the water in
three depths that run into each other in dashes, every pier, arch and wall upside down in it in broken streaks. No
streak starts or stops where the one over it does, so nothing in the water ends on an upright line."""
import numpy as np

from sp_zone_moat_lib import WATER, rgb

HEIGHT = 24
GIVEN_BACK = {
    'pier': ['#492c2f', '#3a2a30', '#5c302f'], 'under': [WATER[2], WATER[1], WATER[5]],
    'heap': ['#2b3e47', '#3a2a30', '#4d4c41'], 'vault': [WATER[1], WATER[0], WATER[2]],
    'quay': ['#23343b', '#2b3e47', '#3a2a30'],
}
# light things first, so the dark of a pier runs out into them
ORDER = ['under', 'vault', 'heap', 'quay', 'pier']
# how far a streak may run past the side of what it gives back
STRAY = {'under': 12, 'vault': 14, 'heap': 9, 'quay': 10, 'pier': 7}
DEPTHS = [(0, WATER[3]), (6, WATER[2]), (14, WATER[1])]


def dash(values, row, span, tone):
    left, right = max(0, span[0]), max(0, span[1])
    if 0 <= row < values.shape[0]:
        values[row, left:right] = (*rgb(tone), 255)


def body(width, rng):
    """each depth's upper edge breaks up over five rows, in runs as long as the ripples over it"""
    values = np.zeros((HEIGHT, width, 4))
    values[...] = (*rgb(WATER[3]), 255)
    for top, tone in DEPTHS[1:]:
        values[top + 3:] = (*rgb(tone), 255)
        for i, row in enumerate(range(top - 2, top + 3)):
            x = -int(rng.integers(0, 12))
            while x < width:
                full, bare = int(rng.integers(3, 8 + i * 5)), int(rng.integers(3, 26 - i * 5))
                dash(values, row, (x, x + full), tone)
                x += full + bare

    return values


def sky_in_it(values, clear, rng):
    """a few pale streaks low in the open spans, where the water gives the sky back"""
    for left, right in clear:
        for row in range(8, HEIGHT - 1, 2):
            x = left + int(rng.integers(-4, 24))
            while x < right:
                long = int(rng.integers(3, 11))
                dash(values, row, (x, min(right + 6, x + long)), WATER[4] if row < 15 else WATER[3])
                x += long + int(rng.integers(12, 40))


def streaks(values, span, kind, rng):
    left, right = span
    tones, stray = GIVEN_BACK[kind], STRAY[kind]
    for row in range(3, HEIGHT):
        fade = row / HEIGHT
        x, stop = left + 2 - int(rng.triangular(0, 2, stray)), right - 2 + int(rng.triangular(0, 2, stray))
        while x < stop:
            long = min(int(rng.integers(3, 13)), stop - x)
            if rng.random() > 0.2 + fade * 0.55:
                dash(values, row, (x, x + long), tones[0 if rng.random() < 0.72 else 1 + row % 2])

            x += long + int(rng.integers(1, 4 + int(fade * 8)))


def given_back(values, stands, origin, rng):
    for kind in ORDER:
        for left, right, one in stands:
            if one == kind:
                streaks(values, (left - origin, right - origin), kind, rng)


# where a shore's sill stands in the water: its foot's x, and how far the mud it stirred up reaches either side
MUD = ['#4a4438', '#5c5444', '#3c4a48']


def shore_foot(water, middle, wide, seed):
    """the water once more over a sill, whole in the middle and thinned out by dashes to its ends; the mud it
    was driven into, the pole's own broken streak and a ripple or two round it"""
    rng = np.random.default_rng(seed)
    out = np.zeros((*water.shape[:2], 4))[:, :wide]
    left = middle - wide // 2
    for row in range(3, out.shape[0]):
        x = int(rng.integers(0, 9)) + max(0, row - 14)
        stop = wide - int(rng.integers(0, 9)) - max(0, row - 14)
        out[row, x:stop] = water[row, left + x:left + stop]

    for row, reach in ((6, 13), (7, 11), (8, 14), (10, 8), (12, 5)):
        x = wide // 2 - reach + int(rng.integers(-2, 3))
        while x < wide // 2 + reach:
            long = int(rng.integers(3, 8))
            if rng.random() < 0.6:
                dash(out, row, (x, x + long), MUD[int(rng.integers(0, 3))])

            x += long + int(rng.integers(2, 5))

    for row in range(7, out.shape[0] - 3):
        if rng.random() < 0.7 - row * 0.012:
            x = wide // 2 - 3 - row // 2 + int(rng.integers(-2, 3))
            dash(out, row, (x, x + int(rng.integers(2, 6))), '#6a5a44' if row < 15 else '#4a4c44')

    for row, x, long in ((4, -12, 8), (4, 3, 11), (5, -19, 5), (6, 12, 7), (9, -16, 6)):
        dash(out, row, (wide // 2 + x, wide // 2 + x + long), WATER[6] if row < 6 else WATER[5])

    return out
