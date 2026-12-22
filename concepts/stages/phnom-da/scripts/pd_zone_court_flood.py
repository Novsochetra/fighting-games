"""What the risen flood does over the court: its lap along the drowned kerb, so the floor under it can
be seen, and a lotus pad torn off its stem."""
import random

import numpy as np
from PIL import Image

from pd_zone_court_ink import dot, hexed

FRAMES = 4
FOAM = hexed('#fffbee', '#f6e2b0', '#cfa468')
# what a tongue of foam throws on the water under it, and the kerb seen through that water, row by row
# from three under the line: [its colour, how much of it is seen, how much of its length]
UNDER = (104, 74, 46)
DROWNED = (((236, 206, 146), 235, 1), ((190, 150, 100), 225, 1), ((150, 114, 76), 215, 0.96), ((74, 52, 42), 205, 0.94),
           ((128, 96, 66), 185, 0.86), ((116, 86, 60), 160, 0.74), ((100, 74, 54), 130, 0.6), ((88, 66, 50), 100, 0.4))
JOINT, PETAL = (74, 52, 42), (164, 126, 84)
KERB, DEEP = 130, 12
PAD = {'l': '#d2cc7c', 'm': '#8a9a4a', 'n': '#5c7238', 'd': '#33452c', 'r': '#7a4a3c'}
TORN = '''
...lllmm...mm...
.lmmmmmm..mnnnr.
lmmmmnn.nnnnnndd
..ddddddddddd...
'''


def lap(x0, wide, age, pixels):
    """One tongue of the lap: it runs up over the edge, breaks, and slides off in dashes."""
    for i in range(wide):
        share = i / max(1, wide - 1)
        bow = round(1.6 * (1 - (2 * share - 1) ** 2) * (0.4, 1, 0.8, 0.3)[age])
        if age == 3 and i % 5 > 2:
            continue
        dot(pixels, x0 + i, 1 + bow, FOAM[1 if age == 3 or share < 0.12 or share > 0.86 else 0])
        dot(pixels, x0 + i, 2 + bow, UNDER, 170)
        if age == 1 and 0.25 < share < 0.65:
            dot(pixels, x0 + i, bow, FOAM[0])
        if age == 2 and i % 3:
            dot(pixels, x0 + i, 2 + bow, FOAM[2])


def drowned_edge(pixels, rng):
    """The paving's edge three rows under the line, a warm dark band of slab, groove and petals from the
    pier to the stair, torn by the ripples into lying strokes the deeper it goes."""
    for down, (colour, seen, whole) in enumerate(DROWNED):
        x = -rng.randint(0, 5)
        while x < KERB:
            run = rng.randint(5, 14)
            if rng.random() < whole:
                for column in range(max(0, x), min(KERB, x + run)):
                    joint = column % 23 == 9 and down < 3
                    petal = down > 3 and column % 9 in (1, 2, 3)
                    dot(pixels, column, 4 + down, JOINT if joint else PETAL if petal else colour, seen)
            x += run


def kerb_foam(frame, seed=17):
    """The whole length of the paving's edge, a tongue beside a tongue, each on a beat of its own."""
    rng = random.Random(seed)
    pixels = np.zeros((DEEP, KERB, 4), np.uint8)
    drowned_edge(pixels, random.Random(seed + frame % 2))
    x = 0
    while x < KERB:
        wide = min(rng.randint(9, 19), KERB - x)
        lap(x, wide, (frame + rng.randrange(FRAMES)) % FRAMES, pixels)
        x += wide

    return Image.fromarray(pixels)


def torn_pad():
    rows = TORN.strip('\n').split('\n')
    out = Image.new('RGBA', (max(map(len, rows)), len(rows)))
    for y, row in enumerate(rows):
        for x, key in enumerate(row):
            if key in PAD:
                out.putpixel((x, y), (*hexed(PAD[key])[0], 255))

    return out


def flood_pieces():
    return {**{f'court-kerb-foam-{i}': kerb_foam(i) for i in range(FRAMES)}, 'court-pad-torn': torn_pad()}
