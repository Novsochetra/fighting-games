"""`rd-root-shelf` (52 x 20): a strangler fig's buttress roots heaved up out of the road's earth,
for the Jungle Road's first screen, which must stay level for the title screen (round 2, fix 2):
the ground reads as not flat while the hero walks on in front of it. Thick roots arch out of a
low earth mound and run down to the ground line on both sides, each outlined, lit along its top
from the upper left, with moss on the highest; the last row is its contact shadow, so the game
sinks it as the other small dressing (`GROUND_SINK`).

    python3 at_root_shelf.py
"""
import random

import numpy as np
from PIL import Image

from at_dress import DRESS
from at_dress_joint import grass

WIDTH, HEIGHT = 52, 20
WOOD = (np.array([156, 116, 76]), np.array([112, 78, 52]), np.array([58, 38, 30]))
EARTH = np.array([92, 52, 38])
SHADOW = [28, 52, 64, 120]


def bezier(start, control, end, steps=60):
    t = np.linspace(0, 1, steps)[:, None]

    return (1 - t) ** 2 * np.array(start) + 2 * (1 - t) * t * np.array(control) + t ** 2 * np.array(end)


def root_mask(start, control, end, thick):
    mask = np.zeros((HEIGHT, WIDTH), dtype=bool)
    ys, xs = np.mgrid[0:HEIGHT, 0:WIDTH]
    for i, (x, y) in enumerate(bezier(start, control, end)):
        radius = thick * (1 - 0.5 * i / 60)
        mask |= (xs - x) ** 2 + (ys - y) ** 2 <= radius ** 2

    return mask


def painted(out, mask):
    # a root over what is drawn: mid wood, lit where open above or to the left, outlined round
    light, middle, dark = WOOD
    padded = np.pad(mask, 1)
    up, left = padded[:-2, 1:-1], padded[1:-1, :-2]
    edge = mask & ~(up & left & padded[2:, 1:-1] & padded[1:-1, 2:])
    out[mask, :3] = middle
    out[mask & ~up, :3] = light
    out[mask & up & ~left, :3] = light * 0.92
    out[edge & ~(mask & ~up), :3] = dark
    out[mask, 3] = 255


def mound(out):
    for x in range(5, WIDTH - 5):
        top = HEIGHT - 2 - int(11 * np.sin(np.pi * (x - 5) / (WIDTH - 10)))
        out[top:HEIGHT - 1, x, :3] = EARTH
        out[top, x, :3] = EARTH * 1.25
        out[top:HEIGHT - 1, x, 3] = 255


def filled_under(out):
    # no sky under an arch: every column is earth in shade from its highest root down
    for x in range(WIDTH):
        rows = np.where(out[:, x, 3] > 0)[0]
        if rows.size:
            hole = out[rows[0]:HEIGHT - 1, x, 3] == 0
            out[rows[0]:HEIGHT - 1, x][hole] = [*(EARTH * 0.7).astype(np.uint8), 255]


def mossed(out, chooser):
    colours = grass('earth')
    for x in range(WIDTH):
        rows = np.where(out[:, x, 3] > 0)[0]
        if rows.size and rows[0] < HEIGHT - 7 and chooser.random() < 0.6:
            for dy in range(chooser.randrange(1, 3)):
                out[rows[0] + dy, x, :3] = colours[1 + (x + dy) % 2] if dy else colours[2]


def root_shelf(seed=21):
    chooser = random.Random(seed)
    out = np.zeros((HEIGHT, WIDTH, 4), dtype=np.uint8)
    mound(out)
    for end_x in (2, 10, 42, 50, 18, 34, 26):
        top = (WIDTH / 2 + chooser.randrange(-6, 7), chooser.randrange(3, 6))
        bend = ((top[0] + end_x) / 2, chooser.randrange(4, 9))
        painted(out, root_mask(top, bend, (end_x, HEIGHT - 2), chooser.choice((2.8, 3.2, 3.6))))
    filled_under(out)
    mossed(out, chooser)
    feet = np.where(out[HEIGHT - 2, :, 3] > 0)[0]
    out[HEIGHT - 1, max(0, feet[0] + 1):min(WIDTH, feet[-1] + 3)] = SHADOW

    return out


if __name__ == '__main__':
    Image.fromarray(root_shelf(), 'RGBA').save(DRESS / 'rd-root-shelf.png', optimize=True)
    print('drawn rd-root-shelf')
