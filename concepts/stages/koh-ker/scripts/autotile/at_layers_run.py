"""Koh Ker's painted layers and set pieces mended for the quality rounds, each read from git HEAD so
this can run again:

    python3 at_layers_run.py

- the far tier and the tier wall (`at_layers.py`), the far tier seated on the wall;
- `upper-far`: three far terraces with sky between, their tops clean ledges;
- `upper-front`: its hay tufts stood on nothing, so it is left empty;
- `back-tunnel`, the looters' tunnel wall: lighter and warmer, so a dark hero reads on it;
- `shaft-low` and `shaft-corner-tier`, the painted wall behind the crane yard: its brick band a
  step lighter, so the fighters in front of it read;
- `dress/red-gate`: the dark inside of its doorway lifted to a warm brown, its rim kept;
- `dress/spout-*`: the spout's stone turned as the laterite kit was, so it sits in the quay.
"""
import random

import numpy as np
from PIL import Image
from scipy import ndimage

from at_colour import BACKDROPS
from at_dress import committed
from at_layers import broken_top, crumbling, far_tier, filled, profile, solid_stone
from at_match import shifted


# the far band over the Upper Tiers as three far terraces with sky between (its 900 px repeat)
TERRACES = ((40, 300), (390, 610), (700, 860))


def far_band(values, chooser):
    # every column cut at least 3 rows down, past the painting's speckled top, to a clean ledge
    out = values.copy()
    keep = np.zeros(values.shape[1], dtype=bool)
    for start, end in TERRACES:
        keep[start:end] = True
    out[:, ~keep, 3] = 0
    drop = profile(values.shape[1], chooser, 3, 12)
    for start, end in TERRACES:
        drop = np.maximum(drop, crumbling(values.shape[1], start, end - 1, chooser, reach=18, height=16))

    return despiked(solid_stone(broken_top(unspecked(out), drop, lit=1.02), contrast=1.15, value=0.97))


def unspecked(values):
    # lone pixels left in the sky by a painting's ragged end go
    solid = values[..., 3] > 0
    padded = np.pad(solid, 1)
    around = sum(np.roll(np.roll(padded, dy, 0), dx, 1) for dy in (-1, 0, 1) for dx in (-1, 0, 1))[1:-1, 1:-1]
    out = values.copy()
    out[solid & (around <= 2), 3] = 0

    return out


def despiked(values, passes=3):
    # a column standing a pixel or more above both its neighbours is cut to the higher of them
    out = unspecked(values)
    for _ in range(passes):
        solid = out[..., 3] > 0
        tops = np.where(solid.any(axis=0), solid.argmax(axis=0), out.shape[0])
        for x in range(1, out.shape[1] - 1):
            level = min(tops[x - 1], tops[x + 1])
            if tops[x] < level:
                out[tops[x]:level, x, 3] = 0

    return out


def lit_tunnel(values, chooser):
    out = values.astype(np.float64)
    out[..., :3] = out[..., :3] * 1.4 + np.array([14, 8, 0])

    return np.clip(np.rint(out), 0, 255).astype(np.uint8)


def emptied(values, chooser):
    return np.zeros_like(values)


def lighter_brick(values, chooser):
    out = values.astype(np.float64)
    red, green = out[..., 0], out[..., 1]
    brick = (out[..., 3] > 0) & (red > green * 1.45) & (red > 60)
    out[brick, :3] = out[brick, :3] * 1.22 + np.array([10, 8, 6])

    return np.clip(np.rint(out), 0, 255).astype(np.uint8)


def lit_doorway(values, chooser):
    out = values.astype(np.float64)
    dark = (values[..., 3] > 0) & (values[..., :3].astype(int).sum(axis=2) < 110)
    labels, count = ndimage.label(dark)
    sizes = ndimage.sum(dark, labels, range(1, count + 1))
    inside = ndimage.binary_erosion(labels == int(np.argmax(sizes)) + 1)
    out[inside, :3] = out[inside, :3] * 1.7 + np.array([30, 18, 10])

    return np.clip(np.rint(out), 0, 255).astype(np.uint8)


def laterite_turned(values, chooser):
    # the laterite kit's own turn (at_kits.py), on the stone only: water stays as painted
    blue = values[..., 2].astype(int) > values[..., 0].astype(int)
    turned = shifted({'piece': values}, 0.035, 0.8, 0.88)['piece']
    turned[blue] = values[blue]

    return turned


MENDS = {
    'tiers-far': lambda values, chooser: unspecked(far_tier(values, chooser)),
    'tiers-wall': filled,
    'upper-far': far_band,
    'upper-front': emptied,
    'back-tunnel': lit_tunnel,
    'shaft-low': lighter_brick,
    'shaft-corner-tier': lighter_brick,
    'dress/red-gate': lit_doorway,
    **{f'dress/spout-{frame}': laterite_turned for frame in range(4)},
}

if __name__ == '__main__':
    for name, mend in MENDS.items():
        path = BACKDROPS / f'{name}.png'
        Image.fromarray(mend(committed(path), random.Random(name)), 'RGBA').save(path, optimize=True)
        print('mended', name)
