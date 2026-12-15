"""Cell tools for the block-sheet kits (`kk_blocks.py`): 16 x 16 cells cut from a scaled piece, the
window of a piece that repeats best, variants, a lip laid over a cell and an inside corner's shade.
"""
import numpy as np
from PIL import Image

import kit_cells as cells
from kit_cells import BLOCK, HALF
from kk_cut import array, picture

# how far the lip strip hangs over the top of a cell, from its walk line
LIP_ROWS = 7


# a smooth downscale straight to 16 w smears the rim's outline; to twice the size first keeps it
def scaled(image, size):
    twice = image.convert('RGBa').resize((size[0] * 2, size[1] * 2), Image.Resampling.LANCZOS)

    return twice.resize(size, Image.Resampling.NEAREST).convert('RGBA')


def grid(image):
    return [[image.crop((x, y, x + BLOCK, y + BLOCK)) for x in range(0, image.width, BLOCK)]
            for y in range(0, image.height, BLOCK)]


def stitched(rows):
    out = Image.new('RGBA', (BLOCK * len(rows[0]), BLOCK * len(rows)))
    for y, row in enumerate(rows):
        for x, cell in enumerate(row):
            out.paste(cell, (x * BLOCK, y * BLOCK))

    return out


def seam_cost(values, first_line, second_line, axis):
    first = values[:, first_line] if axis == 1 else values[first_line]
    second = values[:, second_line] if axis == 1 else values[second_line]

    return ((first - second) ** 2).sum()


def window_cost(values, x, y, axes):
    total = 0
    if 1 in axes:
        total += seam_cost(values[y:y + BLOCK], x + BLOCK - 1, x, 1)

    if 0 in axes:
        total += seam_cost(values[:, x:x + BLOCK], y + BLOCK - 1, y, 0)

    return total


# the window whose opposite edges match best repeats with no seam, where a fixed cut would show one
def tiling_window(image, box, axes):
    values = array(image)
    left, top, right, bottom = box
    places = [(x, y) for y in range(top, max(top, bottom - BLOCK) + 1) for x in range(left, max(left, right - BLOCK) + 1)]
    best_x, best_y = min(places, key=lambda place: window_cost(values, *place, axes))

    return image.crop((best_x, best_y, best_x + BLOCK, best_y + BLOCK))


def rolled(cell, dx, dy):
    return picture(np.roll(array(cell), (dy, dx), axis=(0, 1)))


def variants(cells_list, count, dx=HALF, dy=0):
    out = list(cells_list)
    while len(out) < count:
        out.append(rolled(out[len(out) - len(cells_list)], dx, dy))

    return out[:count]


def walk_line(lip):
    alpha = np.asarray(lip.getchannel('A')) > 0

    return next((y for y in range(lip.height) if alpha[y].mean() >= 0.6), 0)


# the lip covers only the top rows, so the rim under it still shows, as on the hand-made tilesets
def lip_over(cell, lip):
    walk = walk_line(lip)
    band = lip.crop((0, walk, BLOCK, min(lip.height, walk + LIP_ROWS)))

    out = cell.convert('RGBA').copy()
    out.alpha_composite(band, (0, 0))

    return out


def joined(left, right):
    out = left.copy()
    out.paste(right.crop((HALF, 0, BLOCK, BLOCK)), (HALF, 0))

    return out


# a tread is half a block tall (tile-ground.js draws it in the cell's top half): the piece's middle
# rows go so its top rim meets its bottom rim
def half_cell(cell):
    values = np.zeros((BLOCK, BLOCK, 4), np.uint8)
    source = np.asarray(cell.convert('RGBA'))
    values[:4], values[4:HALF] = source[:4], source[BLOCK - 4:]

    return Image.fromarray(values, 'RGBA')


def shade(cells_list, amount):
    return [picture(array(cell) * np.array([1 - amount] * 3 + [1])) for cell in cells_list]


# the higher ground beside an inside corner keeps the sun off the foot of its wall, columns nearest first
CORNER_SHADE = (0.62, 0.78, 0.9)


def tucked(cell, side):
    values = array(cell)
    for column, amount in enumerate(CORNER_SHADE):
        values[:, column if side == 'left' else BLOCK - 1 - column, :3] *= amount

    return picture(values)


def closed_row(cells_list, mode):
    return [cells.closed(cell, mode) for cell in cells_list]
