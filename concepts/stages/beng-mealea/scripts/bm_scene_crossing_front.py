"""What goes by before the fight: round lotus leaves lying on the near water, two or three over each other,
each notched to its middle, dark jade with the sun along the far rim, a bud or a drop of water on them.
All of it lies lower than the raft's own shade, so nothing of it ever comes before a fighter's feet; what stands
up among them is in bm_scene_crossing_front_tall.py."""
import numpy as np
from PIL import Image

from bm_inks import LOTUS
from bm_scene_crossing_front_tall import STANDING
from bm_scene_crossing_parts import RAMPS, WATERS, clear

# a patch's picture: its first row on the screen is 205
TALL = 11
# (middle, row, half its width, half its height, which way its notch lies) of every leaf, the far ones first
PATCHES = (
    (62, ((20, 4, 13, 2.6, 0.9), (41, 6, 16, 3.4, 2.1)), (28, 'bud')),
    (40, ((19, 5, 16, 3.6, 1.1),), (12, 'drop')),
    (94, ((17, 6, 13, 3.0, 2.0), (39, 3, 11, 2.2, 1.0), (68, 6, 17, 3.6, 1.2)), (45, 'flower')),
    (54, ((15, 4, 11, 2.4, 1.2), (34, 6, 15, 3.4, 2.2)), (38, 'drop')),
)


def leaf(pixels, spot, ink):
    middle, row, wide, tall, notch = spot
    y, x = np.mgrid[0:TALL, 0:pixels.shape[1]].astype(float)
    over, down = (x - middle) / wide, (y - row) / tall
    far = np.hypot(over, down)
    turned = np.arctan2(down, over)
    face = (far <= 0.96) & ~((np.abs(turned - notch) < 0.2 * far) & (far > 0.3))

    # a step darker than what grows by the raft, being before all that is fought for
    tones = np.where(over + down * 0.8 < -0.45, 3, np.where(over + down * 0.8 < 0.5, 2, 1))
    # a rib runs from its heart along it
    tones[(np.abs(down + 0.08) * tall < 0.5) & (np.abs(over) < 0.7) & (np.abs(over) > 0.08)] = 1 if ink else 3

    rim = face & ~np.pad(face, ((1, 0), (0, 0)))[:-1]
    under = ~face & np.pad(face, ((1, 0), (1, 0)))[:-1, :-1]
    pixels[under] = (*WATERS[0], 255)
    for step in (1, 2, 3, 4):
        pixels[face & (tones == step)] = (*RAMPS['leaf'][step].astype(np.uint8), 255)

    pixels[rim] = (*RAMPS['leaf'][3].astype(np.uint8), 255)
    pixels[rim & (over < 0.2)] = (*RAMPS['leaf'][4].astype(np.uint8), 255)


def blossom(pixels, x, kind):
    shapes = dict(bud=('..w.', '.ww.', '.wwc', '.cc.', '..g.'), drop=('wc',), flower=('...w...', '.w.w.w.', 'cwwwwwc', '.ccccc.'))
    inks = dict(w=LOTUS[5], c=LOTUS[3], g=RAMPS['leaf'][4])
    rows = shapes[kind]
    top = 3 if kind == 'drop' else 0
    for y, line in enumerate(rows):
        for i, mark in enumerate(line):
            if mark != '.':
                pixels[top + y, x + i] = (*np.asarray(inks[mark]).astype(np.uint8), 255)


def patch(number, dip):
    """One patch; on its second picture the swell has sunk the near leaf a row and lifted the far one."""
    wide, leaves, (x, kind) = PATCHES[number]
    pixels = np.asarray(clear(wide, TALL)).copy()
    for i, (middle, row, half, tall, notch) in enumerate(leaves):
        leaf(pixels, (middle, row + (dip + i) % 2 * 0.8 - 0.4, half, tall, notch), i % 2)

    blossom(pixels, x, kind)

    return Image.fromarray(pixels)


def patches():
    """Every patch in its two pictures, `crossing-pads-<which>-<picture>`."""
    makers = [lambda dip, number=number: patch(number, dip) for number in range(len(PATCHES))] + list(STANDING)

    return {f'pads-{number}-{dip}': make(dip) for number, make in enumerate(makers) for dip in (0, 1)}
