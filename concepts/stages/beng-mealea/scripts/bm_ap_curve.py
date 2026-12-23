"""Curves through a few points, on the pixels of a grid: what her locks and the thorns are drawn along."""
import numpy as np
from scipy.spatial import cKDTree


def smooth(points, dots=8):
    """A curve through the points, dense enough that no pixel is missed."""
    points = np.asarray(points, float)
    ends = np.concatenate([[2 * points[0] - points[1]], points, [2 * points[-1] - points[-2]]])
    before, here, there, after = (ends[i : len(ends) - 3 + i][:, None] for i in range(4))
    share = (np.arange(dots) / dots)[None, :, None]
    curve = 0.5 * (2 * here + (there - before) * share + (2 * before - 5 * here + 4 * there - after) * share**2
                   + (3 * here - before - 3 * there + after) * share**3)

    return np.concatenate([curve.reshape(-1, 2), points[-1:]])


def measured(curve):
    """How far along each dot lies, 0 to 1, and which way is left of the way it runs."""
    steps = np.diff(curve, axis=0)
    lengths = np.hypot(*steps.T)
    along = np.concatenate([[0], np.cumsum(lengths)]) / max(lengths.sum(), 1e-6)
    ways = np.gradient(curve, axis=0)
    ways /= np.maximum(np.hypot(*ways.T), 1e-6)[:, None]

    return along, np.column_stack([ways[:, 1], -ways[:, 0]])


def line_through(dots):
    """The pixels of a line one thick, with no corner filled in."""
    pixels = []
    for x, y in np.round(dots).astype(int):
        if not pixels or pixels[-1] != (x, y):
            pixels.append((x, y))

    kept = pixels[:1]
    for i in range(1, len(pixels) - 1):
        (left, top), (right, low) = kept[-1], pixels[i + 1]
        if abs(right - left) != 1 or abs(low - top) != 1:
            kept.append(pixels[i])

    return kept + pixels[-1:]


def around(grid, points, reach):
    """Every pixel within `reach` of the curve: its row and column, how far along the curve it lies,
    how far to the left of it, which way left is there, and the curve."""
    curve = smooth(points)
    along, left = measured(curve)
    high, wide = grid.shape
    low = np.maximum(np.floor(curve.min(0) - reach).astype(int), 0)
    far = np.minimum(np.ceil(curve.max(0) + reach).astype(int) + 1, (wide, high))
    x, y = (part.ravel() for part in np.meshgrid(np.arange(low[0], far[0]), np.arange(low[1], far[1])))
    pixels = np.column_stack([x, y])
    distance, nearest = cKDTree(curve).query(pixels, distance_upper_bound=reach)
    near = np.isfinite(distance)
    pixels, nearest = pixels[near], nearest[near]
    offset = ((pixels - curve[nearest]) * left[nearest]).sum(-1)

    return pixels[:, 1], pixels[:, 0], nearest, np.copysign(distance[near], offset), left[nearest], along, curve
