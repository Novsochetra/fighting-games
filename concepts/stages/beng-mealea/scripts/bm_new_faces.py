"""The ground's front face under each floor of the Rubble Field (24-beng-mealea-field-ground.js), out of the four
finished screens: every stretch of painted stone goes to its own floor of the game, as wide and as deep as that
one is there."""
import numpy as np

from bm_new_front import front
from bm_new_join import closer, grown, joined, shorter, taller

ROAD, BOTTOM = 184, 216
# where the water in the temple's low places stands on the painted screens, and in the game
WATER = 204
PAINTED_WATER = {'tree': 201, 'library': 195, 'end': 198}
# grass and moss that stand up over a floor's edge

# (from, to, rise, screen, painted columns, painted floor's row, the painted rows that come twice where it is
# deeper in the game): each floor from left to right
STRETCHES = [
    (-4, 60, 0, 'wood', (0, 36), 179), (60, 76, 8, 'wood', (36, 53), 178), (76, 92, 16, 'wood', (53, 72), 168),
    (92, 108, 24, 'wood', (72, 89), 158), (108, 124, 32, 'wood', (89, 108), 148),
    (124, 140, 40, 'wood', (108, 130), 138), (140, 156, 48, 'wood', (130, 147), 129),
    (156, 172, 16, 'wood', (147, 164), 161), (172, 188, 0, 'wood', (164, 181), 176),
    (188, 220, -8, 'wood', (181, 211), 185), (220, 268, -16, 'wood', (211, 258), 194),
    (268, 300, -8, 'wood', (258, 291), 184), (300, 412, -16, 'wood', (291, 384), 194),
    (412, 428, -8, 'tree', (54, 69), 180), (428, 620, 0, 'tree', (69, 256), 172),
    (620, 636, 16, 'tree', (256, 272), 160), (636, 652, 32, 'tree', (272, 294), 144),
    (652, 700, 48, 'tree', (294, 340), 131), (700, 716, 40, 'tree', (340, 359), 140),
    (716, 876, 32, 'library', (96, 256), 150, (172, 183)), (876, 924, -16, 'library', (256, 302), 184),
    (940, 956, -16, 'library', (302, 317), 180), (956, 972, -8, 'library', (317, 333), 171),
    (1004, 1036, -8, 'end', (117, 140), 181), (1036, 1052, 16, 'end', (140, 161), 161),
    (1052, 1068, 40, 'end', (161, 179), 149), (1068, 1084, 48, 'end', (179, 197), 142),
    (1084, 1100, 56, 'end', (197, 216), 134), (1100, 1148, 64, 'end', (285, 324), 134, (156, 182)),
    (1148, 1264, 56, 'end', (216, 332), 134, (164, 180)),
]


def as_wide(part, width):
    wide = part.shape[1]
    if wide > width:
        return closer(part, (0, wide), wide - width, min(6, max(2, width // 5)))

    if wide < width:
        return joined(part, part, width, min(24, wide // 3, 2 * wide - width))

    return part


def as_deep(part, deep, twice=None, rim=6):
    # the rim it is walked on stays as it is painted: only the courses under it give or take rows
    rows = part.shape[0]
    if deep < 2 * rim:
        return part[:deep]

    if rows > deep:
        return shorter(part, (rim, rows), rows - deep, 3)

    if twice:
        return grown(part, twice, deep - rows, 3)

    while rows < deep:
        more = min(deep - rows, (rows - rim) // 2)
        part = grown(part, (rim + 2, rim + 2 + 2 * more), more, 3) if more > 3 else taller(part, rows - 4, more)
        rows = part.shape[0]

    return part


def face(left, right, rise, screen, columns, floor, twice=None):
    # (its picture, the column and the row it lies on)
    painted = front(screen)[:, slice(*columns)]
    end = PAINTED_WATER.get(screen, BOTTOM)
    body = as_wide(painted[floor:end], right - left)
    wanted = (WATER if screen in PAINTED_WATER else BOTTOM) - (ROAD - rise)

    deeper = twice and tuple(row - floor for row in twice)

    return as_deep(body, wanted, deeper), left, ROAD - rise


def faces():
    return [face(*stretch) for stretch in STRETCHES]
