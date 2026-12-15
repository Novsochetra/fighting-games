"""Tall soft smoke plumes for the far layers, in place of the painted columns' stacked balls: a
plume rises from a narrow foot, widens as it climbs and leans left with the morning air (the wind
comes from the sun), its edge broken by drifting noise, its cover stepped and ordered-dithered so it
stays pixel art. Its foot is dark and lit from below by the fire, its top thins to nothing.
"""
import numpy as np
from scipy import ndimage

from bs_art import BAYER, picture


def noise(height, width, seed, scale):
    # smooth value noise: random cells blown up
    rng = np.random.default_rng(seed)
    cells = rng.random((height // scale + 3, width // scale + 3))
    big = ndimage.zoom(cells, scale, order=3)[:height, :width]

    return (big - big.min()) / max(1e-6, big.max() - big.min())


def cover(height, width, lean, seed):
    # `up` is 0 at the foot and 1 at the top
    ys, xs = np.mgrid[0:height, 0:width]
    up = 1 - ys / (height - 1)
    middle = width * 0.7 - lean * up ** 1.5 * width * 0.5
    half = 2 + up ** 0.75 * width * 0.32
    wobble = (noise(height, width, seed, 16) - 0.5) * half * 1.1
    across = np.clip(1 - np.abs(xs - middle - wobble) / half, 0, 1) ** 0.7
    billow = 0.5 + 0.5 * noise(height, width, seed + 1, 8)
    thins = np.clip((1 - up) / 0.5, 0, 1) ** 1.2

    return across * billow * thins


def dithered(share, levels=(0, 0.3, 0.55, 0.75, 0.92)):
    height, width = share.shape
    threshold = BAYER[np.arange(height)[:, None] % 4, np.arange(width)[None, :] % 4]
    steps = np.array(levels)
    index = np.clip(np.searchsorted(steps, share, side='right') - 1, 0, len(steps) - 1)
    low, high = steps[index], steps[np.minimum(index + 1, len(steps) - 1)]
    between = np.where(high > low, (share - low) / np.maximum(high - low, 1e-6), 0)

    return np.where(threshold < between, high, low)


def plume(height, width, colours, seed=1, lean=0.6, strength=1.4):
    # colours: (fire-lit foot, body, sun edge on the right, thin top)
    share = cover(height, width, lean, seed) * strength
    up = np.linspace(1, 0, height)[:, None, None]
    foot, body, edge, top = (np.array(colour, dtype=float) for colour in colours)
    low = np.clip(1 - up * 3, 0, 1) ** 0.8
    colour = foot * low + body * (1 - low)
    colour = colour * (1 - up ** 2) + top * up ** 2
    colour = colour * (0.82 + 0.3 * noise(height, width, seed + 2, 5)[..., None])
    right = np.clip(-np.gradient(share, axis=1) * 6, 0, 1)[..., None]
    colour = colour + (edge - colour) * right * 0.55
    alpha = dithered(np.clip(share, 0, 0.92)) * 255

    return picture(np.dstack([np.clip(colour, 0, 255), alpha]))
