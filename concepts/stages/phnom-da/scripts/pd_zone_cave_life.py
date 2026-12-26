"""Roots let down through the Cave's roof over the squeeze."""
import numpy as np

from pd_hill_kit import picture_of
from pd_kit_cave import ROCK
from pd_zone_cave_day import ROOT


def roots(width, height, strands, seed):
    """Roots let down through a crack in the roof: a knot at the crack, fine ends that fray."""
    random = np.random.default_rng(seed)
    out = np.zeros((height, width, 4))
    for start, long in strands:
        out[0, max(start - 1, 0):start + 2] = (*ROCK[0], 255)
        at = float(start)
        for y in range(1, min(long, height)):
            at = np.clip(at + random.uniform(-0.55, 0.55), 0, width - 1)
            tone = 2 if y < long * 0.4 else 1 + (y % 5 == 0)
            out[y, int(round(at))] = (*ROOT[tone], 255)

    return picture_of(out)
