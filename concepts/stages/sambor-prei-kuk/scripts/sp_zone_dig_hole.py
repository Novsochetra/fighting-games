"""The hole he fell in through, `dig-hole`, saved by sp_zone_dig_front.py hole: slabs, clods and the fig roots he tore,
lit from the day above them.
"""

import os

import numpy as np
from PIL import Image

from sp_zone_dig_draw import ROOT, lay, lit_edges
from sp_zone_dig_heap import slab

ART = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   '../../../../apps/web/games/steel-and-dust-2/assets/backdrops/sambor-prei-kuk')
HEIGHT, WIDTH = 76, 180
# they come in clumps where the fig's runners crossed the hole (their column, their last row), long ones among short,
# and no two end on one row
TORN = [(20, 30), (24, 47), (57, 36), (62, 53), (88, 43), (93, 72), (99, 39), (104, 64), (145, 33), (150, 57), (158, 41)]
# rows from its tip at which a root is no longer three wide, and no longer two
THREE, TWO = 18, 8


def torn(canvas, start, length, random):
    """A root he tore: lit on its left, wandering as it goes, worn thinner over its last rows to a dark tip."""
    y, x = start
    for i in range(length):
        left = length - i
        x += int(random.choice([-1, 0, 0, 0, 1])) if i > 2 else 0
        tones = [2, 1, 0] if left > THREE else [2, 0] if left > TWO else [1] if left > 3 else [0]
        for dx, tone in enumerate(tones):
            if 0 <= y + i < canvas.shape[0] and 0 <= x + dx < canvas.shape[1]:
                canvas[y + i, x + dx] = (*ROOT[tone], 255)


def hole(random):
    """The roof's broken rim over the heap: a ragged band of earth and slab, roots hanging from it."""
    canvas = np.zeros((HEIGHT, WIDTH, 4))
    texture = np.asarray(Image.open(os.path.join(ART, 'fill-sp-dig.png')).convert('RGBA')).astype(float)
    band = texture[20:20 + 34, 40:40 + WIDTH].copy()
    feet = 18 + np.repeat(random.integers(0, 14, WIDTH // 4 + 1), 4)[:WIDTH]
    for x in range(WIDTH):
        band[feet[x]:, x, 3] = 0

    band[..., :3] = band[..., :3] * 0.7
    lay(canvas, lit_edges(band, 30), (0, 0))
    slab(canvas, (22, 30))
    slab(canvas, (25, 118))
    for x, foot in TORN:
        torn(canvas, (feet[x] - 1, x), foot - feet[x] + 1, random)

    return canvas
