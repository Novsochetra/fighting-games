"""The Laterite Cut's stone, cut out of the two paintings of the old quarry: whole blocks with their worn corners, their
pits and the joint round them, laid again course on course to any width. A script never draws a stone."""
from functools import cache

import numpy as np

from pd_art import painting

# whole blocks by their joints: `(top, foot)` of a course, then `(left, right)` of each of its blocks; none that the
# niche's lamp lights
QUARRY = {
    'shaft-quarry': [
        (125, 138, [(9, 35), (35, 60), (60, 86), (86, 113), (113, 132)]),
        (139, 152, [(17, 23), (23, 48), (48, 73), (73, 99), (99, 127)]),
        (152, 165, [(9, 33), (106, 117), (117, 140)]),
        (166, 179, [(23, 48), (99, 126)]),
        (179, 192, [(9, 35), (113, 140)]),
        (192, 205, [(29, 48), (73, 99), (107, 127)]),
        (205, 218, [(35, 60), (60, 86), (86, 113)]),
    ],
    'shaft-quarry-b': [
        (142, 157, [(11, 36), (36, 63), (63, 91), (91, 119)]),
        (157, 172, [(23, 50), (106, 133)]),
        (171, 186, [(11, 36), (36, 60), (97, 121)]),
        (186, 201, [(23, 50), (108, 133)]),
    ],
}
# a sliver of a block on a wall's top reads as a plank, not as a stone
SLIVER = 7
# how much of a stone must lie on the course under it
BORNE = 0.55
# so many ways to lay a wall are tried, and the one that ends nearest to the tops asked for is kept
TRIES = 40


@cache
def blocks(name):
    """Every block of one painting as how light its pixels are against its own middle, so that one from the lamp's side
    and one from the dark lie side by side in one wall; its joint on its right and under it."""
    grey = np.asarray(painting(name, colours=40, keyed=False)).astype(float)[..., :3] @ (0.3, 0.59, 0.11)
    cut = [grey[top + 1:foot + 1, left + 1:right + 1] for top, foot, row in QUARRY[name] for left, right in row]

    return [(block - np.median(block)) / block.std() for block in cut]


def course(name, width, rng):
    """One row of stones: `(left, right, block)`, the first begun before the wall, no stone twice running."""
    kinds = blocks(name)
    x, last, row = -int(rng.integers(0, 24)), None, []
    while x < width:
        kind = int(rng.choice([i for i in range(len(kinds)) if i != last]))
        block = kinds[kind]
        row.append((x, x + block.shape[1], block + rng.choice((-0.45, -0.2, 0.1, 0.35))))
        x, last = x + block.shape[1], kind

    return row


def stood(block, tall):
    """A stone broken off `tall` rows over its foot: its worn brow stays, and the joint under it."""
    return block if tall >= len(block) else np.concatenate([block[:tall - 1], block[-1:]])


def laid(tops, height, seed):
    """Stones under every column's top, each of them there or not as a whole, so a wall ends on its own joints."""
    width = len(tops)
    rng = np.random.default_rng(seed)
    light, solid = np.zeros((height, width)), np.zeros((height, width), bool)
    foot = height
    while foot > tops.min():
        name = 'shaft-quarry' if rng.random() < 0.6 else 'shaft-quarry-b'
        for left, right, block in course(name, width, rng):
            first, last = max(left, 0), min(right, width)
            tall = min(foot - int(np.median(tops[first:last])), len(block)) if first < last else 0
            if tall >= SLIVER and (foot == height or solid[foot, first:last].mean() >= BORNE):
                light[foot - tall:foot, first:last] = stood(block, tall)[:, first - left:last - left]
                solid[foot - tall:foot, first:last] = True

        foot -= len(blocks(name)[0])

    return light, solid


def masonry(tops, height, seed):
    """How light each pixel of a wall is and where it has stone, under a top for every column."""
    def astray(wall):
        solid = wall[1]

        return np.abs(np.where(solid.any(0), solid.argmax(0), height) - tops).sum()

    return min((laid(tops, height, seed * TRIES + i) for i in range(TRIES)), key=astray)
