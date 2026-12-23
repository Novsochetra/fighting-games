"""Carving worked out in lines, not pixels: a leaf, a field and how far a pixel is from an edge keep their
shape and their light at any size and any lean."""
import numpy as np

from bm_kit_matter import LIGHT
from bm_props_matter import put
from bm_props_shapes import ringed


def leaf(out, root, tip, wide, ink='stone', base=0.56, blunt=0.62):
    """A pointed leaf from `root` to `tip`: its lit half, its shaded half, a rib between them."""
    root, tip = np.asarray(root, float), np.asarray(tip, float)
    long = np.hypot(*(tip - root))
    along = (tip - root) / long
    side = np.array([along[1], -along[0]])
    y, x = np.mgrid[0:out.height, 0:out.width]
    length = ((x - root[0]) * along[0] + (y - root[1]) * along[1]) / long
    across = (x - root[0]) * side[0] + (y - root[1]) * side[1]
    share = np.clip(length, 0, 1)
    half = wide / 2 * np.clip(1.5 * (1 - share) ** blunt * (share + 0.12) ** 0.32, 0, 1)
    inside = (length >= -0.02) & (length <= 1.02) & (np.abs(across) <= half + 0.3)
    faces = np.sign(across) * (side @ LIGHT)
    light = base + faces * 0.24 + (share - 0.5) * 0.14 + np.where(np.abs(across) < 0.55, 0.14, 0)

    return put(out, ringed(np.where(inside, np.clip(light, 0.16, 1), np.nan)), ink)


def nearest(points, size):
    """How far each pixel is from a line through `points`, and on which side of it."""
    y, x = np.mgrid[0:size[1], 0:size[0]].astype(float)
    best, side = np.full(x.shape, 1e9), np.zeros(x.shape)
    for (left, top), (right, foot) in zip(points, points[1:]):
        run, fall = right - left, foot - top
        share = np.clip(((x - left) * run + (y - top) * fall) / max(run * run + fall * fall, 1e-6), 0, 1)
        away_x, away_y = x - left - share * run, y - top - share * fall
        far = np.hypot(away_x, away_y)
        closer = far < best
        best = np.where(closer, far, best)
        side = np.where(closer, (away_x * LIGHT[0] + away_y * LIGHT[1]) / np.maximum(far, 0.5), side)

    return best, side


def filled(out, points, light, ink='stone'):
    """A flat field inside a closed line."""
    y, x = np.mgrid[0:out.height, 0:out.width]
    inside = np.zeros(x.shape, bool)
    closed = [*points, points[0]]
    for (left, top), (right, foot) in zip(closed, closed[1:]):
        if top != foot:
            crosses = (top > y) != (foot > y)
            inside ^= crosses & (x < (right - left) * (y - top) / (foot - top) + left)

    return put(out, np.where(inside, light, np.nan), ink)
