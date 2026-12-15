"""Pieces that sit over a joint between two pictures, so no ruled line shows:

- `ride-roots`, `-a`, `-b`, `-c` (64 x 18): a ragged fringe of moss tufts and hanging roots of four lengths, laid along the line where
  a ride's painted shaft hands over to the kit, under the `ride-cornice-*` or in place of it;
- `bank-joint` (20 x 40): a grass clump over the moat bank's earth-to-laterite joint at world
  1660, its roots and moss hanging down the face to the water.

    python3 at_dress_joint.py
"""
import random

import numpy as np
from PIL import Image

from at_dress import DRESS
from at_kits import OUT

ROOT_DARK, ROOT_LIGHT = np.array([62, 40, 30]), np.array([132, 94, 62])


def grass(kit):
    atlas = np.asarray(Image.open(OUT / f'kit-auto-{kit}.png').convert('RGBA')).astype(np.float64)
    mat = atlas[16:19, 16:80].reshape(-1, 4)
    mat = mat[mat[:, 3] > 0][:, :3]
    order = np.argsort(mat @ np.array([0.3, 0.55, 0.15]))

    return [mat[order[int(len(order) * share)]] for share in (0.1, 0.5, 0.9)]


def paint(out, x, y, colour):
    if 0 <= y < out.shape[0] and 0 <= x < out.shape[1]:
        out[y, x, :3] = np.clip(np.rint(colour), 0, 255)
        out[y, x, 3] = 255


def root(out, chooser, x, top, length):
    # a strand down from `top`: a dark edge on its right, light on its left as the sun is
    for y in range(top, top + length):
        paint(out, x, y, ROOT_LIGHT if y % 5 else ROOT_DARK)
        paint(out, x + 1, y, ROOT_DARK)
        if chooser.random() < 0.25:
            x += chooser.choice((-1, 1))


def moss(out, chooser, colours, left, right, top, depth):
    for x in range(left, right):
        hang = chooser.randrange(1, depth + 1)
        for y in range(top, top + hang):
            paint(out, x, y, colours[0] if y == top + hang - 1 else colours[2 if chooser.random() < 0.3 else 1])


# root lengths come in a few sizes, as a fringe of real roots does, never one ruled hem
ROOT_LENGTHS = (4, 7, 10, 14)


def tufts(out, chooser, colours, count):
    # moss in separate tufts along the top, each its own width and its own ragged hang
    for _ in range(count):
        left, width = chooser.randrange(0, out.shape[1] - 3), chooser.randrange(3, 8)
        moss(out, chooser, colours, left, min(out.shape[1], left + width), 0, chooser.randrange(2, 5))


def ride_roots(seed=7):
    chooser = random.Random(seed)
    out = np.zeros((18, 64, 4), dtype=np.uint8)
    x = chooser.randrange(1, 6)
    while x < 61:
        root(out, chooser, x, 0, chooser.choice(ROOT_LENGTHS) + chooser.randrange(0, 3))
        x += chooser.randrange(5, 14)
    tufts(out, chooser, grass('upper'), chooser.randrange(3, 6))

    return out


def bank_joint(seed=11):
    chooser = random.Random(seed)
    out = np.zeros((40, 20, 4), dtype=np.uint8)
    for x in (4, 8, 12, 15):
        root(out, chooser, x, 6, chooser.randrange(18, 33))
    # the clump in the earth's own green, dark at its foot: a fern-like clump, not a pale mop
    colours = [grass('earth')[0] * 0.8, grass('earth')[0], grass('earth')[1]]
    for x in range(1, 19):
        top = 6 - int(5 * (1 - abs(x - 9.5) / 9.5)) - chooser.randrange(0, 2)
        for y in range(top, 9):
            paint(out, x, y, colours[0] if y in (top, 8) else colours[2 if (x * 7 + y * 3) % 5 == 0 else 1])
    moss(out, chooser, colours, 3, 17, 9, 5)

    return out


if __name__ == '__main__':
    # three variants for a ride's joint (`ride-roots-a`..`-c`), `ride-roots` the first of them
    for name, seed in (('ride-roots', 7), ('ride-roots-a', 7), ('ride-roots-b', 17), ('ride-roots-c', 27)):
        Image.fromarray(ride_roots(seed), 'RGBA').save(DRESS / f'{name}.png', optimize=True)
    Image.fromarray(bank_joint(), 'RGBA').save(DRESS / 'bank-joint.png', optimize=True)
    print('drawn ride-roots bank-joint')
