"""The great gantry over the third fight: the ordered picture at six tenths of its size, its beam as wide as
the floor asks, its two lanterns taken off (they are lamps of their own, `yd-lantern-*`), and the plain
dressed stone that swings under it. The painted stone carries a holy figure, so it is never used: only its
sling is, round a stone of our own.
"""
import numpy as np
from PIL import Image

from bc_ec_lib import given, small
from bc_zone_yard_tools import ROPE, finished, lashing, piece, ringed, rope, stones, tones_of

SCALE = 0.6
WIDTH = 240
# the plain rows of the posts, between the capital and the leaf and between the leaf and the foot
SPARE = ((44, 49), (92, 105))
# the lanterns and their ropes in the ordered picture
LANTERNS = ((0, 49, 47, 162), (381, 49, 430, 162))


def without_lanterns(picture):
    values = np.asarray(picture).copy()
    for left, top, right, foot in LANTERNS:
        values[top:foot, left:right] = 0

    return Image.fromarray(values, 'RGBA')


def rows_kept(values, dropped):
    keep = [row for row in range(values.shape[0]) if not any(top <= row < foot for top, foot in dropped)]

    return values[keep]


def narrowed(values, width, band):
    """Columns are dropped from the beam's plain middle, where nothing but grain runs."""
    spare = values.shape[1] - width
    middle = (band[0] + band[1]) // 2

    return np.concatenate([values[:, :middle - spare // 2], values[:, middle - spare // 2 + spare:]], axis=1)


def toned(picture):
    """A step quieter and browner than it was painted, so that the lamps are the brightest thing on it."""
    values = np.asarray(picture).astype(float).copy()
    grey = values[..., :3] @ np.array([0.3, 0.59, 0.11])
    values[..., :3] = (grey[..., None] + (values[..., :3] - grey[..., None]) * 0.72) * np.array([0.93, 0.96, 1.04]) + np.array([2, 6, 8])
    values[values[..., 3] == 0] = 0

    return Image.fromarray(np.clip(values, 0, 255).round().astype(np.uint8), 'RGBA')


def gantry():
    whole = small(without_lanterns(given('gantry').crop((0, 0, 430, 219))), SCALE, 40)
    values = np.asarray(whole)
    values = narrowed(rows_kept(values, SPARE), WIDTH, (100, 160))

    return toned(Image.fromarray(values.copy(), 'RGBA'))


# the stone's sheet: the pulley's rope comes in at its top middle
SHEET = (118, 56)
SWINGS = 21
# degrees to each side, and the rope down to the stone's middle: those of data/swing-blocks.js
BACK, LENGTH = 50, 40


def swinging(turn):
    """A plain dressed stone in its sling, `turn` degrees from hanging straight: it lies aslant as its rope
    does, the pulley at the middle of the first row."""
    angle = np.deg2rad(turn)
    top = np.array([SHEET[0] / 2, 0.0])
    down, along = np.array([np.sin(angle), np.cos(angle)]), np.array([np.cos(angle), -np.sin(angle)])
    middle = top + down * LENGTH
    block = stones(SHEET, [(middle[0] - 23, middle[1] - 10, 46, 21, -turn)], 12, 5.0, edge=2.6)

    sling = tones_of(*SHEET)
    knot = top + down * 12
    rope(sling, [tuple(top), tuple(knot)], 2)
    for side in (-13, 13):
        shoulder = middle + along * side - down * 10
        rope(sling, [tuple(knot), tuple(shoulder)], 2)
        rope(sling, [tuple(shoulder), tuple(shoulder + down * 20)], 2)

    return piece(block, (ringed(sling), ROPE))


def hoist(length):
    """The other pulley's rope, its end tied up in a loop and waiting for a stone."""
    out = tones_of(11, length)
    rope(out, [(5, 0), (5, length - 9)], 2)
    for x, y in ((3, 9), (2, 8), (1, 7), (1, 6), (1, 5), (2, 4), (3, 3), (7, 3), (8, 4), (9, 5), (9, 6), (9, 7), (8, 8), (7, 9), (5, 10), (6, 10), (4, 10)):
        out[length - 12 + y, x] = 4.8 if x < 5 else 3.2
    lashing(out, (4, length - 12, 8, length - 9))

    return piece((ringed(out), ROPE))


def pieces():
    [beam] = finished([gantry()])
    [line] = finished([hoist(40)])

    return {
        'yd-gantry': {'frames': [beam]},
        'yd-swing': {'frames': finished([swinging(turn) for turn in np.linspace(-BACK, BACK, SWINGS)])},
        'yd-hook': {'frames': [line]},
    }
