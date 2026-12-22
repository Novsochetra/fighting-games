"""Rock and water where the Cave's plain faces were: the boss of rock the squeeze's stalagmite stands on, a seep
down the block under the jars, a cleft with its own thread of water in the last wall, the skirts of fallen
stone the piers stand in, and the curl of foam that laps at them."""
import numpy as np

from pd_fx_tools import picture
from pd_hill_kit import picture_of
from pd_kit_cave import ROCK
from pd_kit_matter import noise, ramp
from pd_zone_cave_green import MOSS
from pd_zone_cave_masses import crowned, stones, turned
from pd_zone_cave_water import CLEAR

DAMP = (20, 20, 28)
RUSTY = ramp('#4a2e20', '#6a4128')

# the boss, in the zone's offsets and the screen's rows: its canvas, and its top and left side as (offset, row)
BOSS = (662, 148, 34, 36)
BROW = [(662, 183), (664, 178), (666, 171), (669, 165), (673, 161), (677, 160), (696, 160)]


def boss():
    """A shoulder of rock grown out of the step under it, the stone's own courses running on through it, under
    a cap of flowstone."""
    left, top, width, height = BOSS
    x = np.arange(width) + left
    tops = np.round(np.interp(x, *zip(*BROW)) + noise((40, 8), (5, 8), 521)[0][:width] * 0.8 * (x < 676)).astype(int) - top
    solid = np.arange(height)[:, None] >= tops[None]
    beyond = np.pad(solid, ((0, 9), (0, 9)), mode='edge')
    pixels = turned(stones(left, top, (width + 9, height + 9)), beyond)[:height, :width]
    pixels[height - 7:, 14:] = 0

    return picture_of(crowned(pixels, np.where((x >= 670) & (x < 693), np.maximum(tops, 160 - top), np.nan), 523))


