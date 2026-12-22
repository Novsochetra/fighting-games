"""The stone lotus bud that ends the old water gate's tall pier, on its two rings, rained on and gone green; and the
same knocked off its foot. Flat from the side, light from the upper left, and low enough to leave the far tower free."""
import numpy as np

from pd_back_water_fields import tones
from pd_zone_canal_drowned import MOSS
from pd_zone_canal_things import drawn

STONE = tones('262a2c', '4a4e4b', '6a6d64', '8a8a7b', 'aaa793', 'c9c6b0')
SIZE, FOOT, MIDDLE = (48, 30), 30, 24
# half its width on each row from the tip down, and half that of the petal before the others, whose tip is lower
BUD = [0, 1, 1, 2, 3, 4, 5, 6, 7, 7, 7, 7, 6, 5]
PETAL = [None, None, None, None, None, 0, 1, 2, 3, 4, 4, 4, 3, 2]
# its neck, a ring, a waist, the foot's two steps
RINGS = [4, 7, 7, 5, 5, 8, 8, 9]
LEDGES = (1, 5, 7)


def round_tone(x, half):
    """Lit on the left, its own colour before the middle, in shade down its right."""
    return int(np.clip(round(3.2 - x / max(half, 2) * 1.5), 1, 5))


def bud():
    pixels = drawn(15, len(BUD))
    for row, (half, petal) in enumerate(zip(BUD, PETAL)):
        for x in range(-half, half + 1):
            tone = round_tone(x, half)
            if petal is not None and abs(x) == petal + 1:
                tone = 1
            elif petal and x == -petal:
                tone = 5
            elif petal is not None and abs(x) <= petal:
                tone = min(4, round_tone(x, petal) + 1)
            pixels[row, 7 + x] = (*STONE[0 if x == half and half > 1 else tone], 255)

    return pixels


def rings(pixels, halves, middle):
    top = FOOT - len(halves)
    for row, half in enumerate(halves):
        ledge = len(RINGS) - len(halves) + row in LEDGES
        for x in range(-half, half + 1):
            tone = 5 if ledge and x < 2 else round_tone(x, half) - (not ledge and half < 6 and row % 2)
            pixels[top + row, middle + x] = (*STONE[0 if x == half else max(1, tone)], 255)


def green(pixels, spots):
    """Moss where the rain stands: columns and rows over its foot."""
    for x, up in spots:
        if pixels[FOOT - 1 - up, x, 3]:
            pixels[FOOT - 1 - up, x, :3] = MOSS[1 if x < 24 else 0]


def finial():
    pixels = drawn(*SIZE)
    rings(pixels, RINGS, MIDDLE)
    top = FOOT - len(RINGS) - len(BUD)
    pixels[top:top + len(BUD), MIDDLE - 7:MIDDLE + 8] = bud()
    green(pixels, ((16, 0), (17, 0), (17, 1), (18, 1), (17, 2), (19, 3), (19, 4), (29, 6), (30, 6), (28, 7), (30, 1), (31, 2)))

    return pixels


CHIPS = [(6, 3), (11, 2), (45, 2)]


def toppled():
    """Its foot is left with a broken neck, and the bud lies beside it, its tip down on the kerb."""
    pixels = drawn(*SIZE)
    lying = np.rot90(bud(), -1)
    for column in range(lying.shape[1]):
        sunk = round(max(0, column - 5) * 0.62)
        for row in range(lying.shape[0] - sunk):
            if lying[row, column, 3]:
                pixels[FOOT - lying.shape[0] + row + sunk, 28 + column] = lying[row, column]

    rings(pixels, RINGS[1:], 17)
    for x, up in ((13, 7), (14, 8), (15, 7), (18, 7), (19, 7)):
        pixels[FOOT - 1 - up, x] = (*STONE[4 if x < 16 else 2], 255)
    for left, tall in CHIPS:
        pixels[FOOT - tall:FOOT, left:left + tall + 1] = (*STONE[2], 255)
        pixels[FOOT - tall, left:left + tall] = (*STONE[4], 255)
    green(pixels, ((9, 0), (10, 0), (10, 1), (11, 1), (12, 3), (12, 4)))

    return pixels
