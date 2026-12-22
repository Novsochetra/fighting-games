"""The great tree's knoll on the far bank of the old canal: a clean cut through turf and beds of clay, held by roots
that fork again and again on their way down to the water. Light from the left; its last row is TOE rows under the
water's."""
import numpy as np

from pd_back_water_fields import tones
from pd_back_water_kit import picture_of
from pd_fx_tools import wavy
from pd_zone_canal_earth import CLAY, GRASS, earth, hanging, profile, wet_line
from pd_zone_canal_things import curve, drawn

ROOTS = tones('3a4440', '55594c', '74735f', 'a09c82')
TOE = 3
# the great tree's roots over its cut bank, each from under the turf down, and what forks off it: how thick it starts
HELD = [(((33, 8), (31, 14), (28, 20), (27, 31)), 3), (((31, 14), (24, 19), (20, 25), (18, 31)), 2),
        (((28, 21), (32, 26), (33, 32)), 2), (((48, 7), (49, 13), (46, 20), (47, 31)), 3), (((48, 14), (54, 20), (56, 31)), 2),
        (((46, 21), (41, 26), (40, 32)), 2), (((60, 13), (62, 18), (61, 24), (64, 31)), 1),
        (((76, 8), (74, 13), (77, 20), (76, 26), (79, 31)), 3), (((77, 20), (83, 24), (86, 31)), 2)]
# the clay's beds as the flood has cut them: the face's rows from the turf down, and each bed's tone
BEDS = [(0, 5), (3, 4), (8, 3), (12, 4), (14, 2), (19, 1), (22, 0)]


def undercut():
    """The great tree's knoll, 23 high, cut off clean by the water: a turf lip that juts over it, under it a
    lit face of clay in beds, and the roots that still hold it, the wash dark between their feet."""
    chance = np.random.default_rng(3)
    foot = 30
    pixels = drawn(112, foot + TOE)
    tops = profile(112, [(0, 3), (9, 8), (14, 19), (28, 22), (48, 23), (70, 22), (84, 19), (90, 9), (100, 7), (111, 4)], 5, 0.4)
    earth(pixels, tops, foot, 11)
    clay_face(pixels, (12, 88), tops, foot)
    lip(pixels, (11, 89), tops, foot, chance)
    for x, top, long in ((44, 12, 7), (48, 11, 4), (68, 13, 6)):
        hanging(pixels, x, top, long, chance)

    wet_line(pixels, foot, 21)
    for points, thick in HELD:
        gripping(pixels, points, thick)

    return picture_of(pixels)


def clay_face(pixels, span, tops, foot):
    """The beds uneven and a little broken, lighter toward the west, gullies slanting down them."""
    first, last = span
    beds = wavy((1, 112), 17, 1, 31)[0] * 1.4
    grain = wavy((32, 112), 9, 1.6, 33) * 0.55
    gully = wavy((32, 160), 3, 26, 37)
    for x in range(first, last):
        top = foot - tops[x] + 3
        west = np.interp(x, [first, first + 16, last - 34, last], [1.1, 0.35, 0, -1.2])
        for row in range(top, foot):
            down = row - top + beds[x]
            tone = next(tone for start, tone in reversed(BEDS) if down >= start or start == 0)
            tone += west + grain[row, x] - (gully[row, x + row // 3] > 0.7)
            pixels[row, x] = (*CLAY[int(np.clip(round(tone), 0, 5))], 255)


def lip(pixels, span, tops, foot, chance):
    """The turf over the cut, its shade under it, tufts of it hanging down."""
    for x in range(*span):
        top = foot - tops[x]
        hangs = 2 + (chance.random() < 0.34) * int(chance.integers(1, 5))
        for row in range(top, min(foot, top + hangs)):
            pixels[row, x] = (*GRASS[3 if row == top else 2 if row < top + hangs - 1 else 1], 255)
        if top + hangs < foot:
            pixels[top + hangs, x, :3] = pixels[top + hangs, x, :3] * 0.6


def gripping(pixels, points, thick):
    """A root over the face in the trunk's own dim tones, thinning as it goes: its left side lit, no edge drawn round
    it, only its soft shade on the clay beside it."""
    path = curve(points)
    for step, (x, row) in enumerate(path):
        share = step / len(path)
        wide = max(1, round(thick * (1 - 0.6 * share)))
        for across in range(wide + 1):
            column = x + across
            if not (0 <= row < pixels.shape[0] and column < pixels.shape[1]):
                continue

            if across == wide:
                pixels[row, column, :3] = pixels[row, column, :3] * 0.84
                continue

            pixels[row, column] = (*ROOTS[(3 if share < 0.3 else 2) if across == 0 else 1], 255)
