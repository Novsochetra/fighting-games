"""The drowned avenue. The old causeway ran straight to the great tower, so its columns stand two by two
from the raft's own water to the far bank, smaller and paler the further off. Every pair is set where its
layer's drift brings it into one line with the tower as the raft goes by the length that still stands
(AXIS): until then they lead the eye to it from the right, and after that from the left."""
from functools import lru_cache

import numpy as np
from PIL import Image

from bm_art import onto, palette_of, shrunk, snapped
from bm_kit_matter import noise
from bm_pieces import WEIGHTS, grown
from bm_scene_crossing_moss import grassed, mossy
from bm_scene_crossing_parts import RAMPS, clear, lay, parts_of, picture
from bm_scene_crossing_things import afloat

# the screen's column the line stands on, and where the camera is as it does, from the zone's wall
AXIS, LINED_UP = 280, 216


@lru_cache
def colonnade():
    return snapped('tile-cause-cols')


def shaft(number, tall):
    """One column of the painted colonnade, its capital and as many of its drums as it takes, round again:
    lit a little left of its middle and going into the shade on its right."""
    left = 34 + round(number * 38.6)
    rgb, solid = parts_of(colonnade().crop((left, 61, left + 25, 156)))
    row, column = np.mgrid[0:95, 0:25]
    light = rgb @ WEIGHTS
    solid &= (np.abs(column - 12) <= np.interp(row, (0, 9, 13, 14), (12, 12, 9, 9))) & (light > 22)
    # a dark joint inside the stone is a joint, not a hole
    solid = ~grown(~grown(np.pad(solid, 3), 2), 2)[3:-3, 3:-3]

    turned = np.interp(column, (3, 6, 9, 14, 18, 21), (0.2, 1.3, 1.0, -0.2, -1.2, -1.8))
    rough = noise((25, 95), (5, 4), number) * 0.7 + noise((25, 95), (11, 9), number + 9) * 0.6
    tones = np.clip(0.9 + (light / 205) * 3.7 + turned + rough, 1, 6).round().astype(int)
    whole = picture(RAMPS['stone'][tones], solid)

    # its drums repeat under its capital as deep as the water goes
    out = clear(25, max(tall, 95))
    out.paste(whole.crop((0, 0, 25, 84)), (0, 0))
    for top in range(84, tall, 43):
        out.paste(whole.crop((0, 41, 25, 84)), (0, top))

    return out.crop((0, 0, 25, tall))


def place(parallax, shift):
    """The avenue's middle on a layer's strip."""
    return round(AXIS + parallax * LINED_UP - shift)


def stump(number, wide, tall, seed, broken=False):
    """One column `wide` px over its capital, moss on its head; a broken one has lost that."""
    whole = shaft(number, round(tall * 25 / wide) + 14)
    whole = onto(whole, palette_of([whole], 10))
    if broken:
        whole = whole.crop((0, 16, whole.width, whole.height))
        pixels = np.asarray(whole).copy()
        torn = np.random.default_rng(seed).integers(0, 7, whole.width // 4 + 1).repeat(4)[:whole.width]
        pixels[np.arange(whole.height)[:, None] < torn[None]] = 0
        whole = Image.fromarray(pixels)

    small = shrunk(whole, width=wide) if wide < whole.width else whole
    small = small.crop((0, 0, small.width, min(tall, small.height)))
    room = lay(clear(small.width, small.height + 9), small, 0, small.height + 8)

    return grassed(mossy(room, seed, 0.25), seed, 5) if wide > 12 else room


def pair(out, middle, half, row, left, right, haze):
    """Two columns abreast, each (which, how broad, how tall, broken)."""
    for side, (number, wide, tall, broken) in ((-1, left), (1, right)):
        column = stump(number, wide, tall, middle + number, broken)
        afloat(out, column, middle + side * half - wide // 2, row, haze, middle + side * 7, 0.5)

    return out

