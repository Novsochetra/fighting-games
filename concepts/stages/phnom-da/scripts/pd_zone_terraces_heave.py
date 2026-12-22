"""The first terrace's paving where the frangipani's roots have lifted it: the slabs stand off their bed of
brick on a wedge of black earth, and the finer roots show in it."""
import numpy as np

from pd_kit_matter import ramp
from pd_kit_terrace import PAVING
from pd_zone_terraces_wall import GROUND

EARTH = ramp('#1e1512', '#2e211a', '#43311f', '#5c4630')
ROOTLET = ramp('#6d5a42', '#927b58', '#b59d74')
SLAB = 7


def heaved(wall, left, right):
    """From `left` to `right` each run of one height is a slab on its wedge, thickest where the roots are."""
    random = np.random.default_rng(8)
    walk = wall.walk[left - wall.left:right - wall.left]
    cuts = [0] + [i for i in range(1, len(walk)) if walk[i] != walk[i - 1]] + [len(walk)]
    for start, end in zip(cuts, cuts[1:]):
        for step in range(start, end):
            share = (step - start + 1) / (end - start)
            deep = 2 + int(round(3.4 * share)) + int(random.random() < 0.2)
            wedge(wall, left + step, int(walk[step]), deep, random)
        rootlets(wall, left + start, left + end, int(walk[start]), random)
        edge(wall, left + start, int(walk[start]))

    return wall


def wedge(wall, x, rise, deep, random):
    for down in range(deep):
        row, column = GROUND - rise + SLAB + down - wall.top, x - wall.left
        tone = 0.4 + 1.6 * down / deep + random.normal(0, 0.5)
        wall.rgb[row, column] = EARTH[int(np.clip(round(tone), 0, 3))]
        wall.solid[row, column] = True


def rootlets(wall, left, right, rise, random):
    """Two or three fine roots out of the wedge, down over the first course."""
    for x in random.integers(left + 1, right - 1, 3):
        long = int(random.integers(4, 11))
        for down in range(long):
            row = GROUND - rise + SLAB + 1 + down - wall.top
            column = int(x) + int(round(0.9 * np.sin(down / 2.3 + x))) - wall.left
            wall.rgb[row, column] = ROOTLET[2 - down * 3 // long]


def edge(wall, x, rise):
    """The end of a lifted slab, turned to the light: its corner worn, its broken face paler."""
    for down in range(1, SLAB - 1):
        wall.rgb[GROUND - rise + down - wall.top, x - wall.left] = PAVING[5 if down < 3 else 4]
