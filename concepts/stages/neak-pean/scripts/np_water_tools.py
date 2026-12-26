"""What Neak Pean's water is drawn with (np_water*.py): noise that tiles sideways and loops over its
frames, and level strokes. Each zone's tones are np_water_looks.py's.
"""
import numpy as np
from PIL import Image

from np_art import save

FRAMES = 4


def picture(pixels):
    out = np.clip(np.asarray(pixels, float), 0, 255).round().astype(np.uint8)
    out[out[..., 3] == 0] = 0

    return Image.fromarray(out)


def wavy(shape, across, down, seed):
    """Smooth noise of about -1..1, grains `across` x `down` pixels, tiling both ways."""
    height, width = shape
    rows = np.fft.fftfreq(height)[:, None] * height
    columns = np.fft.fftfreq(width)[None, :] * width
    keep = np.exp(-((rows * down / height) ** 2 + (columns * across / width) ** 2) * 1.6)
    rng = np.random.default_rng(seed)
    noise = np.fft.ifft2(np.fft.fft2(rng.standard_normal(shape)) * keep).real

    return noise / (noise.std() * 2 + 1e-9)


def looped(shape, across, down, seed, turn):
    """The same noise as it changes over a loop, `turn` 0..1 of the way round it."""
    first, second = (wavy(shape, across, down, seed + part) for part in (0, 1))

    return first * np.cos(2 * np.pi * turn) + second * np.sin(2 * np.pi * turn)


def long_runs(mask, shortest):
    """The mask without level runs under `shortest` pixels (its sides join up): no loose pixels."""
    out = np.atleast_2d(mask).copy()
    for row in out:
        if row.all() or not row.any():
            continue

        turn = int(np.argmin(row))
        rolled = np.roll(row, -turn)
        edges = np.flatnonzero(np.diff(np.concatenate([[0], rolled.astype(int), [0]])))
        for start, end in zip(edges[::2], edges[1::2]):
            if end - start < shortest:
                rolled[start:end] = False

        row[:] = np.roll(rolled, turn)

    return out


def blended(under, over, share):
    """One colour or many laid over others, `share` 0..1 of it."""
    return np.asarray(under, float) * (1 - share) + np.asarray(over, float) * share


def keep_all(found):
    for name, image in found.items():
        save(image, f'fx/{name}.png')

    return found
