"""The storm's wind in the Laterite Cut's plants, always toward the right: the knoll's fig, its crown
bending further in each frame of a gust while its leaves flutter; the creepers off the tops and the vines
down the back walls, their tips blown out furthest; and the kingfisher's tail."""
import random

import numpy as np
from PIL import Image

from pd_art import home
from pd_hill_kit import picture_of
from pd_zone_cut_walls import HUNG, VINE

# the fig's crown ends on this row of its picture, where the trunk starts
FIG_CROWN = 48
FIG_BENDS = (0, 0.9, 1.9, 2.9, 3.7, 4.4)
# room either side of a picture for what the wind blows out of it
ROOM = 6
# its lime is let down to the cut's olive: it stands beside the crane, which is what is looked at
OLIVE = {(199, 200, 111): (166, 172, 94), (178, 189, 86): (148, 156, 78), (162, 172, 82): (133, 142, 72),
         (143, 151, 75): (117, 126, 66), (122, 128, 70): (102, 109, 60)}
# the carved boss on the pillar under it, a ring of three holes that looked back: `(left, top, right, foot)`
BOSS = (40, 60, 47, 69)
PILLAR = [(144, 62, 42), (165, 73, 42), (126, 50, 36)]

GUSTS = (0.0, 0.35, 0.7, 1.0)
CREEPERS = {0: 2.0, 1: 2.8, 2: 3.8}


def opened(name):
    return np.asarray(Image.open(home(name)).convert('RGBA')).astype(float)


def roomy(pixels):
    return np.pad(pixels, ((0, 0), (ROOM, ROOM), (0, 0)))


def blown(pixels, shift):
    """Every pixel carried right by its own share of `shift`, whole pixels at a time."""
    rows, columns = np.indices(pixels.shape[:2])
    source = columns - np.round(shift).astype(int)
    inside = (source >= 0) & (source < pixels.shape[1])

    return np.where(inside[..., None], pixels[rows, np.clip(source, 0, pixels.shape[1] - 1)], 0)


def crown_shift(shape, frame):
    """The higher the further, and a flutter that runs over the leaves from the left."""
    rows, columns = np.indices(shape)
    up = np.clip((FIG_CROWN - rows) / FIG_CROWN, 0, 1)
    flutter = np.sin(columns * 0.33 + rows * 0.21 - frame * 2.2) * min(frame, 3) / 3

    return FIG_BENDS[frame] * up ** 1.35 + flutter * 0.85 * np.sqrt(up)


def tamed(fig):
    """The painting's lime in the cut's olive, and plain stone where its carved boss was."""
    for lime, olive in OLIVE.items():
        fig[(fig[..., :3] == lime).all(-1), :3] = olive
    left, top, right, foot = BOSS
    for row in range(top, foot):
        for column in range(left, right):
            fig[row, column, :3] = PILLAR[1 if (column + row * 2) % 5 else 0]
    fig[foot - 1, left:right, :3] = PILLAR[2]
    for row in range(top - 2, foot + 9):
        lean = left + 1 + (row - top) // 4
        fig[row, lean:lean + 2, :3] = ((207, 178, 147), (158, 128, 110))

    return fig


def fig_frames():
    fig = roomy(tamed(opened('dress/cut-fig.png')))

    return {f'cut-fig-wind-{i}': picture_of(blown(fig, crown_shift(fig.shape[:2], i))) for i in range(len(FIG_BENDS))}


def creepers():
    """`cut-vine-*`: the kit's creepers hung by their top rows, no two of their strands blown as far."""
    out = {}
    for which, reach in CREEPERS.items():
        still = roomy(opened(f'dress/cut-creeper-{which}-0.png'))
        rows, columns = np.indices(still.shape[:2])
        down = np.clip((rows - 3) / (still.shape[0] - 3), 0, 1)
        own = 0.8 + 0.35 * np.sin(columns * 0.7)
        for i, gust in enumerate(GUSTS):
            out[f'cut-vine-{which}-{i}'] = picture_of(blown(still, gust * reach * own * down ** 1.3))

    return out


def strand(pixels, spot, gust, rng):
    """One vine down a wall with a leaf every third row, its tip out by its length's share of the gust."""
    column, top, long = spot
    reach = gust * (1.2 + long / 16) * rng.uniform(0.75, 1.15)
    for down in range(long):
        column += rng.choice((-1, 0, 0, 0, 0, 1)) if down % 3 == 0 else 0
        x = column + round(reach * (down / long) ** 1.4)
        pixels[top + down, x] = (*VINE[0], 255)
        if down % 3 == 0:
            side = rng.choice((-1, 1)) if gust < 0.5 or down < long / 2 else 1
            pixels[top + down, x + side] = (*rng.choice(VINE[1:]), 255)
            pixels[top + down + 1, x + side] = (*VINE[1], 255)


def wall_vines():
    """`cut-hung-*`: the vines of one back wall, cut to the rows they hang over."""
    out = {}
    for name, (left, right, spots) in HUNG.items():
        first, last = min(top for _, top, _ in spots), max(top + long for _, top, long in spots) + 2
        for i, gust in enumerate(GUSTS):
            pixels = np.zeros((last - first, right - left, 4))
            for seed, (x, top, long) in enumerate(spots):
                strand(pixels, (x - left, top - first, long), gust, random.Random(seed + 40))
            out[f'cut-hung-{name}-{i}'] = picture_of(pixels)

    return out


def kingfisher_flick():
    """`cut-kingfisher-flick`: the kingfisher's tail flicked up a pixel, as it does between dives."""
    bird = opened('dress/kingfisher-0.png')
    flicked = bird.copy()
    flicked[8:13, 0:3] = 0
    flicked[7:12, 0:3] = np.where(bird[8:13, 0:3, 3:] > 0, bird[8:13, 0:3], bird[7:12, 0:3])

    return {'cut-kingfisher-flick': picture_of(flicked)}


def windblown():
    return {**fig_frames(), **creepers(), **wall_vines()}
