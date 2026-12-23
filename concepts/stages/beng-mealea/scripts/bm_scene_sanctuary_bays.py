"""What moves on the water of the two bays of the gallery (bm_scene_sanctuary_face.py): the low mist that lies on it behind
the stones and never over them, the night that glints on it, and what the water throws of that up on the far wall."""
import numpy as np
from PIL import Image

from bm_scene_sanctuary_crypt import LEFT, TOP, WATER_ROW
from bm_scene_sanctuary_face import BAYS, openings
from bm_scene_sanctuary_water import FRAMES, STEPS, bank

# the mist on the water of each bay of the gallery: (column, half its width, how high over the water)
HUMPS = {
    'court': ((176, 10, 2.6), (211, 9, 2.4), (222, 8, 2)),
    'gate': ((306, 9, 2.6), (347, 9, 2), (360, 8, 3)),
}
# where the night glints on it: (first column, row, how long)
GLINTS = {
    'court': ((166, 205, 9), (174, 208, 7), (206, 205, 6), (212, 207, 9), (180, 205, 5)),
    'gate': ((305, 206, 7), (311, 209, 5), (341, 207, 6), (343, 205, 11), (347, 210, 7)),
}
# its light on the wall over it: thin lines that climb, bend and go out, each (first column, row, how long, where in its time it starts)
RIPPLES = {
    'court': ((160, 199, 11, 0), (172, 196, 9, 2), (207, 199, 10, 4), (214, 196, 8, 1)),
    'gate': ((303, 199, 12, 0), (306, 194, 10, 3), (310, 189, 7, 5), (356, 199, 12, 1), (358, 194, 11, 4), (361, 188, 8, 2)),
}
RIPPLE = ((0, 0, 0), (18, 40, 38), (32, 66, 62), (40, 80, 74), (26, 54, 50), (14, 32, 30))


def bay_box(name):
    """(which opening, the part of the screen its pictures take)."""
    which = list(HUMPS).index(name)

    return openings()[which], BAYS[which]


def cut(picture, box):
    left, top, right, bottom = box

    return picture.crop((left - LEFT, top - TOP, right - LEFT, bottom - TOP))


def on_bay(name, frame):
    opening, box = bay_box(name)
    humps = [(column - LEFT, half, tall) for column, half, tall in HUMPS[name]]

    return cut(bank(opening, WATER_ROW - TOP, humps, frame), box)


def glints(name, frame):
    """Short level dashes that come and go, each in its own time, and none on a stone."""
    opening, box = bay_box(name)
    out = np.zeros((*opening.shape, 4), np.uint8)
    for i, (first, row, long) in enumerate(GLINTS[name]):
        phase = (frame + i * 2) % STEPS
        wide = (0, long // 3, long * 2 // 3, long, long * 2 // 3, long // 3)[phase]
        start = first - LEFT + (long - wide) // 2
        out[row - TOP, start:start + wide] = (*((206, 240, 222) if phase == 3 else (104, 170, 164)), 255)

    rippled(out, RIPPLES[name], frame)
    out[~opening] = 0

    return cut(Image.fromarray(out), box)


def rippled(out, lines, frame):
    """Laid on as light, so each is hardly more than a breath on the stones."""
    for first, row, long, start in lines:
        age = (frame + start) % STEPS
        for i in range(long):
            down = row - age // 2 + round(1.3 * np.sin((i + age * 1.5) * 0.9 + start))
            # it is never whole: a gap runs along it
            if age and (i + age * 2) % 7 > 1:
                out[down - TOP, first - LEFT + i] = (*RIPPLE[age], 255)


ON_WATER = {
    **{f'fx/heap-bank-{name}-{i}': (lambda name=name, i=i: on_bay(name, i)) for name in HUMPS for i in range(FRAMES)},
    **{f'fx/heap-glint-{name}-{i}': (lambda name=name, i=i: glints(name, i)) for name in HUMPS for i in range(STEPS)},
}
