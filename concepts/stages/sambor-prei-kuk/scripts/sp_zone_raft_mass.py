"""Laterite standing in the old moat, for the raft's own scenery: a solid outline filled with the moat kit's
stone, its tops grassed, its undersides hanging in broken stones and creepers, lit from the upper left and
cool in the shade.
"""
from functools import cache

import numpy as np
from PIL import Image
from scipy import ndimage

from sp_art import GAME, shrunk
from sp_layers_west_kit import image, rgba

KIT = GAME / 'backdrops/sambor-prei-kuk'
WARM, COOL = np.array([1.2, 0.97, 0.8]), np.array([44.0, 70.0, 84.0])
RIM, LINE, JOINT = np.array([236.0, 214.0, 160.0]), np.array([26.0, 48.0, 60.0]), np.array([44.0, 74.0, 86.0])


@cache
def kit(name, share=0.6):
    # the moat kit's stone at the ruins' depth: smaller stones, never blended
    picture = Image.open(KIT / f'{name}.png').convert('RGBA')

    return rgba(shrunk(picture, width=round(picture.width * share)))


def course(width, seed, rows=(7, 19)):
    # the grassed kerb that tops every face, cut from the moat's own material at a shuffled start
    strip = kit('top-sp-moat')[rows[0]:rows[1]]
    start = (seed * 97) % strip.shape[1]

    return np.roll(strip, -start, axis=1)[:, np.arange(width) % strip.shape[1]]


def fringe(width, seed, rows=5):
    strip = kit('fringe-sp-moat')[:rows]
    start = (seed * 61) % strip.shape[1]

    return np.roll(strip, -start, axis=1)[:, np.arange(width) % strip.shape[1]]


def stone(height, width, seed):
    fill = kit('fill-sp-moat')
    rows = (np.arange(height) + seed * 13) % fill.shape[0]
    columns = (np.arange(width) + seed * 151) % fill.shape[1]

    return fill[np.ix_(rows, columns)].copy()


def corbel(mask, left, width, foot, tall, steps=4, rise=3):
    # an opening whose sides come in a stone at a time toward a flat lintel, as the old builders vaulted
    for row in range(foot - tall, foot):
        step = max(0, steps - (row - (foot - tall)) // rise)
        inset = min(round(step ** 1.35 * 2), width // 2 - 3)
        mask[row, left + inset:left + width - inset] = True


def run_left(solid, axis):
    # how many stone pixels lie from each one to the open air on its right (axis 1) or under it (axis 0)
    flipped = np.flip(solid, axis=axis)
    counts = np.zeros(solid.shape)
    line = np.zeros(solid.shape[1 - axis])
    for i in range(solid.shape[axis]):
        cut = np.take(flipped, i, axis=axis)
        line = np.where(cut, line + 1, 0)
        if axis == 0:
            counts[i] = line
        else:
            counts[:, i] = line

    return np.flip(counts, axis=axis)


def lit(values, solid):
    # warm on the upper left of each mass, cool teal toward its lower right, a pale rim where light falls
    right, under = run_left(solid, 1), run_left(solid, 0)
    shade = 0.62 * np.clip(1 - right / 18, 0, 1) + 0.5 * np.clip(1 - under / 12, 0, 1)
    shade = np.clip(shade + np.linspace(-0.1, 0.25, solid.shape[0])[:, None], 0, 0.85)[..., None]
    values[..., :3] = values[..., :3] * WARM * (1.22 - shade * 0.42)
    values[..., :3] += (COOL - values[..., :3]) * shade * 0.38

    edge = solid & ~ndimage.binary_erosion(solid)
    top, left = edge & ~np.roll(solid, 1, axis=0), edge & ~np.roll(solid, 1, axis=1)
    upper_left = top | left

    # full along a top; down a side only on the stones that stand out, so no pale line runs its whole height
    rows = np.arange(solid.shape[0])[:, None] + np.arange(solid.shape[1])[None] * 5
    caught = np.where(top, 0.55, np.where(rows // 4 % 3 == 0, 0.08, 0.3))[..., None]
    values[upper_left, :3] = (values[..., :3] * (1 - caught) + RIM * caught)[upper_left]
    lower_right = edge & (~np.roll(solid, -1, axis=0) | ~np.roll(solid, -1, axis=1)) & ~upper_left
    values[lower_right, :3] = LINE

    return values


def lifted(values):
    # a joint is a cool blue-teal shade, never near black
    light = values[..., :3] @ (0.3, 0.59, 0.11)
    share = 0.6 * np.clip((66 - light) / 40, 0, 1)[..., None]
    values[..., :3] += (JOINT - values[..., :3]) * share

    return values


def mass(solid, voids, seed=1):
    """`solid` and `voids` are masks of one size: stone, and the openings through it (sp_zone_raft_arch.py)"""
    height, width = solid.shape
    values = np.zeros((height, width, 4))
    values[solid] = stone(height, width, seed)[solid]
    values[..., 3] = np.where(solid, 255, 0)

    return image(lifted(lit(values, solid & ~voids)))


def topped(picture, solid, seed):
    # every run of open sky over stone gets the kerb, its grass on the sky; every run of air under it the
    # broken stones and creepers that hang from it
    out = picture.copy()
    tops = solid & ~np.roll(solid, 1, axis=0)
    undersides = solid & ~np.roll(solid, -1, axis=0)
    for mask, strip, lift in ((tops, course, 5), (undersides, fringe, 0)):
        for row in np.unique(np.nonzero(mask)[0]):
            for run in runs(mask[row]):
                laid = strip(run[1] - run[0], seed + row + run[0])
                out.alpha_composite(image(laid), (int(run[0]), int(row - lift)))

    return out


def runs(line, shortest=6):
    edges = np.diff(np.concatenate([[0], line.astype(int), [0]]))
    starts, ends = np.nonzero(edges == 1)[0], np.nonzero(edges == -1)[0]

    return [(start, end) for start, end in zip(starts, ends) if end - start >= shortest]
