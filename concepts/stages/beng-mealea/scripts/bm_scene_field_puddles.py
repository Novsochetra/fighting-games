"""Last night's rain in the paving of the Rubble Field, seen edge on: two rows of water that stand level with the walk
line in a hollow of the stone, its rim a little over them on both sides, and one thin wet streak where it finds its way
down the face. No two are as long as each other."""
import numpy as np
from PIL import Image

from bm_inks import LAMP, WATERS
from bm_kit_matter import noise
from bm_scene_field_bed import FALLEN
from bm_scene_field_tones import NEAR_LEAF

WATER = np.asarray(WATERS['water_moat'], float)
# the row of the walk line in the picture, and how far down the streak may go
LINE, TALL = 1, 14
# rows of the hollow under the water: its shade in the stone
RIM = 4
# each: how much water, the seed of its rims, (the streak's column, how long it is), the light that lies in it as (its
# column, its ramp)
PUDDLES = {19: (5, (15, 11), (4, LAMP)), 15: (9, (3, 8), (10, WATER))}
BEATS = 3


def spot(out, x, y, colour):
    out[y, x, :3], out[y, x, 3] = colour, 255


def rims(out, wide, seed):
    """The stone to both sides, worn round toward the water, and the hollow's dark under it."""
    uneven = np.round(noise((max(16, wide + 2 * RIM), 16), (6, 16), seed)[0]).astype(int)
    for side, step in ((RIM - 1, -1), (RIM + wide, 1)):
        for i in range(RIM):
            x = side + step * i
            top = LINE - 1 if i < 3 else LINE
            spot(out, x, top, FALLEN[6 if step > 0 else 5])
            spot(out, x, top + 1, FALLEN[4 if step > 0 else 3])
            if i == 0:
                spot(out, x, LINE + 1, FALLEN[1])

    for x in range(RIM, RIM + wide):
        under = LINE + 2
        spot(out, x, under, FALLEN[1])
        if 2 < x - RIM < wide - 3 and uneven[x] > 0:
            spot(out, x, under + 1, FALLEN[2])

    # a cushion of moss that drinks from it
    for x, tone in ((RIM + wide, 4), (RIM + wide + 1, 5), (RIM + wide + 2, 3)):
        spot(out, x, LINE - 1, NEAR_LEAF[tone])
        spot(out, x, LINE, NEAR_LEAF[max(1, tone - 2)])


def streak(out, column, long, beat):
    """Wet stone, a drop of light going down it."""
    for step in range(long):
        x = RIM + column + (1 if step > long * 0.6 else 0)
        spot(out, x, LINE + 2 + step, FALLEN[1] if step < long - 2 else FALLEN[2])
        if (step + 12 - beat * 4) % 12 < 2:
            spot(out, x, LINE + 2 + step, WATER[5])


def puddle(wide, beat):
    seed, (column, long), (at, ramp) = PUDDLES[wide]
    out = np.zeros((TALL, wide + 2 * RIM, 4), np.uint8)
    rims(out, wide, seed)
    for i in range(wide):
        x, wave = RIM + i, np.sin(i / 2.3 + beat * 2.1) + np.sin(i / 5.1 - beat * 2.1 + seed)
        spot(out, x, LINE, WATER[7 if wave > 1.5 else 5 if wave > 0.2 else 4])
        spot(out, x, LINE + 1, WATER[4 if wave < -1.3 else 2 if 0 < i < wide - 1 else 1])

    for i in range(at - 1, min(wide, at + 2)):
        if (i + beat) % 3:
            spot(out, RIM + i, LINE, ramp[5])

        spot(out, RIM + i, LINE + 1, ramp[3])

    streak(out, column, long, beat)

    return Image.fromarray(out)


RAIN = {f'field-rain-{wide}-{beat}': lambda wide=wide, beat=beat: puddle(wide, beat) for wide in PUDDLES for beat in range(BEATS)}
