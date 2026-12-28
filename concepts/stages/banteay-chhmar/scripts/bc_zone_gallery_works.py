"""The raiders' works in the Carved Gallery (`zg-`): the frame round the panel and the winch, both
duller than the carving, and the crane that swings a carved slab out over the sunken bay.
"""
import math

import numpy as np
from PIL import Image

from bc_art import boxed, graded
from bc_ec_common import moving, stillness
from bc_ec_gallery import crates_cover, frame_picture, winch
from bc_ec_lib import blank, cols_of, given, put, small

DUSK = (0.84, 0.82, 0.74)
SWING = 12
REACH = 2.4


def crane():
    """The ordered crane with one post, its arm long enough to clear the bay's edge."""
    whole = given('raider-crane')
    parts = [piece for _, piece in sorted(boxed(whole), key=lambda one: one[0][0])]
    gantry, slab = parts[0].crop((45, 0, 129, 84)), parts[1].crop((0, 13, 41, 59))
    values = np.asarray(gantry).copy()
    # its own hook and rope: the slab brings a rope of its own
    values[27:, 60:] = 0
    longer = cols_of(Image.fromarray(values), 113, (46, 60))

    return longer, slab


def swung(slab, frame):
    """The slab on its rope a little off the plumb line: each row moved by whole pixels."""
    lean = REACH * math.sin(2 * math.pi * frame / SWING)
    canvas = blank(slab.width + 8, slab.height)
    for y in range(slab.height):
        row = slab.crop((0, y, slab.width, y + 1))
        put(canvas, row, 4 + round(lean * y / slab.height), y)

    return canvas


def crane_frames():
    gantry, slab = crane()
    pulley = gantry.width - 13
    frames = []
    for frame in range(SWING):
        canvas = blank(gantry.width + 22, 96)
        put(canvas, gantry, 0, 0)
        put(canvas, swung(slab, frame), pulley - slab.width // 2 - 4, 24)
        frames.append(graded(canvas, (0.92, 0.94, 0.96), 0.82))

    return frames


def work_pieces():
    return {
        'zg-frame': stillness(graded(small(frame_picture(), 1, 16), DUSK, 0.46), behind=True),
        'zg-winch': stillness(graded(winch()['ga-winch']['frames'][0], (0.9, 0.9, 0.94), 0.66)),
        # half the wall's colour, or they outshine the panel
        'hide-crates-dusk': stillness(graded(crates_cover(), (0.8, 0.82, 0.82), 0.56)),
        'zg-crane': moving(crane_frames(), 13, behind=True),
    }
