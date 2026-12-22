"""The headman's stair: five boards on one cut stringer from his deck to the landing, two thin stilts
under it, and the weed that grows up a thin post."""
import numpy as np

from pd_zone_village_matter import INK, blank, box
from pd_zone_village_posts import FOOT
from pd_zone_village_water import TIMBER, WEED, stilt

TREAD = 8
TREADS = 5


def stringer(canvas, left, right, first):
    """The stair's side board: cut in steps along its top, slanting along its foot, its grain running
    with it."""
    rng = np.random.default_rng(80)
    own = np.repeat(rng.uniform(-1.3, 1.1, 120), 2)
    for x in range(left, right):
        step = (x - left) // TREAD
        start, end = first + step * TREAD + 4, first + (x - left) + 14
        for y in range(start, end):
            level = 3.1 + own[(y - x) % 200] - (y < start + 2) * 1.6 - (y > end - 4) * 0.9
            canvas[y, x] = (*TIMBER[int(np.clip(round(level), 1, 5))], 255)
        canvas[end, x] = (*INK, 255)


def tread(canvas, left, top_row, own):
    for x in range(left - 1, left + TREAD + 1):
        for down, level in enumerate((6, 5, 4)):
            canvas[top_row + down, x] = (*TIMBER[max(1, level - own - (x > left + TREAD - 2))], 255)
    box(canvas, left - 1, top_row + 3, left + TREAD + 1, top_row + 4, INK)
    canvas[top_row:top_row + 3, left + TREAD + 1] = (*INK, 255)


def weeds(canvas, left, wide, tide, seed):
    """A skin of weed round a post, as high as the last flood stood: round as the post is, running up
    its grain in streaks of uneven length."""
    rng = np.random.default_rng(seed)
    for i in range(wide):
        across = i / max(1, wide - 1)
        start = tide - (0, 2, 3, 1, 0, 1, 4, 5, 2, 1, 0, 2, 3, 1)[(i + seed * 3) % 14]
        for y in range(start, canvas.shape[0]):
            level = 3.1 - 2.6 * across ** 1.3 - (rng.random() < 0.25) + (y == start)
            if canvas[y, left + i, 3] and not (y < start + 5 and rng.random() < 0.22):
                canvas[y, left + i] = (*WEED[int(np.clip(round(level), 0, 3))], 255)


def stair(rise=80, drop=48):
    """Five treads from the headman's deck down to the landing. The picture starts two columns before
    the first of them, its row 0 at the deck; under it only two thin stilts stand in the water."""
    canvas = blank(46, rise + FOOT)
    landing = 34
    stilt(canvas, 20, 38, rise + FOOT, 4)
    stilt(canvas, landing + 2, drop + 14, rise + FOOT, 6)
    weeds(canvas, 20, 4, rise - 2, 3)
    weeds(canvas, landing + 2, 6, rise - 3, 4)
    stringer(canvas, 2, 2 + TREADS * TREAD, TREAD)
    canvas[drop:drop + 14, landing:] = 0
    canvas[drop + 4:drop + 8, 2:6] = 0
    for i in range(TREADS):
        tread(canvas, 2 + i * TREAD, (i + 1) * TREAD, i % 3 == 1)
    canvas[drop:drop + 2, landing:] = 0

    return canvas
