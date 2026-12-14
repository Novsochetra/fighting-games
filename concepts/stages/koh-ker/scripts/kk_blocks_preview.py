"""A small test ground laid from a kit atlas with the game's own piece rules (tile-ground.js): steps
up and down, a pit, a pillar, a ledge and a tread, so a block sheet's kit is judged joined up
before it goes into the game.
"""
from PIL import Image

from kit_cells import BLOCK

CELLS = {
    'top': (0, 0, 8), 'fill': (1, 0, 8), 'deep': (2, 0, 8), 'capL': (3, 0, 1), 'capR': (3, 1, 1),
    'faceL': (3, 2, 2), 'faceR': (3, 4, 2), 'innerL': (3, 6, 1), 'innerR': (3, 7, 1), 'under': (4, 0, 6),
    'underL': (4, 6, 1), 'underR': (4, 7, 1), 'hang': (5, 0, 8), 'half': (6, 0, 4), 'ledgeL': (6, 4, 1),
    'ledgeM': (6, 5, 2), 'ledgeR': (6, 7, 1), 'back': (7, 0, 8),
}
# the ground's height in blocks over the floor of the picture, column by column (0: a pit)
HEIGHTS = [3, 3, 3, 4, 4, 5, 5, 5, 3, 3, 0, 0, 3, 3, 7, 3, 3, 4, 4, 4, 2, 2, 2, 2]
ROWS = 10
# a floating ledge, three blocks long: (first column, row from the top)
LEDGE = (19, 2)
SKY = (52, 70, 78, 255)


def cell(atlas, piece, seed):
    row, first, count = CELLS[piece]
    x = (first + seed % count) * BLOCK

    return atlas.crop((x, row * BLOCK, x + BLOCK, (row + 1) * BLOCK))


def top_piece(height, left, right):
    if left < height:
        return 'capL'

    if right < height:
        return 'capR'

    if left > height:
        return 'innerL'

    return 'innerR' if right > height else 'top'


def course_piece(course, top_row, left_top, right_top):
    if left_top > top_row + course:
        return 'faceL'

    if right_top > top_row + course:
        return 'faceR'

    return 'deep' if course > 2 else 'fill'


def column_pieces(column):
    height = HEIGHTS[column]
    left = HEIGHTS[column - 1] if column else height
    right = HEIGHTS[column + 1] if column + 1 < len(HEIGHTS) else height
    top_row = ROWS - height

    yield top_row, top_piece(height, left, right)
    for course in range(1, height):
        yield top_row + course, course_piece(course, top_row, ROWS - left, ROWS - right)


def ledge_pieces():
    first, row = LEDGE

    yield first, row, 'ledgeL'
    yield first + 1, row, 'ledgeM'
    yield first + 2, row, 'ledgeR'
    for column in range(first, first + 3):
        yield column, row + 1, 'hang'


def preview(atlas, scale=4):
    out = Image.new('RGBA', (len(HEIGHTS) * BLOCK, ROWS * BLOCK), SKY)
    for column in range(len(HEIGHTS)):
        for row, piece in column_pieces(column):
            out.alpha_composite(cell(atlas, piece, column * 7 + row * 3), (column * BLOCK, row * BLOCK))

    for column, row, piece in ledge_pieces():
        out.alpha_composite(cell(atlas, piece, column), (column * BLOCK, row * BLOCK))

    return out.resize((out.width * scale, out.height * scale), Image.Resampling.NEAREST)
