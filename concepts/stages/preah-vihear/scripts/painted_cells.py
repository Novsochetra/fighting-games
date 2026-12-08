"""Body cells cut from the paintings block by block, the way the Ta Prohm kits are (its tp_cut.py
and tp_kits.py): a box of a painted grid resized so each painted block is one 16 px cell, eight
different blocks a course, a deeper source for the deep courses, and one gentle grade per cell
(multiply, then lean toward the shade). Marks (a crack, a stain, a root) go on two or three
cells of eight, each with its own seed, so no two cells carry the same mark.
"""
import numpy as np

from kit_cells import BLOCK
from pv_cut import array, painting, picture, resized

SLATE = (42, 53, 80)
INK = (28, 35, 51)
SAND = (181, 132, 80)
# the laterite's deep courses lean to a warm dark, not to slate
EARTH = (58, 40, 40)


def grid_cells(name, cols, rows, picks, box=None):
    image = painting(name).convert('RGBA')
    crop = image.crop(box) if box else image
    sheet = resized(crop, size=(cols * BLOCK, rows * BLOCK))

    return [sheet.crop((col * BLOCK, row * BLOCK, (col + 1) * BLOCK, (row + 1) * BLOCK)) for col, row in picks]


def graded(cell, gain, toward=SLATE, amount=0.0):
    values = array(cell)
    values[..., :3] *= np.array(gain)
    values[..., :3] += (np.array(toward) - values[..., :3]) * amount

    return picture(values)


def cracked(cell, seed, ink=INK):
    rng = np.random.default_rng(seed)
    values = array(cell)
    x = int(rng.integers(4, 12))
    for y in range(1, int(rng.integers(8, 13))):
        x = int(np.clip(x + rng.choice([-1, 0, 0, 1]), 1, BLOCK - 2))
        values[y, x, :3] = values[y, x, :3] * 0.55 + np.array(ink) * 0.15

    return picture(values)


def blotched(cell, seed, colour=SAND, share=0.45, size=34):
    rng = np.random.default_rng(seed)
    values = array(cell)
    spot = [int(rng.integers(1, 6)), int(rng.integers(1, 6))]
    for _ in range(size):
        spot = [int(np.clip(v + rng.integers(-1, 2), 1, BLOCK - 2)) for v in spot]
        pixel = values[spot[1], spot[0], :3]
        values[spot[1], spot[0], :3] = pixel + (np.array(colour) - pixel) * share

    return picture(values)


def marked(cells, seed):
    # a crack on one cell, a stain on another, the rest as painted
    out = list(cells)
    out[1] = cracked(out[1], seed)
    out[4] = blotched(out[4], seed + 1)
    out[6] = cracked(out[6], seed + 2)

    return out


CAUSE_FILL = [(0, 1), (3, 1), (6, 1), (1, 2), (4, 2), (7, 2), (2, 3), (5, 3)]
CAUSE_DEEP = [(1, 5), (4, 5), (7, 5), (0, 6), (3, 6), (6, 6), (2, 7), (5, 7)]
BACKWALL = [(1, 2), (4, 3), (7, 4), (2, 6)]
STAIRS_DEEP = [(0, 1), (3, 1), (6, 2), (1, 3), (4, 4), (7, 5), (2, 6), (5, 7)]


def cause_body():
    fill = [graded(cell, (0.94, 0.92, 0.94), amount=0.06) for cell in grid_cells('pv-tile-cause-fill', 8, 8, CAUSE_FILL)]
    deep = [graded(cell, (0.62, 0.58, 0.6), toward=EARTH, amount=0.22) for cell in grid_cells('pv-tile-cause-fill', 8, 8, CAUSE_DEEP)]

    return marked(fill, 21), marked(deep, 31)


def stairs_body():
    course_two = grid_cells('pv-tile-backwall', 10, 10, BACKWALL)
    deep = [graded(cell, (0.7, 0.72, 0.8), amount=0.22) for cell in grid_cells('pv-tile-stairs-fill', 8, 8, STAIRS_DEEP)]

    return course_two, marked(deep, 41)


def edge_deep(fill):
    order = [3, 6, 1, 4, 7, 2, 5, 0]

    return marked([graded(fill[i], (0.6, 0.6, 0.68), toward=INK, amount=0.3) for i in order], 51)
