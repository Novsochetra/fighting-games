"""What stands nearest the eye at the court's two lower corners, almost a silhouette against the gold
water: reeds and lotus leaves on the left, the raiders' half-sunk boat on the right
(`pd_zone_court_boat.py`)."""
import numpy as np

from pd_hill_kit import canvas, picture_of, rgba
from pd_zone_court_boat import mooring, sunk_boat

DARK, DEEP, MID, LIGHT, RIM = (20, 25, 34), (30, 38, 44), (46, 56, 50), (84, 86, 58), (224, 178, 92)
FOOT = 222
# the screen's column of the boat's tip
BOW = 336


def dot(pixels, x, y, colour):
    if 0 <= y < pixels.shape[0] and 0 <= x < pixels.shape[1]:
        pixels[y, x] = (*colour, 255)


def blade(pixels, root, tall, lean, wide=3, foot=FOOT, dark=False):
    """One leaf of a reed: up from its root and bowed over, `wide` at the foot, a point at the tip."""
    for step in range(tall):
        share = step / tall
        x = root + round(lean * share ** 2.2)
        y = foot - step + round(abs(lean) * 0.45 * share ** 4)
        across = max(1, round(wide * (1.1 - share) + 0.3))
        for i in range(across):
            lit = DEEP if dark else (RIM if share > 0.55 else LIGHT) if i == 0 else MID if i == 1 else DEEP
            dot(pixels, x + i, y, DARK if dark and i else lit)


def cattail(pixels, root, tall, lean):
    for step in range(tall):
        dot(pixels, root + round(lean * (step / tall) ** 2), FOOT - step, MID if step % 5 else LIGHT)

    x, y = root + lean, FOOT - tall
    for row in range(9):
        half = 1 if 0 < row < 8 else 0
        for i in range(-half, half + 1):
            dot(pixels, x + i, y + row, RIM if i == -1 and row < 6 else DARK if i == 1 else (58, 40, 34))
    dot(pixels, x, y - 1, LIGHT)
    dot(pixels, x, y - 2, LIGHT)


def lotus_leaf(pixels, x, top, wide, dip):
    """A leaf from the side on its stalk: a shallow dish, its near lip turned up to the light."""
    half = wide // 2
    for column in range(-half, half + 1):
        curve = 1 - (column / (half + 0.6)) ** 2
        rise = round(dip * column / half)
        thick = max(1, round(5 * curve))
        for row in range(thick):
            tone = RIM if row == 0 and column < half * 0.4 else LIGHT if row == 0 else MID if row < 3 else DEEP
            dot(pixels, x + column, top + rise + row - round(curve), tone)

    for y in range(top + 3, FOOT):
        dot(pixels, x + round(1.5 * np.sin((y - top) * 0.12)), y, DEEP if y % 7 else MID)


BED = ((2, 26, -10, 1), (7, 33, 6, 1), (16, 30, -7, 1), (26, 25, 8, 1), (38, 18, 10, 1), (50, 13, 7, 1),
       (0, 21, -7, 0), (5, 31, -3, 0), (11, 37, 7, 0), (15, 24, -8, 0), (20, 34, 11, 0), (28, 20, 9, 0), (35, 24, 5, 0),
       (43, 13, 9, 0))


def reed_bed(pixels, left):
    for root, tall, lean, dark in BED:
        blade(pixels, left + root, tall, lean, 4 if root % 3 else 3, dark=bool(dark))
    cattail(pixels, left + 8, 40, -5)
    cattail(pixels, left + 24, 33, 4)
    lotus_leaf(pixels, left + 47, 200, 23, 2)
    lotus_leaf(pixels, left + 66, 208, 15, -1)


def fronts(width=640, left=100):
    """1.15. Screen column 0 is `left`. The reeds bend in the wind, the boat lifts with the flood, and its
    post and the leaf beside it stay where they are."""
    reeds, boat, moored = (rgba(canvas(width)) for _ in range(3))
    reed_bed(reeds, left - 6)
    sunk_boat(boat, left + BOW, left + 404)
    mooring(moored, left + BOW)
    lotus_leaf(moored, left + BOW - 38, 210, 17, 1)

    return {'reeds': picture_of(reeds), 'boat': picture_of(boat), 'post': picture_of(moored)}
