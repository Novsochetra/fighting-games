"""What is seen under the Ravine's rope bridge, between the stack and the rim (`ravine-rope-bridge.png` stands
before it): the side gorge going down in three ledges to the light at its mouth, a few stones come to rest on
them, between two near walls of the ground's own blocks, the one turned from the sun and the other to it.
"""
import numpy as np
from PIL import Image
from scipy import ndimage

from sp_layers_west_kit import image, rgba, strip, toned, turned
from sp_zone_ravine_arch import buttresses, ragged
from sp_zone_ravine_gorge import tile
from sp_zone_ravine_planes import planed
from sp_zone_ravine_stones import stone

WIDE, TALL = 66, 66
# the haze at the gorge's mouth from the bridge down, and the far wall that stands in it
AIR = [(0, (222, 218, 196)), (14, (232, 222, 194)), (27, (238, 224, 188)), (40, (240, 218, 172))]
FAR = [(236, 214, 178), (222, 194, 158), (212, 182, 146), (194, 164, 136)]
# a ledge's rock from a crack to what juts out of it, its lit lip, and its broken end in the shade
ROCK = np.array([(140, 94, 74), (182, 120, 82), (206, 144, 96), (222, 166, 112), (236, 194, 138)], float)
LIP, SIDE = np.array([252, 230, 182], float), np.array([[112, 116, 112], [90, 98, 102]], float)
HAZE = np.array([236, 216, 178], float)
# where the painting's sunlit cliff has the form of each ledge, and that form's steps from a crack up
CUTS, GREY = (9, 34, 66, 90), np.array([0.3, 0.59, 0.11])
# (its first row, the column it ends at, how much air before it, its form's column and row), the farthest first
LEDGES = [(10, 31, 0.4, (30, 96)), (20, 44, 0.2, (2, 92)), (37, 51, 0.03, (6, 112))]
# (left, foot row, width, height, air) of what fell and lies on them
FALLEN = [(20, 10, 8, 5, 0.34), (31, 20, 7, 5, 0.14), (17, 37, 5, 3, 0.0), (24, 37, 11, 7, 0.0)]
PLANKS = np.array([44, 62, 72], float)
# (stone, x, foot row, turned, upside down), the farthest first
WEST = [('plank', -23, 25, False, True), ('low', -20, 38, False, False), ('peak', -21, 54, True, False), ('crag', -24, 72, False, False)]
EAST = [('hump', 48, 17, True, True), ('block', 54, 36, False, False), ('low', 51, 50, True, False), ('peak', 48, 70, False, False)]


def through_air(tone, air):
    return tone + (HAZE - tone) * air


def mouth(values):
    """the light at its end, and the wall across it"""
    for row, colour in AIR:
        values[row:] = colour

    chance = np.random.default_rng(8)
    for first, last, end in ((3, 15, 51), (15, 20, 48), (20, 32, 47)):
        # each bed's end goes out in the scree at its foot
        ends = end + ragged(chance, TALL, 1, (2, 4)) - np.maximum(0, np.arange(TALL) - last + 5)
        lips, tones, clefts = buttresses(chance, last - first)
        for y in range(first - 1, last):
            for x in range(ends[y], WIDE):
                down = y - first - lips[x]
                if down >= 0:
                    values[y, x] = FAR[0 if down == 0 else 3 if down < clefts[x] else tones[x]]


def form_of(at):
    left, top = at
    light = tile()[0][top:, left:left + WIDE, :3] @ GREY
    light = ndimage.median_filter(light, size=2)
    steps = np.digitize(light, np.percentile(light, CUTS))

    return np.concatenate([steps, steps[::-1]])[:TALL]


def ledge(values, top, end, air, at):
    """its lip is lit, its face is the painted cliff's, and its end breaks off in steps that go out as it goes down"""
    chance = np.random.default_rng(top)
    form, lips = form_of(at), ragged(chance, WIDE, 1, (4, 11))
    ends = end + np.repeat(np.cumsum(chance.integers(0, 3, TALL // 3 + 2)), chance.integers(2, 5, TALL // 3 + 2))
    aside = np.repeat(chance.integers(3, 7, TALL // 4 + 1), 4)
    for y in range(top - 1, TALL):
        for x in range(min(WIDE, ends[y - top + 1])):
            down, beside = y - top - lips[x], ends[y - top + 1] - x
            if down < 0:
                continue

            # the lip throws its shade on the rows under it
            step = max(0, form[down, x] - (2 if down == 2 else 1 if down == 3 else 0))
            tone = SIDE[int(step < 2)] if beside <= aside[y - top + 1] and down > 1 else ROCK[step]
            tone = LIP if down == 0 or down == 1 and form[down, x] > 2 else tone
            values[y, x] = through_air(tone, air)


def fallen(values, left, foot, wide, tall, air):
    """one stone: lit on its top and left, its right side in the shade, its shadow at its foot"""
    for y in range(tall):
        first, last = (1, wide - 2) if y == 0 else (0, wide - 1 if y < tall // 2 else wide)
        for x in range(first, last):
            lit = y == 0 or x == first and y < tall - 1
            shaded = x >= wide - max(2, wide // 3) - (y > tall // 2)
            tone = LIP if lit else SIDE[int(y == tall - 1)] if shaded else ROCK[2 if y == tall - 1 else 3]
            values[foot - tall + y, left + x] = through_air(tone, air)

    values[foot, left + 1:left + wide + 2] = through_air(ROCK[0], air)


def beyond():
    values = np.zeros((TALL, WIDE, 3), float)
    mouth(values)
    for one in LEDGES:
        ledge(values, *one)
        for lying in FALLEN:
            if lying[1] == one[0]:
                fallen(values, *lying)

    return image(np.dstack([values, np.full((TALL, WIDE), 255.0)]))


def wall(stones, seed, lit):
    laid = []
    for i, (name, x, foot, over, hanging) in enumerate(stones):
        one = turned(stone(name)) if over else stone(name)
        one = one.transpose(Image.Transpose.FLIP_TOP_BOTTOM) if hanging else one
        one = planed(one, seed + i, arris=(0.96, 0.8) if lit else (-0.2, -0.2), cracks=((0.3, 0.6),))
        laid.append((toned(one, 0.84 if lit else 1.06, 0.9, (228, 226, 226)), x, foot))

    return strip(WIDE, laid, height=TALL)


def drop():
    out = beyond()
    out.alpha_composite(wall(WEST, 4, False))
    out.alpha_composite(wall(EAST, 9, True))
    values = rgba(out)
    # the planks' own shade across the top, its edge nowhere straight
    chance = np.random.default_rng(5)
    shade = 3 + np.repeat(chance.integers(0, 6, WIDE // 5 + 1), 5)[:WIDE]
    under = np.arange(TALL)[:, None] < shade[None]
    values[under, :3] = values[under, :3] * 0.6 + PLANKS * 0.4

    return image(values)
