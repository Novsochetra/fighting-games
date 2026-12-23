"""Where things are in the fall at the end of the Gallery Roofs, and the evening that comes down it.

The whole way down is one picture. A place in it is [x, row]: x from the column under his feet, the row
from the top of the screen he leaves, so 0 to 216 is the roofs' own screen, and the next gallery's begins
at 436. Nothing of it is drawn twice, so no ray, root or stone of it stops at a cut."""
import numpy as np

from bm_kit_matter import noise
from bm_scene_roofs_courses import COLD, DAYS, EVENINGS

LEFT, TOP, WIDE, TALL = -290, 130, 640, 380
# the ridge he stands on, the floor of the gallery under it, the buried hall and the next gallery's top
RIDGE, GALLERY, HALL, FLOOR, NEXT = 144, 200, 254, 396, 436
# the last row of the screen he leaves
SCREEN = 216

# where each ray starts on the ridge, how wide it is there, how strong, and how far each goes over a row
BEAMS = ((-21, 9, 1.0), (4, 6, 0.86), (25, 4, 0.62))
LEAN = 0.42
# only what gets past the broken floor of the gallery goes on
LAST = 11


def grid():
    y, x = np.mgrid[TOP:TOP + TALL, LEFT:LEFT + WIDE]

    return x, y


def box(left, top, right, bottom):
    """The part of the picture between two places in it."""
    return slice(top - TOP, bottom - TOP), slice(left - LEFT, right - LEFT)


def blank():
    return np.zeros((TALL, WIDE, 4), np.uint8)


def strength():
    """How much of the evening reaches each place, 0 to 3 in whole steps: a few rays that lean right, each
    full in its middle and thinner to its sides, the outer one stopped by the floor it falls on. They end
    where the hall does, on its floor and on what stands there."""
    x, y = grid()
    down = y - RIDGE
    found = np.zeros((TALL, WIDE))
    for start, half, full in BEAMS:
        past = np.where(y > GALLERY + 34, start + half < LAST, True) & (y < FLOOR + 3)
        away = np.abs(x - start - down * LEAN) / (half * (1 + down / 420))
        found = np.maximum(found, np.clip(1.5 - away, 0, 1) * full * past * np.clip(1.16 - down / 900, 0, 1))

    grain = noise((WIDE, TALL), (9, 14), 31) * 0.22

    return np.clip(np.floor(found * 3.7 + grain * (found > 0.2)), 0, 3).astype(int)


def lit(tones, light, rows):
    """Tones on the ramp of the light that falls on each: gold as it comes in, pale far down."""
    steps = np.clip(np.round(tones), 0, len(COLD) - 1).astype(int)
    gold = EVENINGS[light, steps]
    pale = DAYS[light, steps]
    deep = noise((WIDE, TALL), (11, 7), 77)[:tones.shape[0], :tones.shape[1]] * 26 + rows

    return np.where((deep > 372)[..., None], pale, gold)
