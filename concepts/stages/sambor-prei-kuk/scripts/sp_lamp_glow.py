"""A zone lamp's light as the game lays it on stone (`src/render/tiles/stone-glow.js`), for what a script draws to
stand in that light: a piece of a lit floor that comes loose must not change its colour as it does.
"""
import numpy as np

RINGS = [(0.36, 1), (0.6, 0.66), (0.81, 0.38), (1, 0.18)]
FLATNESS, BELOW, MOST = 0.86, 0.4, 0.82
POOL = 1.2, 7, [(0.55, 0.95), (1, 0.5)]
# the theme's `lamp`, and its `sift`: the day down a cracked floor
LAMP, SIFT = np.array((255, 156, 88)) / 255, np.array((156, 196, 176)) / 255
GREY = np.array((0.3, 0.59, 0.11))


def ringed(far, rings):
    out = np.zeros_like(far)
    for edge, light in reversed(rings):
        out[far <= edge] = light

    return out


def light_at(lamp, xs, ys):
    x, y, reach, floor = lamp
    angle = np.arctan2(ys - y, xs - x)
    uneven = 1 + 0.07 * np.sin(angle * 3 + x) + 0.05 * np.sin(angle * 7 + x * 2.3)
    wall = ringed(np.hypot(xs - x, (ys - y) / FLATNESS) / reach / uneven, RINGS)
    wide, rows, rings = POOL
    pool = ringed(np.hypot((xs - x) / (reach * wide), (ys - floor - 1) / rows), rings)

    return np.maximum(np.where(ys > floor + 2, wall * BELOW, wall), pool)


def lit(values, left, top, lamp, strength, tint=LAMP):
    """`values` whose first pixel is at (`left`, `top`) of the zone, `lamp` its (x, y, reach, floor row)"""
    ys, xs = np.mgrid[0:values.shape[0], 0:values.shape[1]].astype(float)
    light = light_at(lamp, xs + left, ys + top)[..., None]
    colours = values[..., :3].astype(float)
    tone = (colours @ GREY)[..., None] * (1 + 0.95 * light) + 255 * 0.08 * light
    turn = MOST * (0.35 + 0.65 * light)
    glow = np.where(light > 0, colours * (1 - turn) + tone * tint * turn, colours)
    out = values.copy()
    out[..., :3] = np.clip(np.rint(colours * (1 - strength) + glow * strength), 0, 255)

    return out
