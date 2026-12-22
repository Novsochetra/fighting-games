"""The root that pushed the causeway's kerb panel out: it comes from between the bared bricks, over the
fillet and down the wall between an arch and a niche, forking, each strand thinner to its end."""
import numpy as np
from PIL import Image

from pd_zone_court_ink import dot, hexed

WIDTH, TALL = 15, 32
BARK = hexed('#33201e', '#64463a', '#967050', '#cfa878')
# each strand: how wide it starts, and the points it runs through (x, y) in the picture
STRANDS = (
    (4, ((9, 0), (7, 4), (8, 8), (7, 13), (6, 19), (7, 25), (6, 31))),
    (2, ((7, 5), (4, 8), (3, 12), (3, 17), (2, 22))),
    (1, ((6, 20), (4, 23), (4, 27))),
)


def strand(pixels, wide, points):
    rows = np.arange(points[0][1], points[-1][1] + 1)
    columns = np.interp(rows, [y for _, y in points], [x for x, _ in points])
    for i, (y, x) in enumerate(zip(rows, columns.round().astype(int))):
        thick = max(1, round(wide * (1 - i / len(rows) * 0.75)))
        for column in range(thick):
            lit = column == 0 and (y * 3 + x) % 7 != 0
            tone = 3 if lit and thick > 1 else 2 if column == 0 else 1
            dot(pixels, x + column, y, BARK[tone])
        # its own shade on the wall to its right
        if x + thick < pixels.shape[1] and not pixels[y, x + thick, 3]:
            dot(pixels, x + thick, y, BARK[0], 110)


def root():
    pixels = np.zeros((TALL, WIDTH, 4), np.uint8)
    for wide, points in reversed(STRANDS):
        strand(pixels, wide, points)

    return {'court-kerb-root': Image.fromarray(pixels)}
