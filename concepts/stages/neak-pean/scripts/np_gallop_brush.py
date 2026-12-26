"""The brush the Gallop's lake is painted with (np_gallop_lake.py): the strokes of the painting
`np-water-plane-b` on the painter's own pixels, and the lake's tone on each row they lie on."""
from functools import lru_cache

import numpy as np

from np_art import raw_path
from np_gallop_own import own_pixels
from np_layers_water_kit import LIGHT, TALL, rgb
from np_layers_water_shore import GALLOP_HORIZON

# picture px to one of the painter's own
PLANE = 5.5
# the lake's tone from the first row of each step on
STEPS = [
    (96, '#dcc99c'), (98, '#d3c7a0'), (101, '#c5c1a0'), (106, '#b2b99d'), (113, '#9caf94'), (122, '#86a189'),
    (133, '#739280'), (146, '#638778'), (160, '#547970'), (176, '#456c66'), (194, '#39605f'),
]


def tone(row):
    return rgb([colour for first, colour in STEPS if first <= max(row, 96)][-1])


def even_tone(row):
    """Between the steps' tones the lake deepens row by row, so no step shows as a band."""
    firsts, tones = zip(*STEPS)

    return np.array([np.interp(row, firsts, [rgb(colour)[channel] for colour in tones]) for channel in range(3)])


@lru_cache(maxsize=None)
def painted_lake():
    """The painting's own 120 rows, and beside it its mirror image, so it comes round without a seam."""
    whole = np.asarray(own_pixels(raw_path('water-plane-b'), PLANE, colours=256, exact=True).convert('RGB')).astype(float)
    rows = whole[-(TALL - GALLOP_HORIZON):]

    return np.concatenate([rows, rows[:, ::-1]], axis=1)


@lru_cache(maxsize=None)
def strokes():
    """How much lighter or darker than the lake about it each stroke of the brush is, 1 for a strong one."""
    light = painted_lake() @ LIGHT
    around = levelled(light)
    away = light - around
    strong = np.sqrt(levelled(away**2))

    return away / np.maximum(strong * 1.6, 4)


def levelled(field, up=7, along=45):
    """Each place's mean over so many rows and columns about it."""
    tall = np.pad(field, ((up, up), (0, 0)), mode='reflect')
    rows = np.stack([tall[i : i + 2 * up + 1].mean(axis=0) for i in range(len(field))])
    wide = np.concatenate([rows[:, -along:], rows, rows[:, :along]], axis=1)
    total = np.cumsum(np.pad(wide, ((0, 0), (1, 0))), axis=1)

    return (total[:, 2 * along + 1 :] - total[:, : -2 * along - 1]) / (2 * along + 1)
