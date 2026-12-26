"""The Laterite Cut's back walls: the old quarry's own stones (`pd_zone_cut_masonry`) in the wall's tones, one plane behind
another, a lit lip on each, the storm's light on its left edge, a damp foot, and the shade a nearer plane leaves at the
foot of the one behind it. Flat tones, no dither and no lone pixels."""
import numpy as np

from pd_hill_kit import HEIGHT, picture_of
from pd_zone_cut_masonry import masonry
from pd_zone_cut_stone import tops_of

# dark to light: the wet red-maroon of the cut's rock seen through the rain, a step greyer than the road's
WALL = np.array([(48, 28, 35), (76, 45, 48), (103, 65, 62), (128, 84, 76), (153, 107, 92), (188, 142, 116)], float)
# the storm's low light on what faces the open sky
STORMLIT = np.array((176, 122, 86), float)
LAST = len(WALL) - 1
CONTACT = 7
# the wall's heart, so far under its tops, shows where two planes leave a gap between them
CORE = 14


def sides(solid):
    """The open left end of a bench catches the light, its open right end stands in its own shade."""
    left = solid & ~np.pad(solid, ((0, 0), (1, 0)))[:, :-1]
    right = solid & ~np.pad(solid, ((0, 0), (0, 2)))[:, 2:]
    left[:, 0] = right[:, -1] = right[:, -2] = False

    return left * 1.6 - right * 1.5


def settled(tones, solid):
    """Whole tones with no pixel left alone among neighbours that all differ from it."""
    index = np.clip(np.round(tones), 0, LAST).astype(int)
    padded = np.pad(index, 1, mode='edge')
    near = np.stack([padded[:-2, 1:-1], padded[2:, 1:-1], padded[1:-1, :-2], padded[1:-1, 2:]])
    alone = (near != index).all(0) & solid

    return np.where(alone, np.sort(near, axis=0)[1], index)


def damp(shape):
    """The flood drew this far up the foot of every wall."""
    rows = np.arange(shape[0])[:, None]

    return 0.6 * (rows > 156) + 0.6 * (rows > 172)


def bench(width, steps, seed, light=0.0):
    """One plane of stone under its steps, `light` tones up or down."""
    stones, solid = masonry(tops_of(steps, width), HEIGHT, seed)
    tops = np.where(solid.any(0), solid.argmax(0), HEIGHT)
    depth = np.arange(HEIGHT)[:, None] - tops[None]
    tones = 2.6 + light + stones * 0.95 - np.clip(depth / 90, 0, 1) * 0.7 - damp(solid.shape) + sides(solid)
    tones = np.where(depth == 0, 4 + light, tones)

    return settled(tones, solid), solid, tops


def in_contact(pixels, behind, tops):
    """The foot of what stands behind, dark where the nearer bench's top meets it."""
    for column, top in enumerate(tops):
        for up in range(1, CONTACT + 1):
            row = top - up
            if 0 <= row < HEIGHT and behind[row, column]:
                pixels[row, column, :3] *= 1 - 0.42 * (1 - up / (CONTACT + 1))

    return pixels


def stormlit(pixels, solid, behind, tops, seed):
    """A thin ochre edge down every left side that stands against the sky, bright at its lip and broken by
    chips, more of them the further down; where another bench stands behind it (`behind`) the stone only turns
    a tone lighter, or the wall would be so many cut-outs laid on one another."""
    edge = solid & ~np.pad(solid, ((0, 0), (1, 0)))[:, :-1]
    edge[:, 0] = False
    chips = np.repeat(np.random.default_rng(seed).random(HEIGHT // 3), 3)
    for row, column in np.argwhere(edge):
        depth = row - tops[column]
        if behind[row, column - 1]:
            pixels[row, column, :3] = WALL[3 if chips[row] < 0.6 else 2]
        elif chips[row] < 0.9 - depth / 90:
            pixels[row, column, :3] = STORMLIT if depth < 34 else WALL[4]
        elif depth > 2:
            pixels[row, column, :3] = WALL[2]


def quarried(width, planes, seed):
    """`planes` from the furthest to the nearest, each `(steps, light)` with its steps as `(left, right, top)`."""
    pixels = np.zeros((HEIGHT, width, 4))
    behind = np.zeros((HEIGHT, width), bool)
    core = [(left, right, top + CORE) for steps, _ in planes for left, right, top in steps]
    for i, (steps, light) in enumerate([(core, -0.8), *planes]):
        index, solid, tops = bench(width, steps, seed + i * 10, light)
        pixels = in_contact(pixels, behind, tops)
        pixels[solid] = np.dstack([WALL[index], np.full(index.shape, 255.0)])[solid]
        stormlit(pixels, solid, behind, tops, seed + i)
        behind |= solid

    return picture_of(pixels)
