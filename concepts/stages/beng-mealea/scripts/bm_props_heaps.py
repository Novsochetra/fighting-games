"""The heaps that look like cover and hide nobody: a stack of planks, two pillars. And a sack."""
import numpy as np

from bm_props_bits import beam
from bm_props_hides import rubble
from bm_props_matter import blank, lay, put
from bm_props_shapes import crack, ringed
from bm_props_wood import cloth, log
from bm_props_worn import chipped, overgrown, shouldered, stained, sunlit


# the stack's planks from the ground up: each one's first and last column. One of them has slid out
STACKED = ((3, 41), (6, 40), (4, 42), (0, 33), (6, 41), (3, 39), (7, 42))
DEEP, ROPED = 5, (13, 32)


def crib():
    """New planks laid flat on each other as they came from the saw, sawn ends to the left, tied in two places, and a
    corner of a sheet thrown over the top of them."""
    out = blank(42, 38)
    put(out, np.full((33, 27), 0.0), 'new_timber', 7, 4)
    for i, (left, right) in enumerate(STACKED):
        top = 38 - DEEP * (i + 1)
        put(out, log(right - left, DEEP + 1, 60 + i, base=0.5 + 0.05 * (i % 3), streak=0.24), 'new_timber', left, top)
        lay(out, sawn_end(i), left, top)
        crack(out.light, (left + 9 + (i * 11) % 17, top + 2), 2, i)

    out.light[37] = np.where(np.isnan(out.light[37]), np.nan, 0)
    for x in ROPED:
        tied(out, x)

    thrown_over(out)

    return shouldered(sunlit(out, 7, 0.4), 26, 9, 3, deep=2)


def sawn_end(seed):
    """A plank seen on its sawn end, a ring in it, and the dark of the side that goes back from it."""
    face = np.full((DEEP + 1, 5), 0.74)
    face[0], face[-1], face[:, 0], face[:, 4] = 0, 0, 0, 0.12
    face[1, 1:4], face[3, 1 + seed % 3] = 0.9, 0.42
    if seed % 2:
        face[2:4, 2] = 0.5

    return put(blank(5, DEEP + 1), face, 'new_timber')


def tied(out, x):
    """A rope down the front of the stack, in under each plank that stands out, its shade beside it."""
    for y in range(2, 37):
        if np.isnan(out.light[y, x]):
            continue

        out.light[y, x:x + 2], out.ink[y, x:x + 2] = ((0.9, 0.5), (0.6, 0.8), (0.3, 0.5))[y % 3], 'rope'
        out.light[y, x + 2] = min(out.light[y, x + 2], 0.2)


def thrown_over(out):
    """The sheet's corner: flat over the end of the top that is out of the day, its hem down aslant to the point
    it hangs by."""
    tops = [4, 3, 2, 1, 1, 1, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1, 1, 1, 1, 2]
    foots = [15, 18, 19, 18, 16, 15, 14, 13, 12, 12, 11, 10, 9, 9, 8, 7, 7, 6, 6, 5]
    put(out, ringed(cloth(tops, foots, 21, base=0.56, fold=0.2, every=4.5, lean=0.3)), 'tarp', 3, 0)


def sack(width, height, seed, ink='tarp', base=0.56):
    """A full sack lying on its side, slumped where it rests, its mouth's corner sticking out."""
    y, x = np.mgrid[0:height, 0:width]
    across, down = (x + 0.5) / width * 2 - 1, (y + 0.5) / height * 2 - 1
    sag = np.where(down > 0, 3.4, 2.1)
    inside = np.abs(across) ** sag + np.abs(down) ** sag <= 1
    random = np.random.default_rng(seed)
    crease = np.sin(across * 5 + down * 2 + random.uniform(0, 6)) * 0.05
    light = base - across * 0.18 - down * 0.24 + crease
    light = np.where(np.hypot(across + 0.35, (down + 0.35) * 1.4) < 0.4, light + 0.12, light)

    return put(blank(width, height), ringed(np.where(inside, np.clip(light, 0.16, 1), np.nan)), ink)


def pillar(out, foot, top, seed):
    """One square pillar off its feet: a base, a shaft in three stones, a capital, all on one lean."""
    foot, top = np.asarray(foot, float), np.asarray(top, float)
    at = lambda share: foot + (top - foot) * share
    for i, (start, end, thick) in enumerate(((0.1, 0.36, 11), (0.36, 0.6, 11), (0.6, 0.86, 11), (0, 0.11, 16), (0.86, 1, 16))):
        beam(out, at(start), at(end), thick, 'odd_stone' if i == 1 else 'stone', seed + i, base=0.56, streak=0.2)

    return out


def pillars():
    """Two pillars of the court: one still up, the other fallen against it over the blocks of both."""
    out = blank(48, 64)
    pillar(out, (12, 61), (15, 3), 97)
    rubble(out, [(17, 30, 15, 13), (14, 42, 21, 15), (31, 47, 12, 11)], 81, odd=(1,))
    pillar(out, (41, 61), (24, 7), 91)
    rubble(out, [(0, 53, 15, 11), (13, 54, 17, 10), (33, 53, 15, 11)], 87, odd=(1,))

    chipped(out, (7, 2, 4), (47, 53, 4), (0, 63, 3), seed=5)
    stained(stained(out, 10, 12, 18, 4), 27, 20, 14, 6)
    overgrown(out, (12, 31), (5, 6), 4)

    return shouldered(sunlit(out, 6), 0, 14, 5, deep=3)
