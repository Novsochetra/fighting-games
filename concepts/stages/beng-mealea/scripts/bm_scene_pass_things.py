"""What stands in the passages, lit as whole things: a round of light lies on the wall behind them, and none of them is
ever cut in two by its edge. One near the lamp is warm all over, by one step or two, and the side a thing turns to the
flame has a warm rim, brightest where the flame is level with it; of one farther off there is only that. Where each stands is
`sheets/pass-placed.json` (bm_scene_pass_unlit.mjs).
"""
import json
from pathlib import Path

import numpy as np
from PIL import Image

from bm_art import BACKDROPS, home_of
from bm_scene_pass_amber import STEPS, WEIGHTS
from bm_scene_pass_parts import LEFT, TALL, WIDE

PLACED = Path(__file__).resolve().parent.parent / 'sheets/pass-placed.json'
# built of stones as the wall is, and lit stone by stone with it; the roof that slid has its own light
# (bm_scene_pass_underside.py), and a lamp's own stand is all in its light
BUILT = (
    'pass-niche', 'pass-slid', 'pass-buried', 'pass-heap', 'pass-shoring', 'pass-window', 'pass-lamp', 'pass-puddle', 'pass-leaves', 'pass-marigolds',
    'pass-cornice', 'pass-walk', 'pass-shelf', 'pass-chips', 'pass-arcade',
)
# but for the block one lamp stands on, which is lit as a thing is
STANDS_BEFORE = 'pass-lamp-block'
# how deep a rim is, the thing's own line first, and how many steps over its thing each row of it is
RIM = (3.4, 3.2, 2, 0.8)
# a thing's line, which is nobody's
DARK = 0.2
# how much of a lamp's light an end of a thing has to have for its rim to take it, and how many steps all of it has for
# what its middle has
FOUND, STANDS = 0.12, 5.4


def placed():
    """Every piece of the zone in the order it is drawn: its picture, and where it lies on the wall's own canvas."""
    for file, left, top, _ in json.loads(PLACED.read_text()):
        solid = np.asarray(Image.open(home_of(BACKDROPS / file)).convert('RGBA'))[..., 3] > 128
        out = np.zeros((TALL, WIDE), bool)
        rows, across = np.nonzero(solid)
        rows, across = rows + top, across + left - LEFT
        seen = (rows >= 0) & (rows < TALL) & (across >= 0) & (across < WIDE)
        out[rows[seen], across[seen]] = True
        yield file, out


def is_built(file):
    return any(name in file for name in BUILT) and STANDS_BEFORE not in file


def built():
    return [(file, there) for file, there in placed() if is_built(file)]


def things():
    """Every thing on the wall's own canvas by a number, 0 where there is none, and how many there are."""
    names, count = np.zeros((TALL, WIDE), int), 1
    for file, there in placed():
        names[there] = 0 if is_built(file) else count
        count += 1

    return names, count


def toward(flame, shape=(TALL, WIDE), left=LEFT):
    """For every pixel the way to the flame, a pixel long."""
    y, x = np.mgrid[0:shape[0], left:left + shape[1]].astype(float)
    across, down = flame[0] - x, flame[1] - 2 - y
    far = np.maximum(np.hypot(across, down), 1)

    return down / far, across / far


def looked_at(values, way, far):
    """What of `values` lies `far` pixels off every pixel, the `way` it is turned."""
    rows, across = np.indices(values.shape)
    y = np.clip((rows + way[0] * far).round().astype(int), 0, values.shape[0] - 1)
    x = np.clip((across + way[1] * far).round().astype(int), 0, values.shape[1] - 1)

    return values[y, x]


def rim_of(names, way):
    """How many pixels in from its thing's edge each pixel is, on the side that is turned `way`; 0 for more than a
    rim's. A crack or a rope across a thing is no edge of it."""
    out = np.zeros(names.shape, int)
    for deep in range(len(RIM), 0, -1):
        out[(names > 0) & (looked_at(names, way, deep) != names)] = deep

    return out


def lit_whole(names, count, share, light, flame, left=LEFT, most=3):
    """The step of light every pixel of the things takes, where `share` is how near the flame each is; `most` is what all
    of a thing takes at the most."""
    size = np.maximum(np.bincount(names.ravel(), minlength=count), 1)
    middle = np.bincount(names.ravel(), share.ravel(), minlength=count) / size
    nearest = np.zeros(count)
    np.maximum.at(nearest, names.ravel(), share.ravel())
    lit = nearest > FOUND
    whole = np.minimum(np.floor(middle * STANDS), most)
    deep = rim_of(names, toward(flame, names.shape, left)) * (light > DARK)
    more = np.array((0, *RIM))[deep] * np.clip(share * 2.1, 0, 1)
    out = np.where((names > 0) & lit[names], whole[names] + more, 0)

    return out.round().clip(0, STEPS).astype(int)


def alone(rgb, solid, flame, reach, most=3):
    """The same for one thing in its own picture, with the flame at (across, down) from its corner."""
    y, x = np.indices(solid.shape)
    share = np.clip(1.02 - np.hypot(x - flame[0], y - flame[1] + 2) / reach, 0, 1)

    return lit_whole(solid.astype(int), 2, share, rgb @ WEIGHTS, flame, 0, most)
