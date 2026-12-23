"""The groves of the far shore, tree by tree: round crowns in two or three storeys on thin pale trunks, bushes at
their feet, each grove going down to the grass at both its ends, so none has an edge."""
import numpy as np
from PIL import Image

from bm_scene_causeway_crowns import BARK, Crown, limb, painted

# (middle, how tall, how far to each side), of one grove the farthest first; then its bushes: (middle, row over the
# grass, how far to each side)
WEST = (((-6, 40, 15), (30, 27, 11), (14, 33, 13)), ((3, 5, 12), (24, 5, 10), (41, 3, 8), (50, 2, 4)))
MIDDLE = (((448, 36, 13), (474, 30, 11), (461, 25, 11)), ((435, 4, 9), (454, 5, 11), (473, 5, 10), (486, 3, 6), (493, 1, 4)))
EAST = (
    ((574, 38, 14), (632, 42, 16), (604, 50, 19), (588, 28, 12), (620, 27, 12)),
    ((548, 2, 5), (562, 5, 9), (584, 6, 12), (606, 5, 12), (628, 6, 13)),
)


def tree(size, spot, seed):
    """A crown in storeys, the upper ones in the light, on a trunk that shows between them."""
    middle, foot, tall, wide = spot
    wood = np.zeros((size[1], size[0], 4), np.uint8)
    top = foot - tall
    limb(wood, (middle + 1, foot), (middle, top + 6), 3, 1)
    limb(wood, (middle, foot - round(tall * 0.42)), (middle - round(wide * 0.6), foot - round(tall * 0.62)), 2)
    limb(wood, (middle, foot - round(tall * 0.46)), (middle + round(wide * 0.6), foot - round(tall * 0.66)), 2)
    random = np.random.default_rng(seed)
    crown = Crown(*size, seed)
    storeys = ((0.1, 0.88, 0.62, 0.24, 0.6), (-0.5, 0.68, 0.56, 0.22, 0.56), (0.52, 0.64, 0.5, 0.2, 0.44), (0.02, 0.56, 0.5, 0.18, 0.42))
    for along, up, across, down, sun in storeys:
        x = middle + along * wide + random.uniform(-1.5, 1.5)
        crown.cloud(x, foot - tall * up + random.uniform(-1, 1), wide * across, max(3, wide * down), 3.6, sun)

    crown.tufts(0.45, (1, 3))

    return painted(crown, wood)


def bushes(size, foot, places, seed):
    crown = Crown(*size, seed)
    for middle, up, wide in places:
        crown.cloud(middle, foot - up, wide, max(2.5, up * 0.9), 3.4, 0.5)

    return painted(crown)


def grove(size, foot, planted, seed):
    trees, low = planted
    out = Image.new('RGBA', size)
    for i, (middle, tall, wide) in enumerate(trees):
        out.alpha_composite(Image.fromarray(tree(size, (middle, foot, tall, wide), seed + i * 5)))

    out.alpha_composite(Image.fromarray(bushes(size, foot, low, seed + 91)))

    return out
