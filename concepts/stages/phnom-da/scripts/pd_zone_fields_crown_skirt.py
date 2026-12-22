"""What hangs under a sugar palm's crown: the dead fans, folded and dry, its black fruit and the tapper's
bamboo; and how a fan's tones are edged and coloured."""
import numpy as np

from pd_dress_water_bamboo import BAMBOO
from pd_kit_matter import ramp
from pd_zone_fields_tools import line

DEAD = ramp('#2c2720', '#4a3f2d', '#6b5a3c', '#8d774e', '#ab9362')
FRUIT = ((92, 74, 76), (62, 48, 54), (40, 32, 38))


def unit(degrees):
    return np.array((np.cos(np.radians(degrees)), -np.sin(np.radians(degrees))))


def edged(tones):
    """One dark pixel round the fan, laid outside it."""
    solid = ~np.isnan(tones)
    ring = np.zeros_like(solid)
    for axis in (0, 1):
        for shift in (1, -1):
            ring |= np.roll(solid, shift, axis)
    out = np.where(ring & ~solid, 0.0, tones)

    return lone_out(out)


def lone_out(tones):
    """No stray pixel at a tip: a dark one that touches the leaf by one side only goes."""
    solid = ~np.isnan(tones)
    beside = sum(np.roll(solid, shift, axis).astype(int) for axis in (0, 1) for shift in (1, -1))

    return np.where(solid & (beside <= 1), np.nan, tones)


def coloured(out, tones, colours):
    solid = ~np.isnan(tones)
    steps = np.clip(np.nan_to_num(tones).round().astype(int), 0, len(colours) - 1)
    out[solid, :3] = colours[steps[solid]]
    out[solid, 3] = 255

    return out


# the dead fans: where each hangs from, which way (degrees), how long, how light, how many pleats
DEAD_FANS = ((34, 40, 236, 26, -0.6, 5), (43, 40, 303, 23, -0.9, 5), (36, 41, 257, 30, 0.3, 4), (42, 42, 281, 25, -0.3, 4))
SHUT = np.radians(12)


def dead_fan(out, spec, seed):
    """Dry and shut like an umbrella, hanging by its stalk: long pleats side by side, each torn off at a
    length of its own, the outer ones standing off."""
    left, top, degrees, long, light, count = spec
    way = unit(degrees)
    height, width = out.shape[:2]
    y, x = np.mgrid[0:height, 0:width] + 0.5
    along = (x - left) * way[0] + (y - top) * way[1]
    across = -(x - left) * way[1] + (y - top) * way[0]
    place = (across / np.maximum(1.5 + along * np.tan(SHUT) * 1.1, 1.5) + 1) / 2 * count
    pleat = np.clip(np.floor(place), 0, count - 1).astype(int)
    inside = place - pleat
    reach = long * np.random.default_rng(seed).uniform(0.62, 1.0, count)[pleat]
    leaf = (place >= 0) & (place < count) & (along > 0) & (along < reach * (1 - 0.22 * np.abs(2 * inside - 1)))
    leaf &= ~((inside > 0.72) & (along > long * 0.5))
    tones = 2.3 + light + np.where(inside < 0.5, 0.7, -0.8) - 1.3 * (along < 6) + 0.6 * (along > reach - 5)

    return coloured(out, edged(np.where(leaf, tones, np.nan)), DEAD)


def fruit(out, spots):
    for x, y in spots:
        for row in range(5):
            for column in range(5):
                if (row in (0, 4)) and (column in (0, 4)):
                    continue
                out[y + row, x + column] = (*FRUIT[min(2, (row + column) // 3)], 255)
        out[y + 1, x + 1] = (150, 132, 124, 255)

    return out


def tapper(out, x, y):
    """The bamboo that catches the palm's juice, hung by its cord."""
    line(out, (x + 1, y - 4), (x + 2, y), BAMBOO['s'])
    for row in range(9):
        out[y + row, x:x + 5] = [(*BAMBOO[letter], 255) for letter in 'ihmsi']
    out[y, x:x + 5] = (*BAMBOO['i'], 255)
    out[y + 5, x + 1:x + 4] = (*BAMBOO['d'], 255)

    return out
