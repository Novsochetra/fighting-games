"""Over the landing, for the fall that brings him in: the Cave's roof going on up beside the shaft, and the
crack over the sump running on through it as a thin fissure of day, wet along its edges."""
import numpy as np

from pd_hill_kit import picture_of
from pd_kit_cave import ROCK
from pd_kit_matter import noise
from pd_zone_cave_day import COLD, SKY
from pd_zone_cave_roof import duskily, roof

# the canvas: its first column is the first screen's column -SHIFT, its last row lies on that screen's top
SHIFT, SIZE = 8, (400, 170)
WORLD = 6108
# the fissure's middle and half its width, by rows over the screen's top
FISSURE = [(0, 242, 2.6), (12, 243, 2.0), (26, 238, 2.6), (44, 240, 1.4), (60, 234, 1.9), (82, 236, 1.0), (104, 229, 1.2), (126, 231, 0.4)]
# the shaft he falls by is open left of this
SHAFT = 116


def landing_roof():
    y, x = np.mgrid[0:SIZE[1], 0:SIZE[0]]
    up, x = SIZE[1] - y, x - SHIFT
    pixels = roof(up, x, WORLD, 261, 70)
    edge = SHAFT + noise((SIZE[1], 8), (13, 8), 263)[0] * 7 + up[:, 0] * 0.12
    pixels[(x < edge[:, None])] = 0

    lit = fissure(pixels, up[:, 0])
    day = (lit[..., :3].min(-1) > 150)[..., None]
    lit[..., :3] *= np.where(day, duskily(up, x, WORLD, 40, 1), 1)

    return picture_of(lit)


def fissure(pixels, up):
    """Pale and broken, two pixels wide at the most, the rock lit either side of it."""
    ups, middles, halves = zip(*FISSURE)
    wander = noise((SIZE[1], 8), (5, 8), 265)[0]
    for row in np.flatnonzero(up <= FISSURE[-1][0]):
        middle = np.interp(up[row], ups, middles) + wander[row] * 1.4 + SHIFT
        half = np.interp(up[row], ups, halves) * (1 + wander[(row * 3) % SIZE[1]] * 0.5)
        for column in range(int(middle - half - 5), int(middle + half + 7)):
            away = max(abs(column + 0.5 - middle) - half, 0)
            if away == 0:
                pixels[row, column] = (*SKY[int(np.clip(1.4 + wander[row] * 1.5, 0, 3))], 255)
            elif away < 1.5 and not pixels[row, column, 3]:
                pixels[row, column] = (*ROCK[1 + (column > middle) * 2], 255)
            elif away < 5 and pixels[row, column, 3]:
                stone = pixels[row, column, :3]
                share = (0.5 if column > middle else 0.3) * (1 - away / 5) * (1 - up[row] / 150)
                pixels[row, column] = (*(stone + (np.array(COLD) * 0.8 - stone) * share), 255)

    return pixels
