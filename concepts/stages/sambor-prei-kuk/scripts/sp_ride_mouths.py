"""The Dig's own earth over its zone's top, laid stone for stone where the zone lays it, and the ways broken
through it that the day comes down (sp_ride_wells.py), as its two rides pass them.
"""
import numpy as np
from PIL import Image

import sp_art as art
from sp_ride_wells import LEAN, beam, laid, washed, well

BACK = art.GAME / 'backdrops/sambor-prei-kuk'
WIDTH, COURSE = 384, 8
# the shade deep in the Dig's ground (`kitShades.dig` and its kit's `depthMax`), and the zone's wash over it
DEEP, DEPTH, WASH = np.array((20, 30, 38), float), 0.28, 0.12
# the strength the zone's air lays each beam at, its slow breath at the middle
BEAMS = {'dig-day-wide': (0.56 * 0.94 + 0.28 * 0.55), 'dig-day': (0.66 * 0.94 + 0.33 * 0.55)}


def dig_earth(height, across, foot):
    """The kit's fill as the zone lays it: `across` the world's column at the screen's left, `foot` the row of the
    world under the last of these."""
    fill = np.asarray(Image.open(BACK / 'fill-sp-dig.png').convert('RGB')).astype(float)
    rows = np.arange(foot - height, foot) % fill.shape[0]
    columns = (across + np.arange(WIDTH)) % fill.shape[1]

    return fill[np.ix_(rows, columns)]


def deep(values, share=1.0):
    share = np.asarray(share, float) * DEPTH

    return values * (1 - share) + DEEP * share


def joined(upper, lower, rows, reach):
    """Two lays of the same earth, one over the other: the cut between them runs where they differ least."""
    top, bottom = rows - reach, rows + reach
    unlike = np.abs(upper[top:bottom] - lower[top:bottom]).sum(axis=2)
    cost = unlike.copy()
    for x in range(1, WIDTH):
        before = np.pad(cost[:, x - 1], 2, constant_values=np.inf)
        cost[:, x] += np.min([before[i:i + 2 * reach] for i in range(5)], axis=0)

    out, y = upper.copy(), int(np.argmin(cost[:, -1]))
    for x in range(WIDTH - 1, -1, -1):
        out[top + y:, x] = lower[top + y:, x]
        if x:
            low = max(0, y - 2)
            y = low + int(np.argmin(cost[low:y + 3, x - 1]))

    return out


def opened(earth, back, marks, rng):
    """`back` seen through a way broken in the earth. `marks` are its sides [row, left, right] from the top down;
    every course of 8 rows ends where its own stones did, the wall's thickness in shade down either side. Gives back
    where the way is, too."""
    height = len(earth)
    ys = np.arange(height)
    sides = [np.interp(ys, [mark[0] for mark in marks], [mark[i] for mark in marks]) for i in (1, 2)]
    out, seen = earth.copy(), np.zeros(earth.shape[:2], bool)
    for foot in range(height, 0, -COURSE):
        rows = slice(max(0, foot - COURSE), foot)
        loose = 2 if foot == height else 5
        left = int(sides[0][foot - 1]) + int(rng.integers(-loose, loose + 1))
        right = int(sides[1][foot - 1]) + int(rng.integers(-loose, loose + 1))
        if right - left < 6 or foot <= marks[0][0]:
            continue

        left, right = max(0, left), min(WIDTH, right)
        part = back[rows, left:right].copy()
        part[:, :4] *= 0.5
        part[:, -3:] *= 0.62
        out[rows, left:right] = part
        rim(out, earth, rows, (left, right))
        seen[rows, max(0, left - 3):right + 4] = True

    return out, seen


def rim(out, earth, rows, sides):
    """The stones at the way's sides face its light: their ends pale on the right of it, dimmer on the left."""
    left, right = sides
    for x, light in ((left - 1, 0.5), (left - 2, 1.25), (left - 3, 1.12), (right, 0.55), (right + 1, 1.5), (right + 2, 1.28), (right + 3, 1.12)):
        if 0 <= x < WIDTH:
            out[rows, x] = earth[rows, x] * light + (10 if light > 1 else 0)


def through(which, at, above, height, columns=()):
    """What is seen in a well over the zone, on the screen's own columns: its brick from `at`, and in front of it
    the (piece, x, light, foot) of the zone's middle layer that go up past its top."""
    canvas = np.zeros((height, WIDTH, 4))
    laid(canvas, well(which, above)[:above], at, height)
    for piece, x in columns:
        laid(canvas, piece, x, height)

    return canvas[..., :3]


def lit_by(values, beams):
    """The zone's wash over it all, then its beams (name, left side) added, as the zone's air adds them."""
    out = washed(values, WASH)
    for name, left in beams:
        light = beam(name, len(values)) * BEAMS[name]
        left -= LEAN
        start, end = max(0, left), min(WIDTH, left + light.shape[1])
        out[:, start:end] += light[:, start - left:end - left]

    return out


