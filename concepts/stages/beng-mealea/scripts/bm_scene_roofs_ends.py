"""Where a roof of the Gallery Roofs ends in the air, and the way back up to the ridge: stones laid whole,
the ends long and short by turns so they bite into what they close, gold at the head and blue at the foot."""
import numpy as np
from PIL import Image

from bm_kit_roof_light import BLUE, BROWN, GOLD
from bm_scene_roofs_masonry import OTHER, STONE, SUNNY, Masonry, stone
from bm_scene_roofs_net import laid
from bm_scene_roofs_roots import DAY_ROOT

LINE = (20, 38, 58)
# a roof's end from under its capping down: [first row, last, how far it reaches in, its ramp, how light]
END = ((0, 9, 13, GOLD, 3.7), (9, 16, 8, BROWN, 3.4), (16, 23, 12, BLUE, 3.2))
# the way up, [left, top, right, foot, how light, how much of the sun it has: all, its head, none], the
# farther stones first, then the ones he sets his feet on
ALL, HEAD, NONE = range(3)
STEPS = (
    (0, 61, 16, 74, 2.3, NONE), (15, 59, 35, 74, 2.6, NONE), (34, 62, 50, 74, 2.2, NONE), (13, 46, 30, 60, 2.8, NONE), (29, 48, 46, 62, 2.5, NONE),
    (17, 31, 34, 47, 3.1, HEAD), (33, 33, 48, 49, 2.7, NONE), (34, 18, 50, 34, 3.0, NONE), (18, 17, 36, 32, 3.3, ALL),
    (0, 32, 18, 49, 3.2, ALL), (0, 48, 14, 62, 2.7, HEAD), (18, 8, 33, 18, 3.4, ALL), (32, 8, 46, 19, 3.0, HEAD), (20, 0, 37, 9, 3.6, ALL), (36, 0, 50, 9, 3.4, HEAD),
)
# what they lie in, so no hole between them shows the forest: [left, top, right, foot]
BEHIND = ((1, 34, 46, 72), (19, 2, 46, 40))


def on_ramp(tone, ramp):
    return ramp[np.clip(np.nan_to_num(tone).round(), 0, 7).astype(int)]


def roof_end(hand='r', seed=5):
    """The dark return of the vault, stone over stone, with the root of something that lives on it."""
    wide, tall = 16, 30
    out = np.zeros((tall, wide, 4), np.uint8)
    random = np.random.default_rng(seed)
    for number, (top, foot, reach, ramp, light) in enumerate(END):
        back = number % 2
        left, right = wide - 2 - reach, wide - 1 - back
        tone = stone((foot - top, right - left), light, random)
        across = np.arange(right - left)[None]
        # the side that looks away from the sun is a narrow return, not a rounded edge
        tone = np.where(across >= right - left - 4, np.minimum(tone, 2.6) - 0.9, tone)
        there = ~np.isnan(tone)
        out[top:foot, left:right] = (*LINE, 255)
        out[top:foot, left:right, :3][there] = on_ramp(tone, ramp)[there]
        out[foot - 1, left:right] = (*LINE, 255)

    laid(out, (2, 1, [(11, 7), (12, 12), (9, 18), (11, 24), (10, 29)]), DAY_ROOT, seed)

    return Image.fromarray(out if hand == 'r' else out[:, ::-1])


def torn_end(wide=20, tall=27):
    """The last roof's end toward the sun: its capping broken off short over the ends of its courses, so what is
    lightest is the break itself."""
    out = np.zeros((tall, wide, 4), np.uint8)
    random = np.random.default_rng(23)
    for top, foot, left, right, ramp, light in ((0, 10, 2, 20, GOLD, 4.6), (9, 18, 6, 17, BROWN, 3.6), (17, 27, 3, 15, BLUE, 3.4)):
        tone = stone((foot - top - 1, right - left - 1), light, random)
        y, x = np.mgrid[0:tone.shape[0], 0:tone.shape[1]]
        chip = np.interp(y[:, :1], range(9), (4, 2, 2, 1, 0, 0, 1, 1, 2)[:9]).round()
        tone = np.where(x < chip, np.nan, np.where(x < chip + 2, tone + 1.3, tone))
        there = ~np.isnan(tone)
        line = np.pad(there, ((0, 1), (0, 1))) | np.pad(there, ((1, 0), (0, 1))) | np.pad(there, ((0, 1), (1, 0)))
        out[top:foot, left:right][line] = (*LINE, 255)
        out[top:foot - 1, left:right - 1, :3][there] = on_ramp(tone, ramp)[there]

    laid(out, (2, 1, [(8, 6), (7, 11), (10, 17), (8, 25)]), DAY_ROOT, 6)

    return Image.fromarray(out)


# the camp's roof where it starts over its broken eave, [left, top, right, foot, its ramp, how light]
HEEL = (
    (2, 14, 15, 23, BROWN, 3.1), (14, 14, 24, 23, BROWN, 2.6), (23, 14, 34, 23, BROWN, 3.0),
    (33, 6, 46, 15, BROWN, 2.7), (31, 0, 47, 7, BROWN, 3.5),
)


def heel(wide=48, tall=23):
    """The return of the camp's roof over the eave's own course: they lie in the shade of what is over them,
    so only their upper edges have the sun."""
    out = np.zeros((tall, wide, 4), np.uint8)
    random = np.random.default_rng(15)
    for left, top, right, foot, ramp, light in HEEL:
        tone = stone((foot - top - 1, right - left - 1), light, random)
        there = ~np.isnan(tone)
        out[top:foot, left:right] = (*LINE, 255)
        out[top:foot - 1, left:right - 1, :3][there] = on_ramp(tone, ramp)[there]

    return Image.fromarray(out)


def climb(tall=72, wide=50):
    """The way back up: the vault's own stones as they came down, each whole, gold where the sun comes in
    after them. Their right side is stepped: it lies against the wall's own courses."""
    out = Masonry(0, 0, wide, tall)
    random = np.random.default_rng(12)
    for box in BEHIND:
        out.fill(box)

    for left, top, right, foot, light, sun in STEPS:
        tone = stone((foot - top - 1, right - left - 1), light, random)
        y, x = np.mgrid[0:tone.shape[0], 0:tone.shape[1]]
        lit = (y < (len(tone) if sun == ALL else 3)) & (sun != NONE)
        lit &= (x < (right - left) * 0.72 + (y % 5 > 2)) | (y < 2)
        tone = tone + lit * 0.9 + (y == 0) * lit
        out.fill((left, top + 2, right, foot))
        out.put((left, top, right - 1, foot - 1), tone, np.where(lit, SUNNY, np.where(sun == ALL, OTHER, STONE)))

    return out.picture()
