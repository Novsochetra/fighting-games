"""The Cave's thin water: the thread that leaves the hollow over the squeeze, creeping down the joints of the
stones as a wet streak and letting go of the lowest tooth, and the drops astray beside it."""
import numpy as np

from pd_hill_kit import picture_of, rgba
from pd_kit_matter import noise
from pd_zone_cave_brow import BROWS, brow
from pd_zone_cave_masses import stones
from pd_zone_cave_water import CLEAR

# where the thread leaves the hollow's sill, in the zone's offsets and the screen's rows, and how far it may stray
START, ROW = 664, 67
STRAY = 6
WET = (22, 22, 30)


def underside(column):
    """The lowest row of the roof's rock, its teeth among it, in a column of the zone."""
    left = BROWS['cave-brow-2'][0][0][0]

    return int(np.flatnonzero(rgba(brow('cave-brow-2'))[:, column - left, 3]).max())


def path():
    """Down the rock the way water goes: along the dark joints, never far aside."""
    tall = underside(START) - ROW
    light = stones(START - STRAY, ROW, (STRAY * 2 + 1, tall)).mean(-1)
    cost = light / light.mean() + np.abs(np.arange(-STRAY, STRAY + 1))[None] * 0.05
    total, came = cost.copy(), np.zeros(cost.shape, int)
    total[0, np.arange(-STRAY, STRAY + 1) != 0] = 99
    for row in range(1, tall):
        for column in range(cost.shape[1]):
            near = [step for step in (0, -1, 1) if 0 <= column + step < cost.shape[1]]
            best = min(near, key=lambda step: total[row - 1, column + step] + 0.42 * abs(step))
            total[row, column] += total[row - 1, column + best] + 0.42 * abs(best)
            came[row, column] = best
    # it lets go where the thread under it hangs
    way = [STRAY]
    for row in range(tall - 1, 0, -1):
        way.append(way[-1] + came[row, way[-1]])

    return np.array(way[::-1])


def streak(frame):
    """One wet line down the stones, broken where it runs under them, light creeping along it."""
    way = path()
    pixels = np.zeros((len(way) + 2, STRAY * 2 + 1, 4))
    runs = noise((32, 8), (4, 8), 501)[0]
    for row, column in enumerate(way):
        shown = runs[(row - frame * 8) % 32]
        for side, dark in ((-1, 80), (1, 110), (2, 50)):
            if 0 <= column + side < pixels.shape[1]:
                pixels[row, column + side] = (*WET, dark)
        pixels[row, column] = (*CLEAR[2 if shown > 0.5 else 0], 165 if shown > 0.5 else 120) if shown > 0.12 else (*WET, 120)
    # the drop that gathers on the lip
    pixels[len(way) - 1:, STRAY] = (*CLEAR[2], 190)
    pixels[len(way) - 2, STRAY - 1 + frame % 2 * 2] = (*CLEAR[3], 200)

    return picture_of(pixels)


def thread():
    """The fall itself, one tile of it: straight down in the still air, half clear, and parting into drops."""
    tall, wide = 48, 9
    pixels = np.zeros((tall, wide, 4))
    swell, part = noise((tall, 8), (6, 8), 503)[0], noise((tall, 8), (5, 8), 505)[0]
    for row in range(tall):
        if part[row] < -0.3:
            continue

        pixels[row, 4] = (*CLEAR[3], 120 + 50 * (swell[row] > 0.3))
        if swell[row] > -0.1:
            pixels[row, 5] = (*CLEAR[1], 105)

    return picture_of(pixels)


def astray():
    """Three drops that fall beside it, far apart."""
    pixels = np.zeros((66, 17, 4))
    for column, row, long in ((3, 9, 2), (13, 30, 3), (5, 52, 2)):
        pixels[row:row + long, column] = (*CLEAR[4], 220)
        pixels[row - 1, column] = (*CLEAR[2], 110)

    return picture_of(pixels)
