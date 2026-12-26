"""The fine roots that hang through the Conduit's broken roof: two whole ones of the painting `d-throat` at its
own grain, lifted off the bricks they run down there along the painter's own strands."""
import numpy as np
from PIL import Image, ImageDraw

from np_rides_paint import whole
from np_zone_conduit_tone import toned

GREY = np.array((0.3, 0.59, 0.11))
# a strand is lighter than the bricks: surely so from the first value on, and from the second where it goes on
# from what is surely strand
SURE, LIKELY = 138, 118
REACH, INK = 4, (22, 42, 41)
# each root: its box in the painting at 384 columns, and the middle of its strands in that box
ROOTS = {
    'cz-roots-64': ((308, 102, 336, 165), (
        ((20, 0), (20, 6), (17, 16), (12, 26), (12, 38), (14, 46), (12, 56), (12, 62)), ((21, 10), (25, 22)),
        ((18, 18), (20, 24), (22, 34)), ((11, 25), (5, 34)), ((11, 40), (9, 50)), ((14, 44), (17, 55)))),
    'cz-roots-40': ((262, 143, 282, 183), (
        ((9, 0), (7, 8), (5, 14)), ((8, 11), (11, 19), (9, 25), (5, 32)), ((11, 20), (13, 26), (12, 32)),
        ((12, 4), (12, 9), (15, 16)))),
}


def corridor(size, strands):
    out = Image.new('L', size)
    draw = ImageDraw.Draw(out)
    for strand in strands:
        draw.line(strand, fill=255, width=REACH)

    return np.asarray(out) > 0


def grown(mask):
    padded = np.pad(mask, 1)

    return np.any([np.roll(padded, (y, x), (0, 1)) for y in (-1, 0, 1) for x in (-1, 0, 1)], 0)[1:-1, 1:-1]


def lifted(box, strands):
    left, top, right, foot = box
    part = whole('d-throat', 384, 32)[top:foot, left:right]
    light, near = part @ GREY, corridor((right - left, foot - top), strands)
    held = near & (light > SURE)
    for _ in range(foot - top):
        held = held | near & (light > LIKELY) & grown(held)

    return np.dstack([part, held * np.uint8(255)])


def shaded(piece):
    """One dark pixel at the right of each strand and under its end, away from the light. A line all round
    would be wider than the strands are."""
    out = np.pad(piece, ((0, 1), (0, 1), (0, 0)))
    solid = out[..., 3] > 0
    beside = np.roll(solid, 1, 1) | np.roll(solid, 1, 0)
    out[beside & ~solid] = (*INK, 255)

    return out


def root(name):
    """In the shade under the roof: its orange gone, and its lightest side no lighter than the stones there."""
    piece = lifted(*ROOTS[name]).astype(float)
    grey = (piece[..., :3] @ GREY)[..., None]
    piece[..., :3] = (grey + (piece[..., :3] - grey) * 0.75) * (0.98, 1, 0.84)

    return shaded(toned(piece.astype(np.uint8), 0.3))
