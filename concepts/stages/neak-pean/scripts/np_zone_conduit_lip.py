"""The worn stone lip in the Conduit's vault that the curtain comes over, cut from the second row of
rework/d-falls: the stone by itself (`lip`, laid into the vault), and only its water in five steps (`spill`).
"""
from functools import lru_cache

import numpy as np
from PIL import Image

from np_zone_conduit_cells import art, few

FALLS_WIDE, COLOURS = 307, 40
# the first column of each step in the painting, their rows
STEPS, STEP_WIDE, STEP_ROWS = (25, 80, 136, 191, 248), 34, (79, 140)
# rows of the lip that are stone however bright they are, and where its last stone ends
LIT_ROWS, STONE_ROWS = 5, 18
# where its left top corner is on the road
LIP_AT = (786, 63)
# the painter's blue, turned to the laterite it is let into, and as dark; round its sides and its foot the roof's own line
LATERITE = (0.98, 0.74, 0.62)
LINE = (30, 48, 54)


def step(number):
    left, (top, foot) = STEPS[number], STEP_ROWS

    return art('d-falls', FALLS_WIDE, COLOURS)[top:foot, left:left + STEP_WIDE]


def is_water(pixels):
    """The painter's stone is blue and dim, its lit edge the picture's first rows; all else is water."""
    red, green, blue = np.moveaxis(pixels[..., :3].astype(int), -1, 0)
    rows = np.arange(pixels.shape[0])[:, None]
    light = red * 0.3 + green * 0.59 + blue * 0.11
    wet = ((light > 172) & (rows >= LIT_ROWS)) | (green - red > 58) | ((rows >= STONE_ROWS) & (light > 110))

    return (pixels[..., 3] > 0) & wet


def lip():
    """The bare lip with its worn notch, the painter's blue turned to laterite."""
    out = step(0)[:STONE_ROWS].copy()
    out[is_water(out)] = 0
    stone = out[..., 3] > 0
    grey = out[stone][:, :3] @ (0.3, 0.59, 0.11)
    out[stone, :3] = np.clip(grey[:, None] * LATERITE, 0, 255)
    # not where it is worn open for the water
    clear = np.pad(step(0)[:STONE_ROWS, :, 3] == 0, ((1, 1), (1, 1)), constant_values=True)
    out[stone & (clear[2:, 1:-1] | clear[1:-1, 2:]), :3] = LINE

    return few(out, 12)


def jade(pixels):
    """Where a thread's rim was painted against the magenta it leans to violet; water does not."""
    out = pixels.copy()
    green = out[..., 1].astype(int)
    violet = (out[..., 3] > 0) & (out[..., 2] > green + 2)
    out[violet, 0], out[violet, 2] = green[violet] * 0.84, green[violet] * 0.98

    return out


@lru_cache
def spill(number):
    """Only the water of a step."""
    out = jade(step(number))
    out[~is_water(step(number))] = 0

    return Image.fromarray(out)
