"""Under the floors: the piers they stand on, the wall broken open between them so that the old flooded gallery
shows (bm_scene_pass_mid.py)."""
import numpy as np

from bm_kit_matter import noise
from bm_scene_pass_bond import small_stones
from bm_scene_pass_parts import LEFT, TALL, WIDE, clear, lipped, spread
from bm_scene_pass_road import CELLARS, columns, floor_rows

COURSE = 10
# each pier: its middle, how wide, the seed; what it carries starts a little over it
PIERS = ((412, 14, 1), (458, 13, 2), (510, 15, 3), (570, 14, 5), (715, 13, 6), (756, 16, 7), (797, 15, 8), (847, 13, 9))
CARRIED = 152
# the cellar a lamp burns in has a back for it to fall on: from, to, the row its ceiling is
ROOM = (506, 568, 152)


def stone(out, box, light, seed):
    """One squared block: lit along its top and its left, dark along its foot and its right."""
    left, top, right, foot = box
    grain = noise((max(16, right - left), max(16, foot - top)), (5, 3), seed)
    for y in range(top, foot):
        for x in range(left, right):
            tone = light + 0.1 * grain[y - top, x - left] + 0.16 * (x - left < 2) - 0.16 * (right - x <= 3) + 0.14 * (y == top) - 0.1 * (foot - y == 2)
            out.light[y, x], out.ink[y, x] = np.clip(tone, 0.1, 0.9), 'slate'

    out.light[foot - 1, left:right] = 0.05
    out.light[top:foot, right - 1] = 0.07


def pier(out, middle, wide, seed, top=CARRIED, foot=None):
    """A stack of blocks on a wider one, a wider one on it: none of its joints on the next one's line."""
    random = np.random.default_rng(seed)
    column = middle - LEFT
    foot = foot or int(floor_rows()[column])
    left = column - wide // 2
    stone(out, (left - 4, foot - 6, left + wide + 4, foot), 0.46, seed)
    stone(out, (left - 3, top, left + wide + 3, top + 6), 0.42, seed + 40)

    y = top + 6
    while y < foot - 6:
        deep = min(foot - 6 - y, COURSE + int(random.integers(-2, 3)))
        deep = foot - 6 - y if foot - 6 - y - deep < 5 else deep
        slip = int(random.integers(-1, 2))
        if random.random() < 0.4 and wide > 14:
            joint = left + wide // 2 + int(random.integers(-3, 4))
            stone(out, (left + slip, y, joint, y + deep), 0.5, seed + y)
            stone(out, (joint, y, left + wide + slip, y + deep), 0.4, seed + y + 1)
        else:
            stone(out, (left + slip, y, left + wide + slip, y + deep), 0.46, seed + y)

        y += deep


def opened(out):
    """The wall gone between the piers, a stone at a time, the light of the far water on the ends left."""
    x, y = columns()[None], np.arange(TALL)[:, None]
    for i, (first, last, top) in enumerate(CELLARS):
        course = y // 11
        ragged = [np.random.default_rng(60 + i * 2 + side).integers(-7, 8, TALL // 11 + 1)[course] for side in (0, 1)]
        clear(out, np.broadcast_to((x >= first + 8 + ragged[0]) & (x < last - 6 + ragged[1]) & (y >= top - 6), (TALL, WIDE)))

    return lipped(out)


def backed(out):
    """The back of that cellar, in the shade of its ceiling and of the pier the day comes past."""
    first, last, top = ROOM
    x, y = columns()[None], np.arange(TALL)[:, None]
    back = spread(small_stones(base=0.32, bite=0.7), WIDE, TALL, 60, 30)
    shade = 0.16 * (y < top + 5) + 0.08 * (y < top + 10) + 0.1 * (x < first + 26) + 0.05 * (x < first + 34)
    here = np.isnan(out.light) & (x >= first) & (x < last) & (y >= top - 4)
    out.light[here], out.ink[here] = np.clip(np.nan_to_num(back.light, nan=0.3) - shade, 0.08, 0.9)[here], 'slate'

    return out


def cellars(out):
    backed(opened(out))
    for middle, wide, seed in PIERS:
        pier(out, middle, wide, seed)

    return out
