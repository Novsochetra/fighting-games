"""Laying the stock of stone onto the road's own picture: a strip beside a strip and a strip over the
stones under it, each joined where the two differ least; shapes cut out; edges given a lit and a dark side.
"""
import numpy as np
from PIL import Image, ImageDraw

from pb_layers_cave_kit import best_line

TALL = 216


def blank(width, height=TALL):
    return np.zeros((height, width, 4), np.uint8)


def inside(shape, corners):
    mask = Image.new('L', (shape[1], shape[0]))
    ImageDraw.Draw(mask).polygon([tuple(corner) for corner in corners], fill=255)

    return np.asarray(mask) > 0


def apart(one, other):
    away = np.abs(one[..., :3].astype(int) - other[..., :3].astype(int)).sum(-1)

    return away + 400 * ((one[..., 3] > 0) != (other[..., 3] > 0))


def side_mask(under, over, shared):
    """`over` begins somewhere in its first `shared` columns, a line per row."""
    line = best_line(apart(under[:, :shared], over[:, :shared]))
    mask = np.ones(over.shape[:2], bool)
    for row, at in enumerate(line):
        mask[row, :at] = False

    return mask


def foot_mask(under, over, shared):
    """`over` ends somewhere in its last `shared` rows, a line per column."""
    line = best_line(apart(under[-shared:], over[-shared:]).T)
    mask = np.ones(over.shape[:2], bool)
    top = over.shape[0] - shared
    for column, at in enumerate(line):
        mask[top + at:, column] = False

    return mask


def lay(canvas, piece, x, row, left=0, foot=0):
    """`piece` with its first column at x and first row on `row`; `left` columns and `foot` rows of it are
    shared with what lies there already."""
    high, wide = piece.shape[:2]
    cut_left, cut_right = max(0, -x), min(wide, canvas.shape[1] - x)
    piece = piece[max(0, -row):min(high, canvas.shape[0] - row), cut_left:cut_right]
    place = canvas[max(0, row):max(0, row) + piece.shape[0], x + cut_left:x + cut_left + piece.shape[1]]
    shown = piece[..., 3] > 0
    if left:
        shown &= side_mask(place, piece, min(left, piece.shape[1]))
    if foot:
        shown &= foot_mask(place, piece, min(foot, piece.shape[0]))

    place[shown] = piece[shown]


def flipped(piece):
    return piece[:, ::-1].copy()
