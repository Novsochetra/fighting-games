"""Ground laid column by column from a height table in 8 px steps, as the game lays a road: each
column's courses run 16 px down from its own top, and each half of each 8 px band takes the piece
its side calls for. The first course over a drop of 16 px or more is a corner (`tl`/`tr`), over a
drop of 8 px a riser (`riserL`/`riserR`); lower courses show the side (`l`/`r`) in the bands that
stand above the neighbour's top, and fill below it. Free 8 px treads are `halfL`/`halfM`/`halfR`.
"""
import numpy as np

from at_tiler import CELL, DEPTH_SHADE, DEPTH_STEPS, HALF, kit, paste, seed_of


def first_piece(drop, side):
    if drop >= CELL:
        return 'tl' if side == 'left' else 'tr'

    return ('riserL' if side == 'left' else 'riserR') if drop >= HALF else 't'


def band_piece(top, band_top, neighbour, side):
    if neighbour > band_top:
        return 'l' if side == 'left' else 'r'

    return 'c'


def course_cell(cell, tops, column, course):
    top = tops[column]
    y = top + course * CELL
    seed = seed_of(column, y)
    out = np.zeros((CELL, CELL, 4), dtype=np.uint8)
    for side, columns, neighbour in (('left', slice(0, HALF), tops[max(column - 1, 0)]),
                                     ('right', slice(HALF, CELL), tops[min(column + 1, len(tops) - 1)])):
        for band in (0, 1):
            rows = slice(band * HALF, (band + 1) * HALF)
            if course == 0:
                name = first_piece(neighbour - top, side)
            else:
                name = band_piece(top, y + band * HALF, neighbour, side)
            out[rows, columns] = cell(name, seed)[rows, columns]

    return out


def lip_cell(cell, tops, column):
    top, seed = tops[column], seed_of(column, tops[column])
    out = cell('lip', seed).copy()
    if tops[max(column - 1, 0)] - top >= HALF:
        out[:, :HALF] = cell('lipL', seed)[:, :HALF]
    if tops[min(column + 1, len(tops) - 1)] - top >= HALF:
        out[:, HALF:] = cell('lipR', seed)[:, HALF:]

    return out


def shade_of(course):
    return next((steps for least, steps in DEPTH_STEPS if course >= least), 0) * DEPTH_SHADE


def treads(canvas, cell, placed):
    for column, y, width in placed:
        for i in range(width):
            name = 'halfOne' if width == 1 else 'halfL' if i == 0 else 'halfR' if i == width - 1 else 'halfM'
            paste(canvas, cell(name, seed_of(column + i, y)), (column + i) * CELL, y)
            paste(canvas, cell('lip', seed_of(column + i, y)), (column + i) * CELL, y - CELL)


def stepped(tops, kit_path, shade, height, placed=()):
    cell, _ = kit(kit_path)
    canvas = np.zeros((height, len(tops) * CELL, 4), dtype=np.float64)
    for column, top in enumerate(tops):
        for course in range((height - top) // CELL + 1):
            y = top + course * CELL
            piece = course_cell(cell, tops, column, course)[: max(0, height - y)]
            paste(canvas, piece, column * CELL, y)
            area = canvas[y:y + CELL, column * CELL:(column + 1) * CELL, :3]
            area[...] = area * (1 - shade_of(course)) + np.array(shade) * shade_of(course)
        paste(canvas, lip_cell(cell, tops, column), column * CELL, top - CELL)
    treads(canvas, cell, placed)

    return np.clip(np.rint(canvas), 0, 255).astype(np.uint8)
