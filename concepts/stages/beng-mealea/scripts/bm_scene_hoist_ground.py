"""The kit's ground where the hoist's shaft comes out in it, and the light it lies in: the stones right under the court have
the blue of it still, and turn to the heap's own green over so many rows that the two never meet on a line."""
import numpy as np
from PIL import Image

from bm_kit_matter import noise, ramp
from bm_save import BACKDROPS
from bm_scene_hoist_parts import WIDE
from bm_scene_pass_stone import WEIGHTS

# the court's ground on the world's own columns and rows: the shaft's first column and the row it starts on
WORLD = (7080 - 236, 216)
# the shade the kit lies in that deep (beng-mealea-kits.js)
SHADE, DEEP = np.array([14, 44, 54]), 0.4
COURT = ramp('#0b2230', '#14304c', '#1a4468', '#1f5a74', '#307882', '#5b9b99', '#93c7b3')
# the rows of the shaft they turn between, and how much of that blue the first of them have
STILL, TURNED, BLUEST = 16, 70, 0.8
STEPS = 6


def shaded(rgb, deep):
    return rgb * (1 - deep) + SHADE * deep


def ground(first, tall, deep=DEEP):
    """The kit's wall where the shaft lies, as the game lays and shades it, from that row of the shaft down; `deep` is how
    deep in the shade, for all of it or row by row."""
    fill = np.asarray(Image.open(BACKDROPS / 'fill-bm-heap.png').convert('RGB')).astype(float)
    rows = (np.arange(tall) + first + WORLD[1]) % fill.shape[0]
    columns = (np.arange(WIDE) + WORLD[0]) % fill.shape[1]

    return shaded(fill[np.ix_(rows, columns)], np.reshape(deep, (-1, 1, 1)))


def toward_court(rgb, first):
    """`rgb`, whose first row is the shaft's row `first`, as blue as it is there."""
    height, width = rgb.shape[:2]
    down = np.arange(height)[:, None] + first
    share = np.clip((TURNED - down) / (TURNED - STILL) + 0.3 * noise((width, height + 16), (26, 13), 41)[:height], 0, 1)
    share = (share * STEPS).round() / STEPS * BLUEST
    steps = np.arange(len(COURT))
    level = np.interp(rgb @ WEIGHTS, COURT @ WEIGHTS, steps)
    blue = np.dstack([np.interp(level, steps, COURT[:, i]) for i in range(3)])

    return rgb + (blue - rgb) * share[..., None]
