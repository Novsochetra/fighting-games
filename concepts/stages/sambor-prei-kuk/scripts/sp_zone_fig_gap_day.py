"""The day that finds the gap in the undercroft's roof (`fx/fi-gap-day.png`, bright on black, added by the game):
four strands of one slanted beam from the upper left, no two as wide or as long, each starting where its own
break in the leaves is, so the beam has no straight side and no top edge.

    python3 sp_zone_fig_gap_day.py
"""
import numpy as np

from sp_dress_kit import dice
from sp_layers_east_light import FX, LEAF, stepped

SIZE = (112, 188)
# how far right it comes for each row down, as the zone's other beams do
SLANT = 0.36
# each strand's middle at the top, how wide it is there and at the floor, the row it begins on, its strength
STRANDS = [(20, 7, 20, 40, 0.5), (27, 10, 26, 22, 0.86), (35, 4, 12, 58, 0.46), (13, 3, 9, 74, 0.34)]
COMES_IN, DIES = 46, 22


def wavering(rows, rng, deep):
    """a slow wander, for a side that no leaf cuts straight"""

    return deep * sum(np.sin(rows / rng.uniform(9, 26) + rng.uniform(0, 6.3)) for _ in range(3)) / 3


def strand(x, y, spec, rng):
    middle, top, foot, begins, power = spec
    down = y / SIZE[1]
    half = (top + (foot - top) * down) / 2
    rows = np.arange(SIZE[1], dtype=float)
    left, right = (half * (1 + wavering(rows, rng, 0.34))[:, None] for _ in range(2))
    across = x - (middle + SLANT * y)
    share = np.where(across < 0, -across / left, across / right)
    body = np.clip(1.2 - share ** 2 * 1.2, 0, 1)
    comes = np.clip((y - begins + 10 * (1 - body)) / COMES_IN, 0, 1)

    return body * comes * np.clip((SIZE[1] - y) / DIES, 0, 1) * power


def beam():
    rng = dice('fi-gap-day')
    y, x = np.mgrid[0:SIZE[1], 0:SIZE[0]].astype(float)
    lit = [strand(x, y, spec, rng) for spec in STRANDS]
    strength = np.maximum.reduce(lit) + 0.35 * np.sort(lit, axis=0)[-2]
    # the dust in it hangs in drifts, thick here and thin there
    strength *= 0.86 + 0.14 * np.sin(y / 17 + x / 9) * np.sin(y / 7 - x / 21)
    motes = (rng.random(strength.shape) > 0.986) & (strength > 0.2)

    return stepped(np.clip(strength + motes * 0.3, 0, 1), LEAF, 0.25)


if __name__ == '__main__':
    beam().quantize(32).convert('RGB').save(FX / 'fi-gap-day.png', optimize=True)
