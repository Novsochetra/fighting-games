"""The Laterite Cut's ground as the game lays it, pixel for pixel, for pictures that must join it with
no seam: the kit's fill in the world's own pixels, its shade with depth, the gravel of its top and the
teeth that hang under it. Columns are offsets in the zone, rows rows of the screen."""
import math

import numpy as np
from PIL import Image

from pd_art import BACKDROPS

ZONE_LEFT = 4656
HEIGHT = 216
# the kit's own shade (`pdCut` in the theme) and how much of it the deepest ground takes
DEPTH = np.array((42, 16, 16), float)
DEPTH_MAX = 0.34
# the zone's floors, `[block, rise]` as its spec has them, and the road on past its end wall
FLOORS = [(-20, 48), (0, 48), (4, 64), (14, 80), (17, 40), (18, 0), (22, 24), (23, 48), (24, 80), (28, 48),
          (36, 80), (38, 56), (39, 48), (40, 40), (42, 32), (47, 64), (48, 72), (49, 64), (59, 16), (61, 48), (64, 32), (71, 112), (72, 48)]
REACH = 6


def kit_picture(name):
    return np.asarray(Image.open(BACKDROPS / f'{name}-pd-cut.png').convert('RGBA')).astype(float)


def surface(block):
    rise = [rise for start, rise in FLOORS if start <= block][-1]

    return 184 - rise


def smoothed(block):
    """The engine's depth is measured from the surface eased with six blocks either side."""
    near = range(-REACH, REACH + 1)
    weights = [REACH + 1 - abs(step) for step in near]

    return sum(surface(block + step) * weight for step, weight in zip(near, weights)) / sum(weights)


def depth_alphas(block):
    """How much of the kit's shade lies on each row of one block's column, in bands of two."""
    top, base = surface(block), smoothed(block)
    alphas = np.zeros(HEIGHT)
    row = max(top, math.ceil(base + 24))
    while row < HEIGHT:
        alpha = DEPTH_MAX * min(1, max(0, (row - base - 24) / 48))
        if alpha >= DEPTH_MAX:
            alphas[row:] = alpha
            break
        alphas[row:row + 2] = alpha
        row += 2

    return alphas


def ground(left, right, top, foot, shade=True):
    """The kit's wall over columns `left` to `right` and rows `top` to `foot`, as it is laid there."""
    fill = kit_picture('fill')
    rows = np.arange(top, foot)
    columns = np.arange(left, right)
    out = fill[rows[:, None] % fill.shape[0], (ZONE_LEFT + columns[None]) % fill.shape[1]].copy()
    if shade:
        for i, column in enumerate(columns):
            alphas = depth_alphas(column // 16)[top:foot, None]
            out[:, i, :3] = out[:, i, :3] * (1 - alphas) + DEPTH * alphas

    return out


def top_run(left, right):
    """The gravel and tufts of a top laid over those columns: 16 rows of tufts over the walk line,
    then 16 of gravel, by the world's column as the kit lays its run of four cells."""
    atlas = kit_picture('kit')
    columns = (ZONE_LEFT + np.arange(left, right)) % 64 + 16

    return np.concatenate([atlas[0:16, columns], atlas[16:32, columns]])


def fringe_run(left, right):
    """The teeth that hang under an underside there, their first row 5 up in the rock."""
    fringe = kit_picture('fringe')

    return fringe[:, (ZONE_LEFT + np.arange(left, right)) % fringe.shape[1]]


def over(under, top):
    """`top` laid on `under`, both float RGBA of one size."""
    alpha = top[..., 3:4] / 255
    out = under.copy()
    out[..., :3] = under[..., :3] * (1 - alpha) + top[..., :3] * alpha
    out[..., 3] = np.maximum(under[..., 3], top[..., 3])

    return out
