"""The edges of a kit, cut out of its own wall along the dark joints, so a side, a foot or a tooth is whole
stones with a dark line round them and never a ruled strip.
"""
import numpy as np

from sp_kits_colour import SHADE, light
from sp_kits_quilt import path

CELL = 16
OUTLINE = SHADE * 0.62


def way_down(values, low, high, wanted=None, pull=0.0, wander=1.0):
    """For each row, the column between `low` and `high` where the wall is darkest; `wanted` pulls it."""
    cost = light(values)[:, low:high] ** 1.2 * wander + 6
    if wanted is not None:
        cost = cost + pull * (np.arange(low, high)[None] - np.asarray(wanted)[:, None]) ** 2

    # twice over, so the way ends in the column it began in
    middle = path(np.concatenate([cost, cost, cost]))

    return low + middle[len(cost):2 * len(cost)]


def cells_across(count):
    return np.arange(count)[None]


def left_rim(wall, reach=(0, 4), deep=(7, 13), lit=26, turned=0.0):
    """`wall` is (rows, 16, 3): its left edge as it stands in the air, clear past its first stones."""
    outer = way_down(wall, *reach)
    inner = way_down(wall, *deep)
    across = cells_across(wall.shape[1])
    out = np.dstack([wall, np.full(wall.shape[:2], 255.0)])
    from_edge = across - outer[:, None]
    stone = light(wall) > 34
    for step, share in ((1, 1.0), (2, 0.45)):
        out[(from_edge == step) & stone, :3] += lit * share

    dark = (from_edge >= 1) & (from_edge <= 6)
    if turned:
        ease = np.clip(1 - (from_edge - 1) / 6, 0, 1) * turned
        shaded = SHADE + (out[..., :3] - SHADE) * (1 - ease[..., None])
        out[..., :3] = np.where(dark[..., None], shaded, out[..., :3])

    out[from_edge == 0, :3] = OUTLINE
    # the outline has no gap where the way steps sideways
    steps = np.abs(outer - np.roll(outer, 1))
    for y in np.flatnonzero(steps > 1):
        low, high = sorted((outer[y], outer[y - 1]))
        out[y, low:high + 1, :3] = OUTLINE

    out[..., 3] = np.where((from_edge >= 0) & (across <= inner[:, None]), 255, 0)

    return np.clip(out, 0, 255)


def right_rim(wall, **looks):
    return left_rim(wall[:, ::-1], **looks)[:, ::-1]


def foot_rim(wall, reach=(0, 4), deep=(6, 12), shaded=0.35):
    """`wall` is (16, length, 3): the last course of a mass, its underside broken, in the shade."""
    upright = wall[::-1].transpose(1, 0, 2)
    rim = left_rim(upright, reach=reach, deep=deep, lit=0, turned=shaded)

    return rim.transpose(1, 0, 2)[::-1]


def over(under, top):
    """Hard pixels on hard pixels; the shadow under a coping is the only soft thing."""
    alpha = top[..., 3:4] / 255
    held = under[..., 3:4] / 255
    both = alpha + held * (1 - alpha)
    rgb = (top[..., :3] * alpha + under[..., :3] * held * (1 - alpha)) / np.maximum(both, 1e-6)

    return np.dstack([rgb, both * 255])


def clear(rows=CELL, columns=CELL):
    return np.zeros((rows, columns, 4))


def rounded(cell, corner, steps):
    """Clears what a round corner leaves out, and draws the outline on round it."""
    out = cell.copy()
    size = len(cell)
    for i, count in enumerate(steps):
        y = i if corner[0] == 't' else size - 1 - i
        columns = np.arange(count) if corner[1] == 'l' else size - 1 - np.arange(count)
        out[y, columns] = 0
        edge = count if corner[1] == 'l' else size - 1 - count
        out[y, edge] = [*OUTLINE, 255]

    return out


def mirrored(cell):
    return cell[:, ::-1]
