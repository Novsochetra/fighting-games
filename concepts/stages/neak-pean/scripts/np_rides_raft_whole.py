"""The raft as one closed thing (np_rides_raft.py): its cut left loose dark pixels round rail and lamp, lines that
stop and start, and the wall seen between its deck and its jars."""
import numpy as np
from PIL import Image

from np_art import labelled
from np_rides_paint import GREY

# as dark as a line is, and the line's own brown
DARK, LINE = 44, (44, 31, 23)
# what is under the deck, from its first row to the lowest pole's: the columns between its two outer posts,
# and that pole's rows, seen once more behind the jars in the deck's shade
UNDER, BETWEEN, POLE, SHADE = (41, 57), (9, 98), (57, 61), (0.5, 0.42, 0.36)
BACK_POLE = 45
# a rope's end that is cut off from its rope
SPECK = 9


def beside(mask):
    """How many of the four pixels beside each one are in `mask`."""
    ring = np.pad(mask, 1).astype(int)

    return ring[:-2, 1:-1] + ring[2:, 1:-1] + ring[1:-1, :-2] + ring[1:-1, 2:]


def without_loose(values):
    """Dark pixels that hang on the picture by one side, or by none, two deep."""
    out = values.copy()
    for _ in range(2):
        solid = out[..., 3] > 0
        light = solid & (out[..., :3] @ GREY > DARK)
        out[solid & ~light & (beside(solid) < 2)] = 0

    labels = labelled(out[..., 3] > 0)[0]
    out[(np.bincount(labels.ravel()) < SPECK)[labels]] = 0

    return out


def backed(values):
    out = values.copy()
    top, foot = UNDER
    left, right = BETWEEN
    behind = np.zeros_like(values)
    behind[top:foot, left:right] = (*(part * 0.6 for part in LINE), 255)
    pole = values[POLE[0]:POLE[1], left:right].astype(float)
    pole[..., :3] = (pole[..., :3] @ GREY)[..., None] * np.array(SHADE) * 1.3
    behind[BACK_POLE:BACK_POLE + len(pole), left:right][pole[..., 3] > 0] = pole[pole[..., 3] > 0]
    clear = values[..., 3] == 0
    out[clear] = behind[clear]

    return out


def lined(values):
    """A dark brown line beside every lighter pixel that stands against the air."""
    out = values.copy()
    solid = values[..., 3] > 0
    light = solid & (values[..., :3] @ GREY > DARK)
    out[~solid & (beside(light) > 0)] = (*LINE, 255)

    return out


def closed(picture):
    values = lined(backed(without_loose(np.asarray(picture.convert('RGBA')).astype(float))))

    return Image.fromarray(values.round().astype(np.uint8))


def top_lit(picture, light):
    """Its upper edges alone in `light`: the first lighter pixels under the line that stands against the air."""
    values = np.asarray(picture.convert('RGBA')).astype(float)
    clear = values[..., 3] == 0
    bright = values[..., :3] @ GREY > DARK
    over = np.pad(clear, ((2, 0), (0, 0)), constant_values=True)
    edge = bright & (over[1:-1] | over[:-2]) & (values[..., 3] > 0)
    values[edge, :3] = np.clip(values[edge, :3] * np.array(light), 0, 255)

    return Image.fromarray(values.round().astype(np.uint8))
