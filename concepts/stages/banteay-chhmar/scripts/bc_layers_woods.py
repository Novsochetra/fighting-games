"""Far woods and low growth drawn by hand of code: crown over crown, lit from the upper left, in a few flat
tones, with an uneven top and gaps, so no line of trees is a hedge.
"""
import numpy as np
from PIL import Image

from bc_layers_kit import TALL, rgb

LEAF = (2, 3)


def crown(out, middle, size, tones, chance):
    """One crown: clumps of leaves heaped in a flat dome, each clump lit on its upper left."""
    x, top = middle
    wide, tall = size
    clumps = max(4, int(wide / 2.2))
    for i in range(clumps):
        turn = chance.uniform(np.pi, 2 * np.pi)
        reach = chance.uniform(0.2, 0.86)
        at_x, at_y = x + np.cos(turn) * wide * 0.5 * reach, top + tall * 0.62 + np.sin(turn) * tall * 0.5 * reach
        radius = max(1.6, wide * chance.uniform(0.13, 0.22))
        disc(out, (at_x, at_y), (radius * 1.35, radius * 0.95), tones)


def disc(out, middle, radii, tones):
    x, y = middle
    across, down = radii
    rows, columns = np.ogrid[:out.shape[0], :out.shape[1]]
    side, up = (columns - x) / across, (rows - y) / down
    inside = side ** 2 + up ** 2 <= 1
    lean = side * 0.6 + up
    for tone, limit in zip(tones, (9, 0.35, -0.45)):
        out[inside & (lean < limit)] = (*rgb(tone).astype(int), 255)


def woods(width, stretches, tones, seed):
    """`stretches` are (from, to, foot row, how tall, how wide a crown); `tones` shade, body, light."""
    out = np.zeros((TALL, width, 4), np.uint8)
    chance = np.random.default_rng(seed)
    for left, right, foot, tall, wide in stretches:
        x = left + wide * 0.4
        while x < right - wide * 0.3:
            ends = min(1, (x - left + 4) / (wide * 2.2), (right - x + 4) / (wide * 2.2))
            high = tall * (0.45 + 0.55 * ends) * chance.uniform(0.62, 1.0)
            span = wide * chance.uniform(0.8, 1.35)
            body = slice(int(foot - high * 0.55), foot + 1), slice(max(0, int(x - span * 0.46)), int(x + span * 0.46))
            out[body] = (*rgb(tones[0]).astype(int), 255)
            crown(out, (x, foot - high), (span, high * 0.9), tones, chance)
            x += span * chance.uniform(0.45, 0.95)

        out[foot + 1:] = np.where(out[foot + 1:, :, 3:] > 0, 0, out[foot + 1:])

    return Image.fromarray(leafy(out, tones, chance) if len(tones) == 3 else out)


def leafy(out, tones, chance):
    """Small clumps of leaves a tone lighter or darker, so a crown is never a smooth ball."""
    steps = [np.array([*rgb(tone).astype(int), 255]) for tone in tones]
    index = sum(np.where((out == step).all(axis=2), i + 1, 0) for i, step in enumerate(steps))
    turned = index.copy()
    for row, column in zip(*np.nonzero(index)):
        if chance.random() < 0.07:
            long = int(chance.integers(*LEAF)) + 1
            turned[row, column:column + long] = np.where(index[row, column:column + long] > 0, chance.choice([1, 2, 3]), 0)

    for i, step in enumerate(steps):
        out[(turned == i + 1) & (index > 0)] = step

    return out
