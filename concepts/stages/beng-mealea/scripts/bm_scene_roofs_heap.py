"""The great heap he is on his way to, against the brightest of the sky: a stump of the middle tower, two
mounds of what fell from it with a saddle between, and on them, each for itself, the trees that pulled
the temple down."""
import numpy as np
from PIL import Image

from bm_kit_matter import cells, noise
from bm_scene_roofs_grown import grown
from bm_scene_roofs_tones import HEAP_STONE, flipped

WIDE, TALL = 262, 80
# the line of its stones, [x, row] from the left: the mounds lean on the stump and run out to the right
MOUNDS = ((0, 74), (8, 60), (18, 48), (34, 36), (60, 26), (74, 34), (88, 47), (104, 55), (122, 57), (136, 50), (150, 39), (168, 28), (186, 24), (200, 32), (214, 43), (232, 54), (248, 66), (262, 78))
# what stands of the tower, tier over tier: [left, right, top, foot], each with its cornice
TIERS = ((36, 68, 24, 40), (39, 64, 14, 24), (43, 60, 5, 14), (46, 56, 0, 5))
# the trees: which, how tall, where its foot is, turned over, and whether it stands before the stones
STANDING = (
    ('tall', 62, 84, 46, False, False), ('low', 30, 112, 58, True, True), ('lean', 46, 146, 46, False, True),
    ('low', 50, 192, 28, True, True),
)


def fallen_heap():
    """The mounds stone by stone, no two alike and none in a row, each lit on its upper left; the tower's
    courses still lie as they were laid."""
    y, x = np.mgrid[0:TALL, 0:WIDE]
    crest = np.interp(np.arange(WIDE), *zip(*MOUNDS))
    stone = cells((WIDE, TALL), (12, 8), 8, 0.42, 0.34, 1.2)
    # a stone is there whole or not at all: by where its middle is
    middle = crest[np.clip((x - stone['place'][..., 0] * 6).round(), 0, WIDE - 1).astype(int)]
    there = (y - stone['place'][..., 1] * 4 > middle) & (y > crest - 5)
    each = np.random.default_rng(5).uniform(-0.7, 0.7, stone['count'])[stone['stone']]
    tone = 2.7 + each - stone['place'][..., 0] * 1.1 - stone['place'][..., 1] * 1.5 - x / WIDE * 0.7
    tone += noise((WIDE, TALL), (4, 3), 3) * 0.4
    tone[stone['gap'] < 1.0] = 0
    out = np.where(there, tone, np.nan)
    for number, (left, right, top, foot) in enumerate(TIERS):
        tier(out, left, right, top, foot, number)

    sunny = ~np.isnan(out) & np.isnan(np.roll(np.pad(out, 1, constant_values=np.nan), (1, 1), (0, 1))[1:-1, 1:-1])
    out[sunny] = 6
    solid = ~np.isnan(out)
    pixels = np.zeros((TALL, WIDE, 4), np.uint8)
    pixels[solid, :3] = HEAP_STONE[np.clip(np.nan_to_num(out).round(), 0, 6).astype(int)][solid]
    pixels[solid, 3] = 255

    return Image.fromarray(pixels)


def tier(out, left, right, top, foot, number):
    """One storey of the tower: a cornice that stands out, a wall in its shade, a stone gone on the right."""
    x = np.arange(WIDE)
    side = np.clip((x - left) / (right - left), 0, 1)
    for row in range(top, foot):
        cornice = row - top < 2
        inside = (x >= left - cornice) & (x < right + cornice - (row - top > 3) * (number % 2) * 3)
        tone = 4.6 - side * 2.4 if cornice else 3.3 - side * 2.0 - (row - top == 2) * 1.4
        joints = ((x + (row // 4) * 5) % 9 == 0) | ((row - top) % 4 == 3)
        out[row, inside] = (tone - joints * 1.1 * (not cornice))[inside]


def heap_and_trees(wind):
    """[its stones, its trees with where each stands in the picture of the stones, before them or behind]."""
    trees = []
    for name, tall, x, foot, turned, before in STANDING:
        tree = grown(name, tall, 'HEAP_LEAF', 'MID_WOOD', 3, lambda middle, row, x=x: round(wind(x + middle / 2)))
        trees.append((flipped(tree) if turned else tree, x, foot + 3, before))

    return fallen_heap(), trees
