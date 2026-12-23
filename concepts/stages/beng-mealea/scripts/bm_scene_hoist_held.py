"""The stones that hold the beam under the rim of the hoist's shaft, and those that went into the gaps of the rim itself
(bm_scene_hoist_rim.py): each a whole block out of the heap kit's own wall, so it is as worn as whatever lies round it.
"""
import numpy as np
from PIL import Image

from bm_inks import MOSS, STONE
from bm_kit_matter import noise
from bm_save import BACKDROPS
from bm_scene_hoist_beams import RIM_TALL, RIM_TOP
from bm_scene_hoist_blocks import cut_out
from bm_scene_hoist_ground import shaded, toward_court
from bm_scene_hoist_parts import WIDE

# blocks by their corners on the kit's wall
QUARRY = dict(
    lintel=((133, 105), (137, 103), (157, 103), (180, 99), (188, 101), (190, 116), (184, 120), (160, 118), (138, 121), (134, 119)),
    butt=((585, 65), (594, 65), (612, 71), (627, 74), (633, 80), (631, 95), (621, 97), (604, 95), (583, 89), (580, 86), (582, 74)),
    slab=((856, 55), (859, 53), (886, 54), (899, 57), (902, 61), (901, 74), (892, 76), (859, 76), (855, 72), (854, 65)),
    chip=((402, 75), (418, 75), (424, 78), (434, 79), (434, 86), (426, 89), (404, 88), (400, 85)),
    wedge=((512, 14), (521, 14), (541, 20), (546, 25), (541, 30), (524, 27), (515, 23)),
)
# what of the rim's own stones they stand on or lie before, as (which, left, row, how much of its light is left)
HOLDING = (('slab', 401, 103, 1.0), ('lintel', 403, 52, 0.96), ('butt', 413, 69, 1.06))
JAMMED = (('wedge', 531, 56, 0.86), ('chip', 566, 27, 0.8), ('chip', 594, 31, 0.72))
# where moss has the tops of the rim's stones, as (from which column, how wide, under which row of the shaft)
MOSSY = ((372, 15, 30), (476, 17, 40), (531, 9, 50), (586, 12, 48))
# how deep in the kit's shade they lie, out here where the evening comes up the shaft
DEEP = 0.14


def quarried(placed, deep=DEEP):
    """Those blocks on the rim's picture, each with the dark of its joint round it and more of it under its foot."""
    wall = shaded(np.asarray(Image.open(BACKDROPS / 'fill-bm-heap.png').convert('RGB')).astype(float), deep)
    out = Image.new('RGBA', (WIDE, RIM_TALL))
    for which, left, row, light in placed:
        out.alpha_composite(cut_out(wall, QUARRY[which], STONE['heap'][0], light), (left, row - RIM_TOP))

    pixels = np.asarray(out).copy()
    pixels[..., :3] = toward_court(pixels[..., :3].astype(float), RIM_TOP).round()

    return Image.fromarray(pixels)


def mossed(rock):
    """A few cushions of moss on what the evening reaches: over the edge of a stone, thickest in the middle."""
    pixels = np.asarray(rock).copy()
    light = pixels[..., :3].mean(-1)
    ink = MOSS['heap'].astype(np.uint8)
    ragged = noise((WIDE, 16), (3, 16), 53)[0]
    for left, wide, row in MOSSY:
        first = row - RIM_TOP
        for x in range(left, left + wide):
            lit = np.flatnonzero(light[first:first + 20, x] > 62)
            deep = round(3.4 * np.sin(np.pi * (x - left + 0.5) / wide) + 1.4 * ragged[x])
            for i in range(deep if len(lit) else 0):
                pixels[first + lit[0] + i, x, :3] = ink[max(1, 4 - i - (ragged[x] < 0))]

    return Image.fromarray(pixels)
