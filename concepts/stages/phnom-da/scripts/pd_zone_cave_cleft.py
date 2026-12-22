"""The hole to the day in the great chamber's roof: narrow at the screen's top under an overhanging lip,
wide and broken under it, the far rim hung with roots and creepers; over the screen it leans away as a
cleft of rain-grey sky and wet lit rock that closes in the hill."""
import numpy as np

from pd_kit_cave import ROCK
from pd_kit_drips import spikes
from pd_kit_matter import noise, paint, ramp
from pd_zone_cave_day import ROOT
from pd_zone_cave_rims import MOSS, TILES, hangers, near_rock, rims
from pd_zone_cave_rock import line, wall

WET = ramp('#39404c', '#4d5763', '#66727c', '#828f95', '#a1adae', '#c0cac8')
STORM = ramp('#66788a', '#768997', '#879aa5', '#9aabb3', '#aebdc1', '#c3cfd0', '#d8e0dd')
# the banks of cloud, from the highest down: the row each begins on by the screen's first, how it leans, how torn it is and
# how light
BANKS = [(-140, 0.3, 9, 5.4), (-84, 0.26, 8, 5.2), (-36, 0.3, 7, 5.3), (6, 0.24, 7, 4.8), (20, 0.34, 6, 3.8), (33, 0.16, 5, 2.7)]
# row (0 the screen's first, up is less): the near rock's two edges and where the sky gives way to the
# far wall of wet rock, in screen columns
SIDES = [(-190, 58, 62, 60), (-164, 60, 80, 70), (-140, 66, 94, 80), (-122, 76, 98, 88), (-100, 78, 112, 98),
         (-78, 90, 122, 108), (-60, 92, 136, 118), (-38, 102, 138, 124), (-20, 100, 146, 128), (-6, 108, 146, 131),
         (4, 110, 144, 132), (10, 107, 150, 136), (16, 112, 153, 140), (20, 119, 152, 143), (25, 118, 157, 149), (27, 108, 160, 152),
         (32, 96, 161, 156), (40, 92, 168, 162), (60, 92, 176, 176)]
# the far rim's top, column by column, from under the left roof to under the right one
RIM = [(92, 24), (100, 30), (110, 39), (121, 43), (133, 50), (147, 49), (158, 55), (168, 48), (180, 42)]
SPAN = (92, 180)


def edges(rows, line_row):
    """Left, right and the sky's end for every row, broken as rock breaks."""
    up = np.arange(rows) - line_row
    left, right, sky = (np.interp(up, [each[0] for each in SIDES], [each[i] for each in SIDES]) for i in (1, 2, 3))
    coarse, fine = noise((rows, 8), (7, 8), 121)[0], noise((rows, 8), (3, 8), 122)[0]
    other, small = noise((rows, 8), (8, 8), 123)[0], noise((rows, 8), (3, 8), 124)[0]

    return (np.round(left + coarse * 2.6 + fine * 1.2).astype(int), np.round(right + other * 3.0 + small * 1.3).astype(int),
            np.round(sky + coarse * 3.4 - small * 1.4).astype(int))


def sky_at(size, line_row):
    """Storm cloud: silver high in the cleft, blue-grey down at the far rim, in torn banks one before the other,
    each with a soft edge (a bright one stands there like lightning) and rags of itself let down from it. The rain
    moves, so it is the game's (`cave-rain`)."""
    y, x = np.mgrid[0:size[1], 0:size[0]]
    down = y - line_row
    tones = np.full((size[1], size[0]), 5.0)
    for i, (row, lean, ragged, level) in enumerate(BANKS):
        torn = noise((size[0], 8), (17, 8), 131 + i)[0] * ragged + noise((size[0], 8), (4, 8), 141 + i)[0] * ragged * 0.35
        under = down - (row + (x - 118) * lean + torn[None])
        body = level - np.clip(under / 13, 0, 1) * 1.3 + (under <= 1.4) * 0.6 + ((under > 1.4) & (under <= 3)) * 0.3
        tones = np.where(under > 0, body, tones)

    return paint(np.clip(tones, 0, 6), STORM).astype(float)


def far_wall(pixels, sides, tones, shift):
    """Between the sky's end and the near rock: the cleft's far side, wet, palest by the sky."""
    _, right, sky = sides
    for row in range(len(sky)):
        wide = max(right[row] - sky[row], 1)
        for column in range(sky[row], right[row] + 1):
            far = (column - sky[row]) / wide
            tone = tones[row, column + shift] * 0.55 + 2.7 - far * 2.6 + 1.2 * (column == sky[row])
            pixels[row, column + shift] = (*WET[int(np.clip(round(tone), 0, 5))], 255)

    return pixels


def far_rim(pixels, tones, line_row, shift):
    """The hill's rock behind the hole, its broken top against the sky, let down in teeth and roots."""
    width = pixels.shape[1]
    top = np.round(line(width, RIM) + noise((width, 8), (6, 8), 141)[0] * 2.4 + noise((width, 8), (3, 8), 142)[0]).astype(int)
    thick = 8 + np.round(noise((width, 8), (9, 8), 143)[0] * 3.5).astype(int)
    strip, _ = spikes((128, 32), 146)
    teeth = paint(strip, ROCK)
    for column in range(*SPAN):
        first = line_row + top[column]
        pixels[first:, column + shift] = 0
        for row in range(thick[column]):
            lit = row < 2 and TILES[0] + 4 < column < TILES[1] + 2
            tone = tones[first + row, column + shift] * 0.6 + 2.4 - row * 0.28 + 1.5 * lit
            colour = WET[min(4, int(tone))] if lit else ROCK[int(np.clip(round(tone), 0, 6))]
            pixels[first + row, column + shift] = (*colour, 255)
        for row in np.flatnonzero(teeth[6:, column % 128, 3] > 0):
            pixels[first + thick[column] + row, column + shift] = teeth[6 + row, column % 128]

    return pixels, top


def cleft(size, line_row, shift):
    """The whole of it on the canvas, and the columns of its part under the line."""
    sides = edges(size[1], line_row)
    left, right, sky = sides
    tones = wall(size, (9, 7), 144)
    day = sky_at(size, line_row)
    pixels = np.zeros((size[1], size[0], 4))
    for row in range(size[1]):
        inside = slice(max(left[row], 0) + shift, max(sky[row], left[row]) + shift)
        pixels[row, inside] = day[row, inside]
    pixels = far_wall(pixels, sides, tones, shift)
    pixels = rims(pixels, sides, line_row, shift)
    pixels, top = far_rim(pixels, tones, line_row, shift)
    pixels = near_rock(pixels, sides, line_row, shift)
    rim = [(104, 26), (112, 12), (127, 20), (131, 34), (143, 14), (151, 28), (157, 18), (163, 26)]
    pixels = hangers(pixels, [(x, line_row + top[x], long) for x, long in rim[::2]], 151, MOSS, shift)
    pixels = hangers(pixels, [(x, line_row + top[x], long) for x, long in rim[1::2]], 152, ROOT, shift)
    high = [(row, long) for row, long in ((-150, 14), (-118, 22), (-84, 16), (-52, 24), (-24, 13))]
    pixels = hangers(pixels, [(left[line_row + row] + 2, line_row + row, long) for row, long in high], 153, MOSS, shift)

    return pixels, (SPAN[0] + shift, SPAN[1] + shift)
