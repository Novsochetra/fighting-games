"""The turf on the dyke, whole out of its painting (`rework/edge-turf`): dry grass, wet green growth, and the
locks that hang over a corner; the earth under it dark and damp, with no loose clod."""
from functools import lru_cache

import numpy as np

import np_zone_edge_stone as stones
from np_art import pieces
from np_zone_edge_age import LIGHT, red_stone
from np_zone_edge_wall import at_world

DRY, GREEN = range(2)
STRIPS = [(12, 56), (122, 176)]
LOCKS = {'r': (184, 241), 'l': (250, 315)}
# how far a run keeps off a corner its lock covers
KEEP = 34


def mat(pixels, share):
    """The row the grass is thick from, where feet stand; its blades rise over it."""
    return int(np.argmax((pixels[..., 3] > 0).mean(1) > share))


# how the red earth of the painting is dimmed, or its round clods hang under the grass like berries
EARTH_KEPT, EARTH = 0.5, (0.62, 0.62, 0.56)


def damp(pixels):
    """One turf without its loose bits, its earth in the shade of the grass."""
    out = pixels.copy()
    labels = stones.joined(out[..., 3] > 0)
    out[labels != np.bincount(labels[labels > 0]).argmax()] = 0
    earth = red_stone(out)
    rgb = out[..., :3].astype(float)
    grey = (rgb @ LIGHT)[..., None]
    out[earth, :3] = ((grey + (rgb - grey) * EARTH_KEPT) * EARTH).round()[earth]

    return trimmed_under(out, earth)


# a clod is wider than a root: what hangs this wide under the unbroken earth is taken off
ROOT = 3


def trimmed_under(pixels, earth):
    solid = pixels[..., 3] > 0
    ends = max((row for row in range(len(solid)) if solid[row].mean() > 0.72), default=0)
    for row in range(ends + 1, len(solid)):
        line = np.concatenate([[False], solid[row] & (earth[row] | (pixels[row, :, :3].sum(-1) < 120)), [False]])
        edges = np.flatnonzero(line[1:] != line[:-1])
        for start, end in zip(edges[::2], edges[1::2]):
            if end - start > ROOT:
                pixels[row, start:end] = 0

    return pixels


@lru_cache(maxsize=None)
def strip(kind):
    top, foot = STRIPS[kind]

    return damp(np.asarray(stones.cut('edge-turf', 512, 40))[top:foot])


@lru_cache(maxsize=None)
def locks(side):
    """Six of them, left to right: three dry, three green."""
    top, foot = LOCKS[side]
    row = stones.cut('edge-turf', 512, 40).crop((0, top, 512, foot))

    return [damp(np.asarray(lock)) for lock in pieces(row, gap=8, smallest=200)]


def over(canvas, pixels, x, row):
    """The picture laid with its left edge in column x and its first row in `row`, cut by the canvas."""
    pixels = pixels[max(-row, 0):, max(-x, 0):]
    part = canvas[max(row, 0):max(row, 0) + pixels.shape[0], max(x, 0):max(x, 0) + pixels.shape[1]]
    pixels = pixels[:part.shape[0], :part.shape[1]]
    solid = pixels[..., 3] > 0
    part[solid] = pixels[solid]


def lock(canvas, side, which, offset, ground):
    """A lock over the corner at `offset`, a pixel out past the stone."""
    pixels = locks(side)[which]
    x = at_world(offset) - 2 if side == 'l' else at_world(offset) + 2 - pixels.shape[1]
    over(canvas, pixels, x, ground - mat(pixels, 0.85))


def run(canvas, start, end, ground, kind, shift=0, left=None, right=None):
    """Turf from one offset to another; `left` and `right` name the locks over its corners."""
    pixels = strip(kind)
    first = start if left is None else start + KEEP
    last = end if right is None else end - KEEP
    columns = (np.arange(first, last) + shift) % pixels.shape[1]
    over(canvas, pixels[:, columns], at_world(first), ground - mat(pixels, 0.95))
    for side, which, offset in (('l', left, start), ('r', right, end)):
        if which is not None:
            lock(canvas, side, which, offset, ground)
