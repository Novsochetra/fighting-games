"""The great fig that took the wall of the last gate: trunk, roots and crown on a strip of their own that
leans with the air, one root over the bank's edge and one over the gate's own gable. All of it is set
down in the screen's own columns and rows, so its parts meet."""
import numpy as np
from PIL import Image

from bm_art import trimmed, without_specks
from bm_kit_matter import noise, paint, ramp
from bm_scene_field_roots import limb
from bm_scene_sanctuary_crown import crown, leafy

BARK = ramp('#0f2f38', '#1d444d', '#345f64', '#54807d', '#7ea596', '#abc7ad', '#d6e4c6')
PAD = 16
SIZE = (384 + PAD * 2, 216)
# (x, row, half its width) from the crown down: the trunk, what it stands on, and its boughs
TRUNK = [(324, -6, 7), (321, 24, 7.5), (315, 58, 8.5), (309, 92, 9.5), (306, 122, 11), (306, 146, 13)]
BOUGHS = [
    [(316, 66, 4), (304, 56, 3.4), (290, 52, 2.6), (276, 53, 1.6), (268, 50, 1)],
    [(319, 44, 3.6), (308, 34, 2.8), (298, 30, 1.8), (292, 24, 1)],
    [(318, 56, 3.8), (330, 46, 3), (344, 42, 2.2), (356, 34, 1.2)],
]
# the root that goes in behind the ledge, clear of the stair, and comes out again lower down between two stones
BEHIND_LEDGE = [(305, 98, 4.6), (299, 124, 4.4), (295, 143, 3.8), (296, 160, 3.4)]
# one root from the gable to the water: it bends over the edge of the walk in a knuckle and thins only under that
OVER_BANK = [(310, 147, 3.3), (306, 151, 3.8), (303, 157, 3.7), (301, 166, 3.3), (303, 177, 2.9), (300, 189, 2.4), (302, 200, 1.7), (299, 209, 0.8)]
ROOTS = [
    [(312, 108, 4), (322, 132, 4), (330, 158, 3.4)],
    [(302, 112, 4), (300, 134, 3.6), (303, 160, 3)],
    BEHIND_LEDGE,
    [(308, 116, 4.4), (307, 136, 4.6), (304, 160, 4)],
]
# the first row of what lies before the walk line and not before the gate
KNUCKLE = 150
# over the gable's left shoulder and down beside its pillar
OVER_GABLE = [(312, 62, 3.6), (322, 70, 3.2), (329, 78, 3.1), (328, 90, 3), (322, 101, 3), (320, 116, 3), (319, 129, 3), (316, 139, 3.2), (310, 147, 3.3), (306, 152, 3.5)]
TENDRIL = [(330, 84, 1.3), (336, 92, 1), (335, 103, 0.8), (337, 112, 0.5)]
CROWN = (
    ('k', 318, 26, 0.6), ('j', 322, 8, 0.8), ('l', 312, 62, 0.5), ('i', 334, 52, 0.7), ('n', 326, 72, 0.8), ('g', 284, 9, 0.1), ('q', 314, 44, 0.5),
    ('f', 292, 27, 0.2), ('h', 298, 63, 0.6), ('e', 270, 20, 0.0), ('d', 290, 41, 0.4), ('c', 277, 58, 0.4), ('b', 261, 33, 0.0), ('a', 254, 48, 0.1),
)
# clumps before the trunk, so that it goes up into its crown and not past it
BEFORE = (('p', 299, 41, 0.3), ('r', 302, 21, 0.4), ('o', 322, 60, 0.6))


def moved(points, x=0, y=0):
    return [(px + x, py + y, half) for px, py, half in points]


def barked(light, step=0.0):
    """Light, 0 to 1, onto the bark of the hour; where a limb leaves the light it is a line."""
    return Image.fromarray(paint(light * (len(BARK) - 1) - step, BARK))


def wood(places, size, x=PAD, y=0):
    light = np.full((size[1], size[0]), np.nan)
    for i, points in enumerate(places):
        limb(light, moved(points, x, y), 11 + i, 0.6, contrast=0.36, grain=0.1)

    return light


def aged(light, seed):
    """Paler and darker tongues of bark that run up the stem and end each at a height of its own: a patch with a
    level edge would look like a join."""
    height, width = light.shape
    patch = noise((width, height), (7, 40), seed)
    runs = np.random.default_rng(seed).integers(0, 22, width)
    rows = (np.arange(height)[:, None] + runs) % height

    return light + 0.07 * np.round(patch[rows, np.arange(width)] * 1.7) / 1.7


def fig():
    """The strip: crown, boughs before it, the trunk, and the few clumps that hang before that."""
    out = leafy(crown(SIZE, [(name, x + PAD, y, dim) for name, x, y, dim in CROWN], 5, 0.35))
    out.alpha_composite(barked(wood(BOUGHS, SIZE), 0.8))
    stem = wood([*ROOTS[:2], TRUNK, *ROOTS[2:]], SIZE)
    out.alpha_composite(barked(aged(stem, 4), 0.4))
    out.alpha_composite(leafy(crown(SIZE, [(name, x + PAD, y, dim) for name, x, y, dim in BEFORE], 45, 0.35, 5)))

    return without_specks(out, 6)


def over_bank():
    """Where it comes over the edge of the walk and goes on down its face. Its upper rows are the ones the gate's own picture ends
    with, so the two are one."""
    light = wood([OVER_GABLE, OVER_BANK], (128, 216), x=-272)
    light[:KNUCKLE] = np.nan

    return trimmed(barked(light, 0.3))


def over_gable(size, left, top):
    """On the gate's own picture, whose upper left corner stands at `left`, `top` of the screen."""
    return barked(wood([TENDRIL, OVER_GABLE], size, -left, -top), 0.3)
