"""What moves in the flooded gallery under the court: the low mist that lies on its water behind the stones of each
opening, never over them, and the thread of water that still runs out of the sanctuary by its own stone spout, as it was
laid to nine hundred years ago, and falls into the gallery under the last gate."""
import numpy as np
from PIL import Image

from bm_art import outlined, without_specks
from bm_inks import OUTLINE, STONE, WATER
from bm_kit_heap_light import patchy
from bm_kit_matter import paint
from bm_scene_sanctuary_adit import OPENING, WATER_AT
from bm_scene_sanctuary_air import MIST
from bm_scene_sanctuary_inks import BLUES
from bm_scene_sanctuary_trees import inside

FRAMES = 8
WET = WATER['blue']
# how thick it lies, from its edge in
THICK = (0.2, 0.36, 0.52)


def bank(mask, line, humps, frame):
    """`humps`: (column, half its width, how high over the water's `line`). They swell and sink and slip a little to one
    side and back, each in its own time; the bank thins to nothing at both ends."""
    height, width = mask.shape
    y, x = np.mgrid[:height, :width].astype(float)
    turn = 2 * np.pi * frame / FRAMES
    cover = np.full(mask.shape, -9.0)
    for i, (column, half, tall) in enumerate(humps):
        at, up = column + 2.4 * np.sin(turn + i * 1.9), tall + 1.2 * np.sin(turn * (1 + i % 2) + i * 2.3)
        cover = np.maximum(cover, 1 - np.hypot((x - at) / half, np.where(y <= line, (line - y) / up, (y - line) / 3.2)))

    lumps = patchy((width, height), (5, 4), 9) * 0.22 + ((x + y) % 2 - 0.5) * 0.14
    level = np.select([cover + lumps > at for at in (0.62, 0.34, 0.08)], THICK[::-1], 0)
    out = np.zeros((height, width, 4), np.uint8)
    out[level > 0, :3] = MIST
    out[..., 3] = (level * 255 * mask).round()
    out[out[..., 3] == 0] = 0

    return without_specks(Image.fromarray(out), 4)


# the part of the adit's picture (bm_scene_sanctuary_shaft.py) that is seen through its opening, and the raiders' lamp
# that stands before that
ADIT, LAMP_THERE = (24, 16, 72, 52), (51, 41, 66, 48)


def in_adit(frame):
    left, top, right, bottom = ADIT
    mask = inside((right, bottom), OPENING)[top:bottom, left:right].copy()
    lamp = slice(LAMP_THERE[1] - top, LAMP_THERE[3] - top), slice(LAMP_THERE[0] - left, LAMP_THERE[2] - left)
    mask[lamp] = False

    return bank(mask, WATER_AT - top, ((12, 13, 6), (24, 10, 4), (36, 12, 6.5)), frame)


# the spout: a long stone that comes out of the wall end on, its channel worn round by the water. No beast's head on it
SPOUT = (
    '.ooooooooooooo.',
    'o6665555554432o',
    'o5444444443322o',
    'o4333333332221o',
    'o433oooooo2221o',
    'o43obbbbbbo221o',
    'o33obbccbbo211o',
    '.o2obcccbbo11o.',
    '..oo.....ooo...',
)


def spout():
    out = np.zeros((len(SPOUT), len(SPOUT[0]), 4), np.uint8)
    inks = {'o': OUTLINE['heap'], 'b': WET[2], 'c': WET[5], **{str(i): (STONE['heap'] if i > 2 else BLUES)[i] for i in range(7)}}
    for y, row in enumerate(SPOUT):
        for x, key in enumerate(row):
            if key != '.':
                out[y, x] = (*np.asarray(inks[key]).astype(int), 255)

    return Image.fromarray(out)


# rows it falls, and the column of its middle in a picture this wide
FALL, WIDE, MIDDLE, STEPS = 37, 23, 11, 6


def falling(frame):
    """A thread two or three wide with knots of light that slide down it, a ring that opens where it lands, and drops
    thrown up beside that."""
    out = np.zeros((FALL + 6, WIDE, 4), np.uint8)
    put = lambda x, y, ink: out.__setitem__((y, x), (*WET[ink].astype(int), 255))
    for y in range(FALL):
        run = (y * 1.0 - frame * 36 / STEPS / 4) % 9
        sway = MIDDLE + (1 if (y + 2 * frame) % 13 > 9 and y > 12 else 0)
        put(sway - 1, y, 4 if run < 5 else 3)
        put(sway, y, 6 if run < 4 else 5)
        if y < 9 or run < 3:
            put(sway + 1, y, 4)

    for i, start in enumerate((0, STEPS // 2)):
        age = (frame + start) % STEPS
        reach = 2 + age * 2
        for x in range(MIDDLE - reach, MIDDLE + reach + 1):
            edge = MIDDLE + reach - x < 3 or x - (MIDDLE - reach) < 3
            if 0 <= x < WIDE and edge and age < STEPS - 1:
                put(x, FALL + (abs(x - MIDDLE) < reach - 1) * 2, 5 if age < 3 else 4)

    for x in range(MIDDLE - 3, MIDDLE + 4):
        put(x, FALL, 6 if (x + frame) % 3 else 5)

    for i, (across, tall) in enumerate(((-4, 5), (3, 6), (5, 3), (-6, 3))):
        share = ((frame + i * 1.7) % STEPS) / STEPS
        up = round(4 * tall * share * (1 - share))
        if up > 0:
            put(MIDDLE + round(across * (0.5 + share * 0.7)), FALL - up, 5)

    return Image.fromarray(out)


WATERS = {
    'dress/heap-spout': spout,
    **{f'fx/heap-spring-{i}': (lambda i=i: falling(i)) for i in range(STEPS)},
    **{f'fx/heap-bank-adit-{i}': (lambda i=i: in_adit(i)) for i in range(FRAMES)},
}
