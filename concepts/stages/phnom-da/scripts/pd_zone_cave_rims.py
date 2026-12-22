"""The rock the great chamber's hole is broken through: the overhanging lip and the teeth in the play plane,
the dark stones either side of the cleft over the screen, and what hangs down into it."""
import numpy as np
from PIL import Image

from pd_art import BACKDROPS
from pd_kit_cave import ROCK
from pd_kit_drips import spikes
from pd_kit_matter import noise, paint, ramp
from pd_zone_cave_day import COLD
from pd_zone_cave_rock import line

MOSS = ramp('#2f3b22', '#4c5c2a', '#6f7f34', '#98a044')
# what the zone's tiles leave open, in screen columns: between these the near rock is drawn here
TILES = (100, 164)


def near_rock(pixels, sides, line_row, shift):
    """The lip on the left and the teeth on the right, the zone's own stones, over the tiles' square
    ends; lit cold along the edge that turns to the day."""
    fill = np.asarray(Image.open(BACKDROPS / 'fill-pd-cave.png').convert('RGB')).astype(float)
    left, right, _ = sides
    feet = (np.round(line(400, [(0, 24), (108, 25), (120, 27), (150, 41), (170, 44), (399, 44)])
                     + noise((400, 8), (5, 8), 125)[0] * 1.6)).astype(int)
    for row in range(line_row, line_row + 48):
        down = row - line_row
        for column in range(TILES[0], TILES[1]):
            if left[row] <= column <= right[row] or down >= feet[column]:
                continue

            lit = min(abs(column - left[row]), abs(column - right[row]))
            stone = fill[down % fill.shape[0], (column + 6876) % fill.shape[1]] * (0.62 + down / 130)
            share = (0.6, 0.34, 0.12, 0.0)[min(lit - 1, 3)]
            pixels[row, column + shift] = (*(stone + (np.array(COLD) * 0.86 - stone) * share), 255)

    return drips(pixels, feet, (left[line_row + 24], right[line_row + 38]), line_row, shift)


def drips(pixels, feet, mouth, line_row, shift):
    """Teeth under the lip and under the right side, of every length."""
    strip, _ = spikes((128, 32), 127)
    teeth = paint(strip - 0.6, ROCK)
    for column in range(TILES[0], TILES[1]):
        if mouth[0] <= column <= mouth[1]:
            continue

        tail = teeth[8:, column % 128]
        for row in np.flatnonzero(tail[:, 3] > 0):
            pixels[line_row + feet[column] + row - 1, column + shift] = tail[row]

    return pixels


def hangers(pixels, starts, seed, colours, shift):
    """Roots and creepers: (column, the row it hangs from, how long), thinning, leaves on creepers."""
    random = np.random.default_rng(seed)
    for column, row, long in starts:
        at = float(column + shift)
        for step in range(long):
            at += random.uniform(-0.45, 0.45)
            x, y = int(round(at)), row + step
            pixels[y, x] = (*colours[1 + (step % 4 == 0)], 255)
            if colours is MOSS and step % 3 == random.integers(0, 3) and step < long - 2:
                pixels[y, x + random.choice((-1, 1))] = (*colours[2 + (step % 2)], 255)

    return pixels


def rims(pixels, sides, line_row, shift):
    """Over the line: two or three stones of dark rock either side of the cleft, lit along the day."""
    left, right, _ = sides
    random = np.random.default_rng(155)
    for row in range(8, line_row):
        for edge, step in ((left[row] - 1, -1), (right[row] + 1, 1)):
            for deep in range(3 + random.integers(0, 3)):
                stone = ROCK[4 - min(deep, 3)]
                share = (0.6, 0.3, 0.1, 0.0)[min(deep, 3)]
                column = edge + step * deep + shift
                pixels[row, column] = (*(stone + (np.array(COLD) * 0.86 - stone) * share), 255)

    return pixels
