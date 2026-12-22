"""What shows that the flood goes on through the causeway: the wave that stands off the right of each
pier, and what the frangipani drops into it."""
import random

import numpy as np
from PIL import Image

from pd_zone_court_ink import dot, hexed

FRAMES = 4
FOAM = hexed('#fff6da', '#ecd296', '#b98f58')
PETAL = hexed('#fffaf0', '#f8d4c8', '#e8a868', '#8a6844')
LEAF = hexed('#a8a850', '#6e7434', '#c89a4c', '#7c6040')
LONG = 24


def pier_wave(frame, seed=6):
    """Two arms that part from the pier's corner, one along its line and one toward the viewer, in
    dashes that run off to the right, shorter and duller the farther they are, foam flecks between."""
    rng = random.Random(seed)
    out = np.zeros((7, LONG + 2, 4), np.uint8)
    for fall, gap in ((0.05, 7), (0.24, 6)):
        for x in range(LONG):
            if (x - frame * gap / FRAMES) % gap < gap * (0.72 - x / LONG * 0.4):
                tone = 0 if x < 6 else 1 if x < 16 else 2
                dot(out, x, 1 + round(fall * x), FOAM[tone])
    for _ in range(6):
        x, born = rng.randrange(3, 14), rng.randrange(FRAMES)
        age = (frame - born) % FRAMES
        if age < 3:
            dot(out, x + age * 2, 2 + rng.randrange(1, 3) * (x > 7), FOAM[age])
    for x in range(-1, 3):
        dot(out, x + 1, 0 if (x + frame) % 3 else 1, FOAM[0])

    return Image.fromarray(out)


def drawn(rows, tones):
    out = np.zeros((len(rows), len(rows[0]), 4), np.uint8)
    for y, row in enumerate(rows):
        for x, tone in enumerate(row):
            if tone != '.':
                dot(out, x, y, tones[int(tone)])

    return Image.fromarray(out)


def current():
    waves = {f'court-pier-wave-{frame}': pier_wave(frame) for frame in range(FRAMES)}

    return {**waves, 'court-petal-adrift': drawn(('.00.', '0021', '3333'), PETAL),
            'court-leaf-adrift': drawn(('..00.', '01112', '.333.'), LEAF)}
