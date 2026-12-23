"""Things drawn along a curve: a root, a banana, a bent stalk. Lit by the way each spot of them faces,
grained along their length, thinning as they go."""
import numpy as np

from bm_kit_matter import LIGHT, noise
from bm_props_matter import put

STEPS = 420


def along(points, share):
    """A smooth line through points spread evenly along it."""
    points = np.asarray(points, float)
    knots = np.linspace(0, 1, len(points))
    slopes = np.gradient(points, knots, axis=0)
    i = np.clip((share * (len(points) - 1)).astype(int), 0, len(points) - 2)
    wide = knots[1]
    part = ((share - knots[i]) / wide)[..., None]
    first, last = points[i], points[i + 1]

    return first * (2 * part ** 3 - 3 * part ** 2 + 1) + last * (3 * part ** 2 - 2 * part ** 3) \
        + wide * (slopes[i] * (part ** 3 - 2 * part ** 2 + part) + slopes[i + 1] * (part ** 3 - part ** 2))


def nearest_on(line, size):
    """For every pixel the step of the line next to it, how far off it is, and that spot's own side."""
    y, x = np.mgrid[0:size[1], 0:size[0]].astype(float)
    ahead = np.gradient(line, axis=0)
    ahead = ahead / np.maximum(np.hypot(*ahead.T), 1e-6)[:, None]
    side = np.column_stack([-ahead[:, 1], ahead[:, 0]])
    away = np.stack([x, y], -1)[:, :, None] - line[None, None]
    step = np.hypot(away[..., 0], away[..., 1]).argmin(-1)
    off = np.take_along_axis(away, step[..., None, None], 2)[:, :, 0]
    past = (off * ahead[step]).sum(-1)

    return step, (off * side[step]).sum(-1), side[step] @ LIGHT, np.abs(past) < 1


def grow(out, points, thick, seed, ink='root', part=(0, 1), press=True, base=0.56, swell=0.22):
    """A line through `points`, `thick` (at its start, at its end). It swells and thins as a root does,
    its light edge bare, its shaded one drawn; `press` lets it throw a line of shade on what it lies on,
    and `part` draws only a stretch of it, for one that goes over and under another."""
    share = np.linspace(0, 1, STEPS)
    line = along(points, share)
    step, off, facing, beside = nearest_on(line, (out.width, out.height))
    rough = noise((STEPS, 16), (55, 16), seed)[0]
    half = np.maximum(0.5, np.interp(share, (0, 1), thick) * (1 + swell * rough) / 2)[step]
    within = beside & (share[step] >= part[0]) & (share[step] <= part[1])
    lit = off * np.sign(facing) / half
    if press:
        shadow = within & (lit < -1) & (np.abs(off) < half + 1.6) & (out.light > 0.12)
        out.light[shadow] = np.maximum(0.12, out.light[shadow] - 0.3)

    grain = noise((STEPS, 24), (26, 2.2), seed + 1)[np.clip(off * 2 + 12, 0, 23).astype(int), step]
    light = base + np.clip(lit, -1, 1) * 0.3 + grain * np.where(half > 2.4, 0.42, 0.2) * (half > 1.2)
    light = np.where((lit < -1 + 1.1 / half) & (half > 0.9), 0.06, light)

    return put(out, np.where(within & (np.abs(off) <= half), np.clip(light, 0.06, 0.96), np.nan), ink)
