"""The Carved Gallery's planes: the carved wall with all that grows on it, the court seen through its
breaches, the towers and trees behind, and a pewter sky with a peach band low down.
"""
import numpy as np

from bc_layers_temple_growth import OLIVE, SAGE, STRAW, bush, fern, grass, hung
from bc_layers_temple_kit import put
from bc_layers_temple_wall import PAD, wall_tones
from bc_layers_temple_wall_paint import coloured, matters, under_roof

SUN_GAP = (46, 142)
# (left, right, lowest row) of the shade under what is left of the roof
ROOFS = [(190, 330, 62), (496, 708, 70)]


def grown_top(wall, line, seed=7):
    """Grass and ferns in groups along the broken top, bare stone between; none where the sun stands."""
    rng = np.random.default_rng(seed)
    x = 6
    while x < wall.width - 30:
        top = int(line[x + 6])
        offset = x - PAD
        in_sun = SUN_GAP[0] < offset < SUN_GAP[1]
        level = np.ptp(line[x - 4:x + 26]) < 7
        if 4 < top < 140 and level and not in_sun and not 936 < offset < 1112:
            kind = rng.random()
            if kind < 0.4:
                put(wall, grass(int(rng.integers(8, 17)), int(rng.integers(5, 10)), STRAW, seed + x), x, top + 2)
            elif kind < 0.62:
                plant = fern(int(rng.integers(8, 13)), SAGE, seed + x)
                put(wall, plant, x - 4, top + plant.height // 3)
            elif kind < 0.8:
                put(wall, bush(int(rng.integers(18, 34)), int(rng.integers(11, 18)), OLIVE, seed + x), x, top + 3)
            if kind < 0.3 and top < 110:
                hung(wall, x, top + 1, int(rng.integers(12, 36)), OLIVE, seed + x, int(rng.integers(2, 6)), 14)

        x += int(rng.integers(14, 46))

    return wall


def roof_hangings(wall):
    for x, long, count, spread in [(200, 30, 3, 13), (262, 44, 3, 17), (312, 20, 2, 8), (508, 42, 3, 15), (566, 18, 2, 9),
                                   (652, 50, 4, 22), (694, 24, 2, 9)]:
        hung(wall, x + PAD, 20, long, OLIVE, 300 + x, count, spread)


def gallery_wall():
    tones, line, carved, calm = wall_tones()
    wall = coloured(tones, matters(tones.shape, line, carved, calm),
                    under_roof(tones.shape, [(left + PAD, right + PAD, row) for left, right, row in ROOFS]))
    grown_top(wall, line)
    roof_hangings(wall)

    return wall


def layers():
    return {'gallery-wall': gallery_wall()}