def weep(frame, size=(16, 34), seed=525):
    """Water out of a joint: a dark stain that widens as it goes down, rust at its edge, light sliding down the
    two or three threads in it."""
    width, height = size
    pixels = np.zeros((height, width, 4))
    side, grain = noise((max(height, 32), 8), (7, 8), seed)[0], noise((width, 32), (2.2, 9), seed + 1)
    for row in range(height):
        share = row / height
        middle = width / 2 + side[row] * 1.6
        half = 1.6 + share * 4.4 + side[(row * 3) % height] * 0.8
        for column in range(width):
            away = abs(column + 0.5 - middle)
            if away <= half:
                rusty = away > half - 1.2 and grain[row % 32, column] > 0.1
                pixels[row, column] = (*(RUSTY[0] if rusty else DAMP), 130 if rusty else 128 - 40 * share)
    for start, lag, first in ((width // 2 - 1, 0, 0), (width // 2 + 2, 13, 9), (width // 2 - 4, 22, 17)):
        for row in range(first, height):
            column = int(np.clip(start + round(side[row] * 1.6), 0, width - 1))
            beat = (row - frame * 8 + lag) % 32
            if beat < 9:
                pixels[row, column] = (*CLEAR[4 if beat in (6, 7, 8) else 1], 220 if beat > 3 else 150)

    return picture_of(pixels)


RIFT = (18, 66)


def rift(frame):
    """A narrow cleft: blue-brown in its depth, as the zone's other shadows are, its right lip lit by the torch over it, moss along the wet side,
    one thread of water down it."""
    width, height = RIFT
    pixels = np.zeros((height, width, 4))
    way, open_ = noise((height, 8), (15, 8), 531)[0], noise((height, 8), (9, 8), 533)[0]
    for row in range(height):
        share = row / height
        middle = np.interp(row, *zip(*BENDS)) + way[row] * 1.2
        half = (0.3 + 2.5 * np.sin(np.pi * min(share * 1.06, 1)) ** 0.8) * np.clip(0.75 + open_[row] * 1.3, 0.12, 1.3)
        first, last = int(round(middle - half)), int(round(middle + half))
        pixels[row, first:last + 1] = (*(ROCK[0] + np.array([5, 7, 14])), 255)
        if open_[(row * 2) % height] > -0.25:
            pixels[row, last + 1] = (*ROCK[4 if row < 26 else 3], 255)
        pixels[row, first - 1] = (*ROCK[1], 255)
        if row > 12 and (row - frame * 9) % 36 < 32:
            pixels[row, int(round(middle))] = (*CLEAR[1 if (row - frame * 9) % 12 < 5 else 0], 170)
        if row in MOSSY:
            for step in range(MOSSY[row] + (way[(row * 7) % height] > 0.2)):
                pixels[row, first - step] = (*MOSS[int(np.clip(3 - step + (row % 3 == 0), 1, 4))], 255)

    return picture_of(pixels)


# the rows moss grows on, and how far over the lip
MOSSY = {**dict(zip(range(9, 24), (1, 3, 5, 6, 4, 6, 5, 3, 4, 2, 2, 1, 1, 2, 1))), **dict(zip(range(40, 47), (1, 2, 1, 3, 2, 1, 1)))}
# where the cleft goes on its way down, as (row, column): from joint to joint of the stones, never plumb
BENDS = [(0, 11), (9, 9), (17, 12), (26, 8), (37, 7), (45, 11), (55, 9), (65, 13)]

# the skirt of stones each pier stands in, over the first flood: its top as (offset in the zone, row)
SKIRTS = {
    'cave-foot-0': [(271, 199), (274, 195), (279, 193), (284, 187), (290, 185), (296, 189), (303, 191), (309, 189), (315, 193), (320, 199)],
    'cave-foot-1': [(350, 199), (354, 195), (359, 194), (365, 189), (372, 191), (381, 188), (388, 184), (393, 188), (396, 193), (398, 199)],
    'cave-foot-2': [(473, 199), (476, 194), (482, 191), (487, 185), (494, 188), (503, 191), (512, 189), (520, 192), (526, 191), (530, 195), (532, 199)],
    'cave-foot-3': [(561, 199), (563, 196), (570, 193), (578, 191), (587, 186), (594, 183), (601, 187), (608, 186), (613, 191), (621, 194), (624, 199)],
    'cave-foot-4': [(966, 199), (969, 195), (975, 191), (981, 187), (988, 189), (996, 185), (1004, 190), (1013, 188), (1019, 192), (1026, 194), (1029, 199)],
    'cave-foot-5': [(1092, 199), (1095, 196), (1101, 193), (1106, 188), (1112, 190), (1121, 192), (1127, 190), (1133, 194), (1140, 199)],
    'cave-foot-6': [(57, 199), (61, 195), (68, 192), (76, 188), (86, 192), (99, 190), (110, 193), (121, 187), (129, 185), (134, 190), (141, 194), (147, 199)],
}
SKIRT_TOP = 180


def skirt(name):
    """Fallen stones and silt at a pier's foot, the pier's own rock, no two alike."""
    points = SKIRTS[name]
    left, right = points[0][0], points[-1][0]
    x = np.arange(left, right)
    seed = 541 + int(name[-1]) * 5
    tops = np.round(np.interp(x, *zip(*points)) + noise((96, 8), (4, 8), seed)[0][: len(x)] * 1.2).astype(int) - SKIRT_TOP
    solid = np.arange(20)[:, None] >= tops[None]
    below = np.pad(solid, ((0, 9), (0, 0)), mode='edge')

    return picture_of(turned(stones(left, SKIRT_TOP, (len(x), 29)), below, 0.96)[:20])


def lap(frame):
    """Foam pushed up against a stone and drawn out again: a short curl, open to the right."""
    width, height = 18, 6
    pixels = np.zeros((height, width, 4))
    out = (0, 1, 2, 1)[frame]
    for column in range(4 + out * 2, 15 - out):
        share = (column - 4) / 11
        row = 3 - round(2.2 * (1 - share) ** 2) + (frame == 3)
        pixels[row, column] = (*CLEAR[4 if column % 5 else 2], 235)
        if share < 0.45:
            pixels[row + 1, column] = (*CLEAR[3], 190)
    for column in range(1 + out, 9 + out * 2, 1):
        if (column + frame) % 6 < 4:
            pixels[5, column] = (*CLEAR[3], 190)

    return picture(pixels)
