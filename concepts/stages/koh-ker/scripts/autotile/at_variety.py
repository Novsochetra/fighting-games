"""The odd stones that break a wall's grid: a stone streaked with the lichen of the block's own
weathered edge, one with moss in its foot joint, a chipped corner, a crack, a course split into two
half-height stones, a stone split into two narrow ones, and a darker weathered stone. Each keeps its
joint on its last column and row, so it sits in a wall like any fill.
"""
import random

import numpy as np

CELL, HALF = 16, 8


def joint_colour(cell):
    return cell[CELL - 1, CELL // 2].copy()


def scaled(cell, factor, rows=slice(None), columns=slice(None)):
    out = cell.copy()
    area = out[rows, columns].astype(np.float64)
    area[..., :3] *= factor
    out[rows, columns] = np.clip(np.rint(area), 0, 255).astype(np.uint8)

    return out


def lichen_stone(edge, fill, side):
    # an edge cell of the block, its outline given back the fill's own edge, is a streaked fill
    out = edge.copy()
    column = 0 if side == 'left' else CELL - 1
    out[:, column] = fill[:, column]

    return out


def mossy_stone(bottom, fill):
    # the block's foot stone, its outline given back the fill's joint, the moss left in the joint
    out = bottom.copy()
    row = out[CELL - 1].astype(int)
    moss = (row[:, 1] > row[:, 0] * 1.05) & (row[:, 1] > row[:, 2] * 1.1)
    out[CELL - 1] = np.where(moss[:, None], out[CELL - 1], fill[CELL - 1])
    out[:, CELL - 1] = fill[:, CELL - 1]
    out[..., 3] = 255

    return out


def chipped(fill, chooser):
    # one corner knocked off: the joint's dark steps into the stone, its broken edge lit
    out = fill.copy()
    dark = joint_colour(fill)
    flip_x, flip_y = chooser.random() < 0.5, chooser.random() < 0.5
    for i, width in enumerate((4, 3, 2, 1)):
        y = CELL - 2 - i if flip_y else i
        for j in range(width):
            x = CELL - 2 - j if flip_x else j
            out[y, x] = dark
        edge_x = CELL - 2 - width if flip_x else width
        out[y, edge_x, :3] = np.clip(fill[y, edge_x, :3].astype(int) * 1.12, 0, 255)

    return out


def cracked(fill, chooser):
    out = fill.copy()
    dark = joint_colour(fill)
    x, y = chooser.randrange(3, 7), 1
    while y < CELL - 2 and 0 < x < CELL - 2:
        out[y, x] = dark
        lit = out[y, x + 1].astype(int)
        out[y, x + 1, :3] = np.clip(lit[:3] * 1.1, 0, 255)
        x += chooser.choice((0, 1, 1))
        y += 1

    return out


def half_courses(upper, lower):
    # two half-height stones: each its own lit top, body and shaded foot, a joint between
    rows = [*range(0, 7), CELL - 1]
    low_rows = [0, 1, 2, 3, 12, 13, 14, CELL - 1]

    return np.concatenate([upper[rows], lower[low_rows]], axis=0)


def narrow_pair(left, right):
    columns = [*range(0, 7), CELL - 1]
    right_columns = [0, 1, 2, 3, 12, 13, 14, CELL - 1]

    return np.concatenate([left[:, columns], right[:, right_columns]], axis=1)


def special_fills(parts, seed=11):
    chooser = random.Random(seed)
    fills = parts['c']

    def fill(i):
        return fills[i % len(fills)]

    return [
        lichen_stone(parts['l'][0], fill(1), 'left'),
        lichen_stone(parts['r'][-1], fill(2), 'right'),
        mossy_stone(parts['b'][0], fill(3)),
        chipped(fill(4), chooser),
        cracked(fill(5), chooser),
        half_courses(fill(6), fill(0)),
        narrow_pair(fill(7), fill(2)),
        scaled(lichen_stone(parts['l'][-1], fill(3), 'left'), 0.86),
    ]
