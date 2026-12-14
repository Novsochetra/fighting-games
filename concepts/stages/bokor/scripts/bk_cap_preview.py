"""A preview of a cap laid by the tile drawer's rules (`block-ground.js`, `block-cap.js`) over its
zone's block tile: a flight of steps, a ledge and a lone column, written by `bk_cap_kit.py` to
`concepts/stages/bokor/art/cap-<kit>-preview.png`.
"""
import numpy as np
from PIL import Image

from bk_block_kit import CELL, FOLDER, KITS, rgba

# a strip is its middle, then a left end a cell wide and a right and a lone end a column wider
ENDS = CELL * 3 + 2
BACKDROP = '#33303f'

# '#' is solid
SCENE = [
    '..............',
    '.........###..',
    '.......#.###..',
    '.....###......',
    '...#####...#..',
    '.#######...#..',
    '###########...',
]


def solid(column, row):
    inside = 0 <= row < len(SCENE) and 0 <= column < len(SCENE[0])

    return inside and SCENE[row][column] == '#'


def opened(column, row):
    return {
        'top': not solid(column, row - 1),
        'bottom': not solid(column, row + 1),
        'left': not solid(column - 1, row),
        'right': not solid(column + 1, row),
    }


def capped(column, row):
    return solid(column, row) and not solid(column, row - 1)


def grassy(column, row, grass):
    sides = opened(column, row)

    return grass and solid(column, row) and not sides['top'] and (sides['left'] or sides['right'])


# a wall beside a capped top or a grass block closes that joint as an open side, so the cap or the
# block meets a brick end, never half a brick
def walled(column, row, grass):
    sides = opened(column, row)
    for side, step in (('left', -1), ('right', 1)):
        beside = column + step
        sides[side] = sides[side] or capped(beside, row) or grassy(beside, row, grass)

    return sides


def cap_piece(strip, x, open_):
    middle = strip.shape[1] - ENDS
    if open_['left'] and open_['right']:
        return strip[:CELL, middle + CELL * 2 + 1 :]

    starts = {'left': (middle, CELL), 'right': (middle + CELL, CELL + 1)}
    for edge, (start, width) in starts.items():
        if open_[edge]:
            return strip[:CELL, start : start + width]

    return strip[:CELL, x % middle : x % middle + CELL]


def lay_wall(canvas, tile, mortar, x, y, open_):
    height, width = tile.shape[:2]
    for row in range(CELL):
        for col in range(CELL):
            canvas[y + row, x + col] = tile[(y + row) % height, (x + col) % width]

    if open_['top']:
        canvas[y, x : x + CELL] = mortar

    if open_['left']:
        canvas[y : y + CELL, x] = mortar
        canvas[y + 1, x + 1] = canvas[y + CELL - 1, x + 1] = mortar

    if open_['right']:
        canvas[y : y + CELL, x + CELL] = mortar
        canvas[y + 1, x + CELL - 1] = canvas[y + CELL - 1, x + CELL - 1] = mortar


# a cap is laid after the wall left of it, so it lays that joint's line itself
def lay_cap(canvas, strip, mortar, column, row):
    x, y = column * CELL, row * CELL
    piece = cap_piece(strip, x, opened(column, row))
    visible = piece[..., 3] == 255
    canvas[y : y + CELL, x : x + piece.shape[1]][visible] = piece[visible]

    if solid(column - 1, row) and not capped(column - 1, row):
        canvas[y : y + CELL, x] = mortar


def lay_cell(canvas, pieces, column, row):
    tile, strip, mortar = pieces
    x, y, open_ = column * CELL, row * CELL, opened(column, row)
    grass = strip.shape[0] > CELL

    if open_['top']:
        lay_cap(canvas, strip, mortar, column, row)
    else:
        lay_wall(canvas, tile, mortar, x, y, walled(column, row, grass))

    if grassy(column, row, grass):
        canvas[y : y + CELL, x : x + CELL + 1] = strip[CELL:, : CELL + 1]

    if open_['bottom']:
        start = x + 1 if open_['left'] else x
        canvas[y + CELL, start : x + CELL] = mortar


def preview(name, strip):
    tile = np.asarray(Image.open(FOLDER / f'block-{name}.png').convert('RGBA'))
    mortar = rgba(KITS[name]['mortar'])

    rows, columns = len(SCENE), len(SCENE[0])
    canvas = np.zeros((rows * CELL + 1, columns * CELL + 1, 4), dtype=np.uint8)
    canvas[...] = rgba(BACKDROP)

    for row in range(rows):
        for column in range(columns):
            if solid(column, row):
                lay_cell(canvas, (tile, strip, mortar), column, row)

    picture = Image.fromarray(canvas)

    return picture.resize((picture.width * 6, picture.height * 6), Image.NEAREST)
