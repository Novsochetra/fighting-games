"""The lake's last water, beside the stones the land ends on: the lake's own (np_water_front.py) over painted silt,
still, and given over to the lake in level strokes at its right end. Eight frames that close on themselves.
"""
from functools import lru_cache, partial

import numpy as np
from PIL import Image

import np_water_front as front
import np_water_line
import np_zone_edge_stone as stones
from np_art import graded
from np_kit_tones import noise

COUNT = 8
# its columns, the picture's first row and the lake's line; it goes over to the lake in its last PART
LONG, TOP, LINE, FOOT, PART = 190, 195, 196, 216, 90
# the first column of the painted silt that lies under it
BED = 290
DEEP = FOOT - TOP
# how the green water dims what lies in it
SUNK = dict(multiply=(0.66, 0.84, 0.74), saturation=0.8)


@lru_cache(maxsize=None)
def bed():
    """The painted silt with its leaves, roots, shells and lumps of laterite (`rework/e-beds`, its first strip),
    under a few rows of clear water."""
    painted = np.asarray(graded(stones.cut('e-beds', 512), **SUNK))[79:107]
    out = np.zeros((DEEP, LONG, 4), np.uint8)
    out[5:] = painted[:DEEP - 5, BED:BED + LONG]

    return out


def along(rows):
    """Rows of a strip of the lake's, as long as this water is and on its own rows."""
    long = np.concatenate([rows, rows], axis=1)[:, :LONG]

    return np.concatenate([np.zeros_like(long[: LINE - TOP]), long])[:DEEP].astype(float)


def ditch_water(frame):
    look = frame // 2
    out = np.zeros((DEEP, LONG, 4))
    out[..., :3] = along(front.body_at('edge', look))
    over = along(np.asarray(front.thickened('edge', 'clear-shore')))[..., 3:] / 255
    out[..., 3] = 255 * (over[..., 0] > 0)

    silt = bed()
    seen = silt[..., 3] > 0
    out[seen, :3] = (silt[..., :3] * (1 - over) + out[..., :3] * over)[seen]
    clear = noise((PART, 128), (13, 1.5), 9)[:DEEP] < np.linspace(-1.7, 1.8, PART)[None]
    out[:, LONG - PART:][clear] = 0

    picture = Image.fromarray(np.clip(out, 0, 255).round().astype(np.uint8))
    line = np_water_line.meeting_line('edge', look)
    for left in range(0, LONG - PART, line.width):
        shown = line.crop((0, np_water_line.LINE - (LINE - TOP), min(line.width, LONG - PART - left), np_water_line.LINE + 4))
        picture.alpha_composite(shown, (left, 0))

    return picture


FRAMES = {
    **{f'dress/ed-ditch-{i}': partial(ditch_water, i) for i in range(COUNT)},
}
