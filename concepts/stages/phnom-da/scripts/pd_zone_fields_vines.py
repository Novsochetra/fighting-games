"""What comes down over the dikes' edges: morning glory let down in single vines that stir with the wind,
bunches of root that reach the water, and the dark seep of the field's water down the clay."""
import numpy as np

from pd_kit_fields import CLAY, GRASS, ROOT
from pd_kit_matter import noise
from pd_zone_fields_tools import blank, picture

FLOWER = ((206, 190, 214), (150, 128, 168))
# each vine: how long, its seed, the rows a flower stands in
VINES = ((25, 3, (14,)), (34, 8, (9, 25)), (29, 21, ()), (15, 5, (10,)))
WIDE = 13


def dab(out, x, y, colour):
    if 0 <= y < out.shape[0] and 0 <= x < out.shape[1]:
        out[y, x] = (*(int(part) for part in colour), 255)


def vine(long, seed, flowers, sway):
    """One stem, a heart-shaped leaf to one side and then the other, smaller toward the tip; the wind takes
    the tip `sway` pixels to the right."""
    random = np.random.default_rng(seed)
    out = blank(WIDE, long + 3)
    side = 1
    for y in range(long):
        share = y / long
        x = round(5 + np.sin(y * 0.33 + seed) * 1.1 + sway * share ** 1.6)
        dab(out, x, y, GRASS[1])
        if y % 4 != 1:
            continue
        side, size = -side, 3 if share < 0.55 else 2
        lit = 4 if side < 0 else 3
        for i in range(1, size + 1):
            dab(out, x + side * i, y, GRASS[lit - (i == 1)])
            dab(out, x + side * i, y + 1, GRASS[max(1, lit - 2 + (random.random() < 0.3))])
        dab(out, x + side * 2, y + 2, GRASS[1])
        dab(out, x + side, y - 1, GRASS[min(5, lit + 1)])
    for y in flowers:
        x = round(5 + np.sin(y * 0.33 + seed) * 1.1 + sway * (y / long) ** 1.6)
        for dx, dy, tone in ((1, 0, 0), (2, 0, 0), (1, 1, 1), (2, 1, 1), (3, 0, 1)):
            dab(out, x + dx, y + dy, FLOWER[tone])

    return picture(out)


# each bunch: how wide, how long, how many roots, seed
CURTAINS = {'a': (24, 37, 9, 4), 'b': (17, 26, 6, 15)}


def curtain(width, long, count, seed):
    """A bunch of roots where the clay fell from round them: each let go at a height of its own, wandering,
    the middle ones longest and running together, a side root here and there; dark and wet at the tips."""
    random = np.random.default_rng(seed)
    out = blank(width, long)
    middle = width / 2
    for i in range(count):
        x = 2 + (width - 5) * (i + random.uniform(0.1, 0.9)) / count
        outer = abs(x - middle) / middle
        top, foot = int(random.integers(0, 4)), int(long * random.uniform(0.75, 1) * (1 - 0.62 * outer))
        tone, drift = int(random.integers(1, 4)), 0
        for y in range(top, foot):
            drift = np.clip(drift + random.normal(0, 0.12), -0.35, 0.35)
            x += drift + (middle - x) * 0.012
            wet = y > foot * 0.66
            dab(out, round(x), y, ROOT[max(0, tone - wet)])
            if outer < 0.45 and y < foot * 0.45:
                dab(out, round(x) + 1, y, ROOT[max(0, tone - 2)])
            if random.random() < 0.06:
                side = random.choice((-1, 1))
                for step in range(1, 4):
                    dab(out, round(x) + side * step, y + step, ROOT[max(0, tone - 1)])

    return picture(out)


def stirred(bunch, sway):
    """The bunch with its lower half taken to the right by the wind, its tips `sway` pixels."""
    pixels = np.asarray(bunch)
    out = blank(pixels.shape[1] + 2, len(pixels))
    for row, line in enumerate(pixels):
        shift = round(sway * max(0, row / len(pixels) - 0.25) / 0.75)
        out[row, shift:shift + len(line)] = line

    return picture(out)


# the seep's runs: column, first row, how long, how wide at its widest
RUNS = ((5, 3, 14, 2), (9, 0, 22, 4), (14, 2, 18, 3), (18, 5, 9, 2), (21, 1, 15, 2))


def seep(width=26, tall=25, seed=6):
    """Where the field's water comes through the clay: a wet crack under the turf, the clay under it washed
    dark in runs of every length with a thread of wet light down some, algae along their edges."""
    out = blank(width, tall)
    grain = noise((32, 32), (3, 6), seed)
    for x in range(2, width - 2):
        for y in range(round(1 + abs(np.sin(x * 0.7)) * 2)):
            dab(out, x, y, CLAY[1])
    for column, top, long, wide in RUNS:
        for y in range(top, top + long):
            share = (y - top) / long
            half = wide / 2 * (0.6 + 0.5 * np.sin(share * 2.6)) * (1 if share < 0.8 else 0.6)
            middle = column + np.sin(y * 0.35 + column) * 0.7
            for x in range(round(middle - half) - 1, round(middle + half) + 2):
                inside = abs(x - middle) <= half
                if inside or grain[y % 32, x % 32] > 0.3:
                    dab(out, x, y, CLAY[int(np.clip(round(3.3 - share * 1.6 + grain[y % 32, x % 32] * 0.9), 1, 4))] if inside else GRASS[1 + (y < top + 5)])

    return picture(out)


def vine_pieces():
    vines = {f'fields-vine-{i}-{sway}': vine(*spec, sway) for i, spec in enumerate(VINES) for sway in range(3)}
    curtains = {f'fields-curtain-{name}-{sway}': stirred(curtain(*spec), sway) for name, spec in CURTAINS.items() for sway in range(3)}

    return {**vines, **curtains, 'fields-seep': seep()}
