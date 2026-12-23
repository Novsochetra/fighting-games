"""Carved stones off the temple, petals only: a capital, column drums, a broken pedestal."""
import numpy as np

from bm_props_matter import blank, drawn, lay, put
from bm_props_parts import petals
from bm_props_roof import cracked
from bm_props_shapes import ringed, stone, turned
from bm_props_worn import bitten, chipped, overgrown, shouldered, slid, stained, sunlit

# a lotus petal standing up, cut by hand
PETAL = ('...kkk...', '..khhok..', '.khhhook.', 'khhhhoomk', 'khhhhoomk', 'khhhhoomk', 'khhhoommk', '.khhoomk.')
PETAL_TONES = dict(k=('stone', 0.14), h=('stone', 0.8), o=('stone', 0.6), m=('stone', 0.42))


def capital():
    """A column's capital come down on its head: the square slab under, the petals over it, and what is
    left of the shaft still on."""
    out = blank(30, 28)
    shaft = put(blank(15, 15), stone(15, 15, 5, base=0.58, wear=0), 'stone')
    line = np.interp(np.arange(15), (0, 3, 5, 8, 10, 14), (0, 0, 2, 2, 4, 5))
    lay(out, bitten(shaft, np.arange(15)[:, None] < line[None]), 7, 0)
    put(out, stone(19, 4, 7, base=0.6, wear=0), 'stone', 5, 11)
    for left in (0, 21, 5, 16, 10.5):
        lay(out, drawn(PETAL, PETAL_TONES), left, 13)

    put(out, stone(30, 8, 6, base=0.56, wear=2), 'stone', 0, 20)
    chipped(out, (29, 20, 3.4), (0, 27, 2), seed=5)
    stained(stained(out, 9, 4, 8, 4), 19, 21, 6, 3, 2)

    return overgrown(sunlit(out, 6, 0.4), (4, 23), (5, 3), 7)


def drums():
    """Two drums of a round column still one on the other, a third rolled off."""
    out = blank(44, 28)
    for i, (x, y, half, tall) in enumerate(((0, 14, 12, 14), (1, 0, 11, 15))):
        face = turned([half - 0.6, *[half] * (tall - 2), half - 0.6], 30 + i, base=0.56 - 0.03 * i, rough=0.14, tilt=0.12)
        put(out, face, ('stone', 'odd_stone')[i], x, y)

    chipped(out, (23, 0, 6), (0, 14, 3), seed=2)
    lay(out, roll(19, 33), 25, 28 - 19)
    stained(stained(out, 5, 2, 13, 4), 16, 16, 9, 8, 2)

    return shouldered(sunlit(out, 5, 0.4), 1, 13, 3, deep=3)


def roll(across, seed):
    """A drum on its rim: its round end, the socket that held it in the middle."""
    y, x = np.mgrid[0:across, 0:across]
    left, up = (x - (across - 1) / 2) / (across / 2), (y - (across - 1) / 2) / (across / 2)
    far = np.hypot(left, up)
    light = 0.6 - left * 0.12 - up * 0.2
    light = np.where(np.abs(far - 0.82) < 0.07, light - 0.2, light)
    light = np.where(far > 0.9, 0.5 - left * 0.3 - up * 0.3, light)
    light = np.where(np.maximum(np.abs(left), np.abs(up)) < 0.2, 0.14, light)
    light = np.where(far > 1.02, np.nan, np.clip(light, 0.14, 1))

    return put(blank(across, across), ringed(light), 'stone')


def pedestal():
    """The seat of something that is no longer here: its top slab slipped, a corner of it gone."""
    out = blank(32, 28)
    put(out, stone(22, 7, 43, base=0.42, wear=0), 'stone', 5, 16)
    lay(out, petals(26, 41), 3, 6)
    put(out, stone(32, 8, 44, base=0.54, wear=1), 'stone', 0, 20)
    chipped(out, (0, 20, 3), (31, 27, 4), (26, 16, 3), seed=9)
    top = put(blank(31, 7), stone(31, 7, 42, base=0.6, wear=1), 'stone')
    top.light[1, 11:21] = 0.3
    lay(out, slid(chipped(top, (30, 0, 6), seed=2), 1), 0, 0)
    stained(stained(cracked(out, ((9, 21, 6),), 7), 6, 1, 14, 3), 22, 7, 9, 6, 2)

    return shouldered(sunlit(out, 8), 1, 9, 5, deep=2)
