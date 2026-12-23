"""What holds the rain water in the second bay: a kerb stone on end where the paving begins and a lower one at the
foot of the steps, and between them the edge of the paving, wet and dark, where it brims over in two places."""
import numpy as np

from bm_kit_matter import noise
from bm_scene_roofs_masonry import STONE, WET, stone

# from kerb to kerb, the row of the paving, and how deep its wet face goes
BASIN, EDGE, DEEP = (512, 608), 200, 7
# [left, top, right, foot, how light, the end it broke at]; the water stands between the two (roofs.js)
KERBS = ((504, 187, 519, 205, 3.2, 1), (601, 192, 612, 206, 3.0, -1))
# where it runs over: [column, how wide]
SPILLS = ((539, 3), (591, 2))


def basin(out):
    wet_edge(out)
    random = np.random.default_rng(23)
    for left, top, right, foot, light, torn in KERBS:
        out.seat((left, top, right, foot), stone((foot - top, right - left), light, random, torn), STONE)
        # the water has stood higher than it does: a dark foot, and a thread of light where it wets the stone now
        rows = slice(EDGE - 5 - out.top, EDGE - out.top)
        columns = slice(left - out.left, right - out.left)
        out.tone[rows, columns] = np.maximum(out.tone[rows, columns] - 1.1, 0.4)


def wet_edge(out):
    """The paving's edge under water: a brimming line in lengths, then its face in the wet's own dark tones."""
    left, right = BASIN
    y, x = np.mgrid[0:DEEP, 0:right - left]
    old = out.tone[EDGE - out.top:EDGE - out.top + DEEP, left - out.left:right - out.left]
    joint = old < 1
    lengths = noise((right - left, 24), (9, 24), 41)[:1]
    face = np.array((5.6, 3.4, 2.9, 2.4, 2.0, 1.6, 1.2))[y] + noise((right - left, 24), (7, 4), 42)[:DEEP] * 0.9
    face = np.where((y == 0) & (lengths < -0.2), 4.2, face)
    face = np.where((y == 1) & (lengths > 0.3), 4.4, face)
    for column, wide in SPILLS:
        near = np.abs(x + left - column) * 2 < wide + (y < 2) * 4
        face = np.where(near, 6.4 - y * 0.25 - (np.abs(x + left - column) * 2 > wide - 1) * 1.4, face)

    out.put((left, EDGE, right, EDGE + DEEP), np.where(joint & (y > 0), 0.6, face), WET)
