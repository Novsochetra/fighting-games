"""What the far shore's wood is planted with: crowns in masses, the silk-cottons over them, the dark
between the trunks and the bushes on the water's edge."""
import numpy as np
from PIL import Image

from bm_inks import BARK, HAZE, in_light
from bm_scene_crossing_crowns import bole, leaves
from bm_scene_crossing_parts import RAMPS, SHORE, aired, clear, lay

# how long the shore's strip is
WIDE = 784

# (crowns of the tree, trunk's middle, its first row, how broad, haze) of the silk-cotton over them all: two or
# three tables of leaves on one pale trunk. One is enough, off to the side and no taller than the temple: the sky by
# that stays its own
GIANT = (((113, 93, 30, 14, 4.6), (155, 95, 34, 15, 4.6), (132, 80, 54, 23, 5.6)), 134, 101, 6, 0.42)
SEED = 3
# low bushes on the water's edge, (from, to, how high, how often one stands there, haze): under the great
# ones, and before the temple; none where the water runs in
BRUSH = ((96, 228, 12, 0.6, 0.4), (290, 350, 10, 0.7, 0.36), (428, 460, 9, 0.8, 0.32), (484, 566, 9, 0.7, 0.32), (562, WIDE - 6, 16, 0.62, 0.22))


def crowns(out, table, seed, air=HAZE['moat']):
    for i, (middle, top, wide, tall, haze, size) in enumerate(table):
        tree = aired(leaves(wide, tall, seed + i * 5, 'moss' if i % 3 else 'leaf', size=size), haze, air)
        lay(out, tree, middle - tree.width // 2, top + tree.height - 1)

    return out


def giant(out):
    """Its trunk and its boughs: what of it the wind does not move. Its leaves are on the shore's flow
    (bm_scene_crossing_wind.py)."""
    tables, middle, first, broad, haze = GIANT
    trunk = aired(bole(broad, SHORE - first, SEED), haze)
    boughs = clear(WIDE)
    for x, top, wide, tall, _ in tables[:2]:
        boughs = bough(boughs, (middle, first + 16), (x, top + tall - 8))

    out.alpha_composite(aired(boughs, haze))

    return lay(out, trunk, middle - trunk.width // 2, SHORE)


def giant_leaves(out, leans=(0, 0, 0)):
    """Its tables of leaves, each `leans` px down the wind."""
    tables, _, _, _, haze = GIANT
    for i, ((x, top, wide, tall, size), lean) in enumerate(zip(tables, leans)):
        crown = aired(leaves(wide, tall, SEED + i * 3, 'leaf', size=size), haze)
        lay(out, crown, x - crown.width // 2 + lean, top + crown.height - 1)

    return out


def bough(canvas, start, end, broad=3):
    """A branch from the trunk up into its table of leaves, lit along its upper side."""
    pixels = np.asarray(canvas).copy()
    stone = RAMPS['stone']
    steps = max(abs(end[0] - start[0]), abs(end[1] - start[1]))
    for i in range(steps + 1):
        share = i / steps
        x = round(start[0] + (end[0] - start[0]) * share)
        y = round(start[1] + (end[1] - start[1]) * share ** 1.5)
        wide = max(2, round(broad * (1 - share * 0.5)))
        for down in range(wide):
            pixels[y + down, x] = (*stone[6 if down == 0 else 4 if down < wide - 1 else 3], 255)

    return Image.fromarray(pixels)


def under_crowns(out, seed=12):
    """The dark between the trunks of the near wood, never one flat tone: pale stems, and the haze of what lies behind."""
    random = np.random.default_rng(seed)
    pixels = np.asarray(out).copy()
    bark, leaf = in_light(BARK, 'moat'), RAMPS['leaf']
    haze = np.array((207, 224, 189))
    first, last, share = 572, WIDE - 8, 0.34
    for x in range(first, last):
        top = SHORE - 21 + int(random.integers(0, 4))
        pixels[top:SHORE, x] = (*(leaf[1] + (haze - leaf[1]) * share).astype(np.uint8), 255)

    x = first + 5
    while x < last - 6:
        wide = int(random.integers(2, 4))
        tone = 4 if random.uniform() < 0.5 else 3
        for i in range(wide):
            pixels[SHORE - 15:SHORE, x + i] = (*bark[tone - (i == wide - 1)], 255)

        x += int(random.integers(9, 24))

    return Image.fromarray(pixels)


def brush(out, seed=70):
    """Bushes in a broken line, some big and some hardly there, the dark of the wood between them."""
    random = np.random.default_rng(seed)
    for first, last, high, often, haze in BRUSH:
        x = first
        while x < last:
            wide, tall = int(random.uniform(1.0, 2.6) * high), int(random.uniform(0.5, 1.2) * high)
            if random.uniform() < often and x + wide + 8 < WIDE:
                bush = aired(leaves(wide, tall, int(random.integers(0, 900)), size=random.uniform(3.4, 5)), haze)
                lay(out, bush, x, SHORE)

            x += int(wide * random.uniform(0.6, 1.0))

    return out
