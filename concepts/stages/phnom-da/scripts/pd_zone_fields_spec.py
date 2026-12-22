"""The road's own numbers, read from the zone's spec, so what is painted under a slab lies under it."""
import json
import subprocess
from functools import lru_cache

import numpy as np

from pd_art import GAME

SPEC = GAME.parent / 'src/data/missions/specs/21-phnom-da-fields-ground.js'
ZONE_LEFT, ROAD, PAD = 300, 184, 4
FOOT = 216


@lru_cache(maxsize=None)
def ground():
    script = f"import({json.dumps(SPEC.as_uri())}).then((m) => console.log(JSON.stringify([m.GROUND, m.HOLLOWS, m.BLOCKS])))"

    return json.loads(subprocess.run(['node', '-e', script], check=True, capture_output=True, text=True).stdout)


def span(first, last, left, right):
    """The columns of a stretch from world column `first` that lie between two offsets in the zone."""
    return slice(max(0, ZONE_LEFT + left - first), max(0, min(last - first, ZONE_LEFT + right - first)))


def surfaces(first, last):
    """The upper walk line's row in every world column from `first` to `last`."""
    steps, _, blocks = ground()
    out = np.full(last - first, ROAD)
    for block, rise in steps:
        out[max(0, ZONE_LEFT + block * 16 + PAD - first):] = ROAD - rise
    for left, right, top, _ in blocks:
        out[span(first, last, left, right)] = ROAD - top

    return out


def undersides(first, last):
    """The row the clay ends in over the air, in every world column; `FOOT` where it does not."""
    _, hollows, blocks = ground()
    out = np.full(last - first, FOOT)
    for left, right, rise in [*hollows, *([left, right, foot] for left, right, _, foot in blocks)]:
        out[span(first, last, left, right)] = ROAD - rise

    return out


def in_water(first, last):
    """Which columns of the ground go down into the flood: the posts, and the banks."""
    _, hollows, _ = ground()
    out = np.full(last - first, True)
    for left, right, _ in hollows:
        out[span(first, last, left, right)] = False

    return out
