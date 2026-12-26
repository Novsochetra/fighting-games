"""The two places in the paving where the False Naga's drones have carried a pedestal off, into
`assets/sprites/fx/isleBreach.png`: four beats for the left end, then four for the right. All of it is the torn stone of `chatgpt/rework/i-holes.png`, painted by
the same hand and at the same size as the paving: the course behind in the shade, its top still level to
walk on, the wet wall under it, the stubs of the broken course and the blocks that fell. Only the wet that
runs down the slime is light by code. It brings no water of its own: the lake past the corner is the scene's,
whose light changes in the fight.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_zone_island_breach.py
"""
from functools import lru_cache

import numpy as np
from PIL import Image

from np_art import GAME, graded
from np_fit import onto, palette_of
from np_zone_island_kit import blank, picture_of, values_of
from np_zone_island_masonry import torn_ends
from np_zone_island_stone import TOP, WIDE
from np_zone_island_tree import roots

BEATS = 4
# a frame in world pixels, and where in it the middle of the lost pedestal and the paving's top are
FRAME, MIDDLE, OVER = (52, 40), 26, 3
MIDDLES = (14, 186)
# the course behind, and the wet wall under it, out of the noon
CORE, WET = (0.9, 0.9, 0.88), (0.8, 0.85, 0.9)
# for each end, from the back to the front: which painting, its box there, where it lies, its light
LEFT_END = [
    ('left torn', (20, 20, 46, 42), (0, 141), WET), ('left torn', (20, 20, 46, 42), (16, 141), WET),
    ('left cracked', (10, 0, 48, 7), (0, 136), CORE),
    ('left torn', (22, 3, 50, 30), (8, 139), None), ('left torn', (0, 43, 40, 55), (0, 148), None),
]
RIGHT_END = [
    ('right torn', (44, 26, 76, 44), (168, 141), WET), ('right cracked', (47, 0, 79, 7), (168, 136), CORE),
    ('right torn', (52, 9, 76, 30), (166, 141), None), ('right torn', (58, 39, 81, 55), (173, 144), None),
]
# (column, first row, last) of the wet that runs down under each end, and its light
RUNS = [[(9, 161, 170), (17, 160, 168)], [(181, 160, 171), (188, 161, 172), (194, 160, 169)]]
GLINT = np.array((214, 240, 224, 255))
# an effect of a boss has 32 colours at most (test/regression/bugs/boss-art-pixel-art.test.js): with the glint
STONES = 31


def runs(out, side, beat):
    """A glint three pixels long going down each run of wet, one after the other."""
    values = values_of(out)
    for i, (x, top, foot) in enumerate(RUNS[side]):
        head = top + ((beat + i) % BEATS) * 3
        values[head:min(head + 2, foot), x] = GLINT

    return picture_of(values)


def torn(side):
    """What stands and lies at a torn end, on a clear screen."""
    out = blank(WIDE)
    for name, box, place, light in (LEFT_END, RIGHT_END)[side]:
        part = torn_ends()[name].crop(box)
        out.alpha_composite(graded(part, light) if light else part, place)

    return out


@lru_cache(maxsize=None)
def folded():
    """Both torn ends in one small palette."""
    ends = [torn(side) for side in range(2)]
    stones = palette_of(ends, STONES)

    return [onto(end, stones) for end in ends]


def breach(side, beat):
    out = folded()[side].copy()
    values = values_of(runs(out, side, beat))
    values[values_of(roots())[..., 3] > 0] = 0
    wide, tall = FRAME
    padded = np.pad(values, ((0, 0), (MIDDLE, MIDDLE), (0, 0)))

    return picture_of(padded[TOP - OVER:TOP - OVER + tall, MIDDLES[side]:MIDDLES[side] + wide])


def build():
    wide, tall = FRAME
    strip = Image.new('RGBA', (wide * BEATS * 2, tall))
    for side in range(2):
        for beat in range(BEATS):
            strip.paste(breach(side, beat), ((side * BEATS + beat) * wide, 0))

    strip.resize((strip.width * 2, strip.height * 2), 0).save(GAME / 'sprites/fx/isleBreach.png', optimize=True)


if __name__ == '__main__':
    build()
