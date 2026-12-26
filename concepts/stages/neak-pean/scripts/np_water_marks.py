"""What Neak Pean's water does where something touches it, falls into it or stands in it. Its splashes,
wakes and waves are painted (np_water_marks_painted.py), its weirs np_water_weirs.py's. The row
named lies on the waterline as the engine lays the picture (`LINES` in flood-art.js, `CLEAR_LINES` in
clear-art.js, and two rows of `LOW` for np_water_rings.py's ring, the wade and the wake).

    wade-0..3        44 x 9    the water round legs that stand; row 3
    wake-0..3        56 x 12   a wader going right, a low bow wave and what he leaves; row 6
    splash-s-0..4    22 x 12   a drop goes in, once; the last row
    splash-l-0..4    62 x 38   a body goes in, once; the last row
    flood-lap-0..3   14 x 6    froth against a wall to its right; row 3
    flood-surge-0..3 150 x 24  a long low swell that tells a rise, going right; row 18
    rush-0..3        256 x 22  wavelets that run to the left where water runs down; row 18
    flood-wet        512 x 10  the dark wet foot of a wall; its last row stands on the line
    flood-mirror     512 x 15  what is taken away of a reflection (its alpha only)
    flood-near-0..3  512 x 40  the water nearest the viewer: a dark tint in soft strokes
    reeds-0..3       8 x 44    empty
"""
import numpy as np
from PIL import Image

import np_water_marks_painted as painted
from np_art import painting
from np_water_ring import light_of
from np_water_ring import ring as ring_of
from np_water_tools import FRAMES, picture, wavy

WET = (18, 44, 42)
NEAREST = (14, 38, 42)



def wet(width=512, height=10):
    """Dark where the water has just been, its edge the ragged one a ripple leaves."""
    out = np.zeros((height, width, 4))
    out[..., :3] = WET
    up = height - 1 - np.arange(height)[:, None]
    reach = np.round(3.6 + wavy((1, width), 18, 1, 7) * 1.8 + wavy((1, width), 7, 1, 8) * 0.8)
    out[..., 3] = np.where(up < reach, np.interp(up, [0, 2, 5, 9], [128, 104, 72, 48]), 0)

    return picture(out)


def strokes(height, seed, width=512):
    """Level strokes of 3 to 12 px, close together under the line, fewer and shorter the farther down, and
    never one over another, so what they show makes no column and no checks."""
    rng = np.random.default_rng(seed)
    shown = np.zeros((height, width), bool)
    for row in range(height):
        down = row / (height - 1)
        cover, longest = np.interp(down, [0, 0.35, 1], [0.72, 0.36, 0.08]), round(12 - 7 * down)
        x = int(rng.integers(12))
        while x < width - 3:
            wide = int(rng.integers(3, longest + 1))
            shown[row, x : x + wide] = True
            x += wide + max(2, round(wide * (1 / cover - 1) * rng.uniform(0.5, 1.6)))

    return shown


def mirror(height=15):
    shown = strokes(height, 31)
    left = np.interp(np.arange(height)[:, None], [0, 4, 9, 14], [255, 225, 160, 90]) * shown

    return picture(np.dstack([np.full((*shown.shape, 3), 255), 255 - left]))


def near():
    """The water nearest the viewer: the dark strokes of the painted plane alone, thicker to the foot of
    the screen, with no light on them."""
    height, width = 40, 512
    pixels = np.asarray(painting('water-plane-b', keyed=False)).astype(float)[-height:, :, :3]
    light = light_of(ring_of(pixels, width))
    dark = np.clip((np.median(light) + 14 - light) / 46, 0, 1)
    down = np.interp(np.arange(height)[:, None], [0, 14, 39], [0, 0.35, 0.62])
    out = np.zeros((height, width, 4))
    out[..., :3] = NEAREST
    out[..., 3] = np.round(dark * down * 6) / 6 * 255

    return picture(out)


def no_reeds():
    """The game asks for a strip of reeds before the water; here every plant is a painted one of its own."""
    return Image.new('RGBA', (8, 44))


def build():
    out = {'flood-wet': wet(), 'flood-mirror': mirror(), **painted.build()}
    for frame in range(FRAMES):
        out[f'reeds-{frame}'] = no_reeds()

        out[f'flood-near-{frame}'] = near()

    return out
