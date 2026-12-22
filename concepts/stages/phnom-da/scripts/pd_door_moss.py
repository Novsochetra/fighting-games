"""What grows on Phnom Da's tower: moss along its ledges and grass on its tiers, in the olive of the
court's kerb, so the tower stands in the court's own green. Drawn on the door's own pixels.
"""
import numpy as np
from PIL import Image

LIT = {'h': (163, 160, 82), 'm': (128, 131, 62), 'd': (97, 103, 47), 'k': (67, 72, 34)}
SHADED = {'h': (84, 90, 48), 'm': (62, 72, 48), 'd': (46, 56, 48), 'k': (36, 44, 46)}

GRASS = {
    'tall': ('..h.....', 'h.m...h.', '.mm.h.m.', '.dmmmhd.', '..dkdk..'),
    'low': ('h...h', '.m.hm', '.dmmd', '..kd.'),
    'tuft': ('h..h', '.mm.', '.kd.'),
}
# how many pixels moss hangs down, column by column, read from another place for each clump
DRIPS = (2, 3, 2, 2, 4, 5, 3, 2, 2, 1, 2, 3, 6, 4, 2, 1, 1, 2, 3, 3, 2, 4, 2, 1, 2, 2, 3)

# ledges of the sprite: column, row, how many columns, in the sun or not
MOSS = [
    (97, 224, 17, True), (118, 224, 4, True), (186, 224, 22, False), (229, 224, 12, False),
    (39, 111, 6, True), (108, 109, 6, True), (92, 40, 11, True), (152, 110, 19, False),
    (175, 110, 6, False), (164, 68, 12, False), (160, 40, 8, False),
]
# a kind of grass, its middle column, and in the sun or not: it stands on the outline there
TUFTS = [
    ('tall', 216, False), ('low', 203, False), ('low', 192, False), ('tuft', 178, False),
    ('low', 87, True), ('tuft', 98, True), ('tall', 129, True), ('low', 150, False),
]


def hung(values, run):
    column, row, columns, sunny = run
    tones = LIT if sunny else SHADED
    for i in range(columns):
        x = column + i
        deep = 1 if i in (0, columns - 1) else DRIPS[(column * 7 + i) % len(DRIPS)]
        for down in range(deep):
            tone = 'h' if down == 0 else 'k' if down == deep - 1 else 'md'[(x // 2 + down) % 2]
            values[row + down, x] = (*tones[tone], 255)


def grown(values, kind, middle, sunny):
    drawing = GRASS[kind]
    tones = LIT if sunny else SHADED
    left = middle - len(drawing[0]) // 2
    outline = values[:, left + 1:left + len(drawing[0]) - 1, 3].argmax(axis=0).max()
    for up, line in enumerate(reversed(drawing)):
        for i, tone in enumerate(line):
            if tone in tones:
                values[outline - up, left + i] = (*tones[tone], 255)


def overgrown(picture, headroom):
    """The door with its green on it, `headroom` rows taller for the grass on its top."""
    values = np.asarray(picture).copy()
    for run in MOSS:
        hung(values, run)

    values = np.vstack([np.zeros((headroom, *values.shape[1:]), np.uint8), values])
    for tuft in TUFTS:
        grown(values, *tuft)

    return Image.fromarray(values)
