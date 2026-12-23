"""An arm or a leg drawn round its bones, for the poses no picture shows: lit from the upper left like the painted
ones, in three tones of its own."""
import numpy as np

from bm_raider_inks import CLEAR

LIGHT = (-0.6, 0.8)


def nearest_bone(spots, joints, widths):
    """For every pixel, by the bone it lies nearest: how far out it is from the bone's middle (1 is its edge),
    to which side, and how far along the limb."""
    x, y = spots
    out, side, along = np.full(x.shape, np.inf), np.zeros((2, *x.shape)), np.zeros(x.shape)
    gone = 0
    for (start, end), (thick, thin) in zip(zip(joints, joints[1:]), zip(widths, widths[1:])):
        way = np.subtract(end, start)
        long = max(np.hypot(*way), 0.01)
        part = np.clip(((x - start[0]) * way[0] + (y - start[1]) * way[1]) / long**2, 0, 1)
        away = np.stack([x - start[0] - part * way[0], y - start[1] - part * way[1]])
        far = np.hypot(*away) / (thick + (thin - thick) * part)
        nearer = far < out
        out = np.where(nearer, far, out)
        side = np.where(nearer, away / np.maximum(np.hypot(*away), 0.01), side)
        along = np.where(nearer, gone + part * long, along)
        gone += long

    return out, side, along


def limb(stage, joints, widths, tones, creases=0, shine=0.3, light=LIGHT):
    """`joints` from shoulder or hip on, half its width at each, `tones` its light, its own colour and its shade.
    With `creases`, a seam a step darker runs round it every so many pixels; `shine` narrows its
    light, and `light` turns it."""
    out, side, along = nearest_bone(stage.spots(), joints, widths)
    lit = np.clip(out, 0, 1) * (side[0] * light[0] + side[1] * light[1])
    tone = np.where(lit > shine, 0, np.where(lit < -0.42, 2, 1))
    if creases:
        tone = np.minimum(tone + (np.floor(along) % creases == creases - 1), 2)

    inks = np.array([stage.inks.at[name] for name in tones])

    return np.where(out <= 1, inks[tone], CLEAR)
