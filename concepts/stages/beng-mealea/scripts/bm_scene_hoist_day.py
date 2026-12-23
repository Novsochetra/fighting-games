"""The hole over the raiders' camp, where the day falls in: the trees of the court seen through it, the broken
courses of the wall round it with their ends in the light, a sill of its own stones, what has come down over it
and lies under it, and the light it lays on the wall."""
import numpy as np

from bm_kit_matter import paint
from bm_props_lines import grow
from bm_props_matter import blank, lay
from bm_scene_hoist_light import in_gloom
from bm_scene_hoist_parts import BREACH, TALL, WIDE
from bm_scene_pass_cellar import stone
from bm_scene_pass_court import leaves
from bm_scene_pass_far import DAY, garden
from bm_scene_pass_ledges import moss
from bm_scene_pass_lips import LIP, lip
from bm_scene_pass_rubble import rubble
from bm_scene_pass_stone import painted as inked

# the picture of it: its left edge, its top row, its size in the shaft
LEFT, TOP, SIZE = 2, 566, (124, 118)
COURSE = 10
# how far each course of the hole goes to the left and to the right of its middle, from the top
GONE = ((8, 5), (15, 11), (21, 14), (19, 21), (26, 24), (29, 22), (27, 27), (31, 26))
# how much of the court is seen, a step dimmer than in the gallery: it is far over their heads
SEEN, FROM, HIGH = (DAY * (0.8, 0.88, 0.94)).round(), 338, 62


def rows_of(course):
    top = BREACH[1] + course * COURSE - TOP

    return top, top + COURSE


def hole():
    out = np.zeros(SIZE[::-1], bool)
    middle = BREACH[0] - LEFT
    for course, (left, right) in enumerate(GONE):
        top, foot = rows_of(course)
        out[top:foot, middle - left:middle + right] = True

    return out


def broken_wall(seed=5):
    """The stones each course ends on: a face to us, and at the right the face the day falls on."""
    out, random = blank(*SIZE), np.random.default_rng(seed)
    middle = BREACH[0] - LEFT
    first = rows_of(0)[0]
    stone(out, (middle - 19, first - 9, middle - 3, first + 1), 0.3, 71)
    stone(out, (middle - 3, first - 8, middle + 17, first), 0.36, 72)
    for course, (left, right) in enumerate(GONE):
        top, foot = rows_of(course)
        x, wide = middle - left, int(random.integers(9, 17))
        stone(out, (x - wide, top, x, foot), 0.34 + random.uniform(-0.04, 0.05), 20 + course)
        # turned from the light, it is all shade
        out.light[top:foot, x - 3:x] = np.minimum(out.light[top:foot, x - 3:x], 0.16)
        x, wide = middle + right, int(random.integers(10, 18))
        stone(out, (x, top, x + wide, foot), 0.4 + random.uniform(-0.04, 0.05), 40 + course)
        out.light[top + 1:foot - 1, x:x + 4] = [[0.92, 0.82, 0.7, 0.6]]
        out.light[top, x:x + 5] = 0.94

    return out


def sill(out):
    """One course worn hollow, its edge in the light, the shade under it and what fell off it."""
    top = rows_of(len(GONE))[0]
    middle = BREACH[0] - LEFT
    for left, right, deep, seed in ((-42, -17, 8, 1), (-17, 9, 9, 2), (9, 38, 8, 3)):
        stone(out, (middle + left, top - 1, middle + right, top - 1 + deep), 0.5, seed)
        out.light[top - 1, middle + left:middle + right - 1] = 0.96
        out.light[top, middle + left:middle + right - 1] = 0.84
        out.light[top - 1 + deep:top + 2 + deep, middle + left + 2:middle + right] = 0.06
        out.ink[top - 1 + deep:top + 2 + deep, middle + left + 2:middle + right] = 'slate'

    x, y = np.arange(SIZE[0])[None] - middle, np.arange(SIZE[1])[:, None]
    lying = (y < top) & (y > top - 11 + np.abs(np.abs(x) - 24) * 0.8) & (np.abs(x) < 34)

    return lay(out, only(rubble(*SIZE, 21, where=lying, inside=0.4, base=0.4, deep=0.06), y < top + 1))


def only(drawing, keep):
    away = ~np.broadcast_to(keep, drawing.light.shape)
    drawing.light[away], drawing.ink[away] = np.nan, ''

    return drawing


def roots(out):
    """Out of the joint over the hole, thinner and thinner, and one that has found the sill."""
    middle, top = BREACH[0] - LEFT, rows_of(0)[0]
    for points, thick, seed in (
        (((-14, -6), (-17, 12), (-11, 30), (-15, 52), (-12, 66)), (3.4, 1), 3), (((-15, 14), (-23, 30), (-21, 46)), (1.8, 1), 4),
        (((2, -7), (5, 14), (1, 34), (6, 58), (3, 79), (8, 92)), (4, 1.4), 5), (((4, 22), (13, 38), (11, 54)), (2, 1), 6), (((15, -5), (18, 10), (15, 26)), (2.4, 1), 7),
    ):
        grow(out, [(middle + x, top + y) for x, y in points], thick, seed, base=0.36)

    course = lip(50, (12, 28, 42), 9, base=0.3)

    return lay(out, course, middle - 26, top - LIP - 6)


def breach_view(pixels):
    here = np.s_[TOP:TOP + SIZE[1], LEFT:LEFT + SIZE[0]]
    opened = hole()
    seen = garden(SIZE[0], FROM)[HIGH:HIGH + SIZE[1]]
    near = np.full(SIZE[::-1], np.nan)
    leaves(near, ((44, 58), (40, 66), (86, 54), (82, 62), (88, 78), (36, 88), (62, 30)), 0.6, 8)
    seen = np.where(np.isnan(near)[..., None], recoloured(seen), paint(np.nan_to_num(near), SEEN * 0.72))
    pixels[here][opened] = seen[opened]
    pixels[here][opened, 3] = 255

    whole = np.zeros_like(pixels)
    whole[here] = np.asarray(inked(moss(roots(sill(broken_wall())), 4, much=0.4)))
    # they stand in the wall's own gloom, but in the day before the rest of it
    whole = in_gloom(whole, day=fallen_day() + 1.1)
    shown = whole[..., 3] > 0
    pixels[shown] = whole[shown]

    return pixels


def recoloured(picture):
    """The court in its dimmer tones, step for step."""
    out = picture.copy()
    for before, after in zip(DAY, SEEN):
        out[(picture[..., :3] == before).all(-1), :3] = after

    return out


def fallen_day():
    """How much of it lies on the wall under the hole, in steps of the hall's gloom: aslant, and gone in a dither
    before the hall's vault."""
    middle, top, foot, half = BREACH
    y, x = np.mgrid[0:TALL, 0:WIDE].astype(float)
    round_it = np.clip(1.2 - np.hypot((x - middle - 8) / (half + 30), (y - (top + foot) / 2) / 60), 0, 1)

    return 1.7 * round_it
