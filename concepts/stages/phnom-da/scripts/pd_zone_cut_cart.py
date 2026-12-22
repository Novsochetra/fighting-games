"""The quarry's truck under the shear legs, flat from the side: a plank bed on two solid wheels that stand
on one line, one roped block already on it, room left for the one that hangs over it, its drawbar let
down on the ground."""
import numpy as np

from pd_dress_hill_tone import WOOD
from pd_hill_kit import picture_of
from pd_zone_cut_blocks import block_face, mossy
from pd_zone_cut_wood import DARK, ROPE, pole, rope

WIDE, TALL = 64, 30
# the row the wheels stand on; two rows of contact shade follow
GROUND = 28
REACH = 6
WHEELS = (12, 41)
BED = (2, 51, 13)
IRON = [(34, 28, 30), (62, 56, 56), (120, 114, 108)]


def wheel(pixels, middle, turned):
    """Three planks held by two battens, an iron tyre round them, the light on its upper left; `turned` is
    how far it stopped from the other's place."""
    top = GROUND - REACH * 2
    for row in range(top, GROUND + 1):
        for column in range(middle - REACH, middle + REACH + 1):
            x, y = column - middle, row - (GROUND - REACH)
            away = np.hypot(x, y)
            if away > REACH + 0.35:
                continue
            light = -(x * 0.6 + y * 0.8) / REACH
            if away > REACH - 0.9:
                tone = IRON[int(np.clip(round(1.0 + light * 1.4), 0, 2))]
            else:
                along = x * np.cos(turned) + y * np.sin(turned)
                tone = WOOD[int(np.clip(round(2.9 + light * 1.3 - (abs(abs(along) - 2) < 0.5) * 1.3), 1, 5))]
            pixels[row, column] = (*tone, 255)
    pixels[GROUND - REACH - 1:GROUND - REACH + 2, middle - 1:middle + 2] = (*WOOD[1], 255)
    pixels[GROUND - REACH - 1, middle - 1:middle + 1] = (*WOOD[4], 255)
    pixels[GROUND - REACH, middle] = (*DARK, 255)


def bed(pixels):
    """A long sill over the axles and the boards' edges on it, their ends uneven, wet along the top."""
    left, right, top = BED
    rng = np.random.default_rng(4)
    for x in range(left, right):
        seam = (x - left) % 12 == 11
        for down, tone in enumerate((5, 3, 2)):
            pixels[top + down, x] = (*WOOD[max(tone - 2 * seam - int(rng.random() < 0.15), 0)], 255)
    pixels[top + 3, left + 1:right - 1] = (*DARK, 255)
    for x in range(left + 3, right - 3):
        pixels[top + 4, x] = (*WOOD[3 if x % 9 else 2], 255)
        pixels[top + 5, x] = (*WOOD[1], 255)


def coil(pixels, left, foot):
    """The sling's spare rope, dropped in a flat coil: three turns, the dark between them, its end loose."""
    for turn, (start, end) in enumerate(((2, 8), (1, 10), (0, 11))):
        row = foot - 4 + turn * 2
        for x in range(start, end):
            pixels[row, left + x] = (*ROPE[3 if (x + turn) % 3 else 2], 255)
            pixels[row + 1, left + x] = (*ROPE[1 if start < x < end - 1 else 0], 255)
    pixels[foot - 5, left + 3:left + 6] = (*ROPE[2], 255)
    rope(pixels, (left + 10, foot), (left + 13, foot + 4))


def cart():
    """`cut-cart`: its last two rows are the shade it stands in."""
    pixels = np.zeros((TALL, WIDE, 4))
    pixels[GROUND, 3:54] = (24, 12, 12, 120)
    pixels[GROUND + 1, 5:52] = (24, 12, 12, 70)
    pole(pixels, (49, BED[2] + 4), (62, GROUND - 1), (3, 3), WOOD, 9, 0.2)
    bed(pixels)
    for x in WHEELS:
        wheel(pixels, x, 0.5 if x == WHEELS[0] else -0.9)
    block_face(pixels, (5, 1, 23, 12), 4.4, 91)
    mossy(pixels, 17, 1, 8, 92)
    for x in (10, 22):
        rope(pixels, (x, 0), (x, 12))
    coil(pixels, 34, BED[2] - 1)

    return picture_of(pixels)
