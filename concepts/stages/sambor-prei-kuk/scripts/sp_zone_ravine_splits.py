"""Tall blocks the Ravine's wall has split into (`dress/ra-split-a|b|c.png`), in the wall stones' own shades: a lit
arris along the top, the straw's shade right under it, a mottled face that darkens to its lower right and turns
away in blue-teal, corners knocked off. One in each is cracked across, and the third is broken as well, so no two
of them answer each other.
"""
import numpy as np
from scipy import ndimage

from sp_dress_kit import trimmed
from sp_layers_west_kit import image
from sp_zone_ravine_planes import AWAY, wander

JOINT = np.array([28, 38, 50], float)
# the wall's own clay, from its darkest bed to its sunlit edge
BLOCK = np.array([(66, 54, 54), (92, 62, 52), (116, 74, 54), (140, 90, 60), (166, 112, 74), (206, 156, 106)], float)
# how many rows the straw over them shades, and from how far down they are in the cleft's own dark
STRAW, FOOT = 6, 0.68


def outline(box, slope, chance):
    """the block's own shape: an aslant top, sides that step, a chip off two of its corners"""
    left, top, right, foot = box
    rows, columns = np.indices((foot + 1, right + 1))
    wide, tall = right - left, foot - top
    west, east = (wander(chance, tall + 2, 1, (4, 9)) for _ in range(2))

    down = np.clip(rows - top, 0, tall)
    head = top + np.round(abs(slope) * ((columns - left) if slope > 0 else (right - columns)))
    base = foot - np.round(0.2 * ((columns - left) if slope < 0 else (right - columns)))
    solid = (columns >= left + west[down]) & (columns < right + east[down] - 1) & (rows >= head) & (rows < base)
    for corner in chance.choice(4, 2, replace=False):
        x, y = (left, right)[corner % 2], (top, foot)[corner // 2]
        reach = int(chance.integers(3, 6))
        away = np.abs(columns - x) + np.abs(rows - (y + (abs(slope) * wide if corner // 2 == 0 and (slope > 0) == bool(corner % 2) else 0)))
        solid &= away > reach

    return solid


def beds(tone, box, chance):
    """the old sand lies in beds: a dark line across, broken here and there, the row under it lit"""
    left, top, right, foot = box
    y = top + int(chance.integers(6, 10))
    while y < foot - 4:
        line = y + wander(chance, right - left + 1, 1, (4, 9))
        for x in range(left, right):
            if chance.random() < 0.55:
                tone[line[x - left], x] -= 0.9
                tone[line[x - left] + 1, x] += 0.4

        y += int(chance.integers(5, 12))


def crack(colours, box, chance):
    """broken across on a slant, the lower half's new edge a little lit"""
    left, top, right, foot = box
    y = top + (foot - top) * chance.uniform(0.36, 0.52)
    lean = chance.choice((-0.35, 0.3))
    for x in range(left, right):
        y += lean + chance.choice((-0.8, 0, 0, 0.8))
        colours[round(y), x] = JOINT
        colours[round(y) + 1, x] = colours[round(y) + 1, x] * 0.72 + BLOCK[5] * 0.28


def tall_block(values, box, slope, seed, broken=False):
    left, top, right, foot = box
    chance = np.random.default_rng(seed)
    solid = outline(box, slope, chance)
    rows, columns = np.indices(solid.shape)
    share, down = (columns - left) / (right - left), (rows - top) / (foot - top)
    mottled = ndimage.gaussian_filter(chance.normal(0, 1, solid.shape), (1.5, 1.8))
    tone = 3.9 - 1.3 * share - 1.5 * down + 0.8 * mottled / mottled.std()
    beds(tone, box, chance)
    inside = ndimage.binary_erosion(np.pad(solid, 1), np.ones((3, 3)))[1:-1, 1:-1]
    second = ndimage.binary_erosion(np.pad(inside, 1), np.ones((3, 3)))[1:-1, 1:-1]
    lit = inside & ~second & ~np.roll(inside, 1, axis=0) & (share < 0.86)
    under = np.cumsum(inside, axis=0)
    tone[(under > 1) & (under <= STRAW)] -= 1.5
    tone[lit & (down < 0.5)] = 4.6
    colours = BLOCK[np.clip(np.round(tone), 0, 5).astype(int)]
    edge = 1.02 - 0.5 * down + wander(chance, solid.shape[0], 2, (2, 5))[:, None] / (right - left)
    sunk = down > FOOT + 0.24 * (1 - share) + wander(chance, solid.shape[1], 2, (2, 5))[None] / (foot - top)
    turned = inside & ((share > edge) | sunk)
    steps = np.clip(np.round(tone + 0.9 - 1.1 * down), 0, 4).astype(int)
    colours[turned] = AWAY[steps][turned]
    if broken:
        crack(colours, box, chance)

    colours[solid & ~inside] = JOINT
    here = values[:solid.shape[0], :solid.shape[1]]
    here[solid] = np.dstack([colours, np.full(solid.shape, 255.0)])[solid]


def split(blocks, size, seed, cracked):
    """`blocks` are (left, top, right, foot, slope of the top), the joints between them in their own dark"""
    values = np.zeros((size[1], size[0], 4), float)
    for i, (*box, slope) in enumerate(blocks):
        tall_block(values, box, slope, seed + i, broken=i == cracked)

    solid = values[..., 3] > 0
    gaps = ndimage.binary_closing(np.pad(solid, 8), np.ones((7, 7)))[8:-8, 8:-8] & ~solid
    values[gaps] = (*JOINT, 255)

    return trimmed(image(values))


def build():
    return {
        'ra-split-a': split([(1, 6, 16, 47, -0.3), (15, 0, 28, 43, 0.2), (27, 7, 46, 50, -0.25)], (50, 54), 21, 2),
        'ra-split-b': split([(1, 0, 19, 42, -0.2), (18, 5, 32, 50, 0.3)], (36, 54), 36, 0),
        'ra-split-c': split(
            [(20, 1, 43, 28, 0.2), (1, 7, 22, 34, -0.28), (22, 24, 38, 52, 0.1), (36, 23, 51, 49, 0.3), (1, 30, 23, 53, 0.1)],
            (54, 56), 58, 0,
        ),
    }
