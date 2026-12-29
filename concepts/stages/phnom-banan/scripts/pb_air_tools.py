"""What Phnom Banan's air and water are drawn with (pb_air*.py): noise that tiles sideways and loops
over its frames, light laid in a few flat steps, and small pictures written a letter a pixel. Taken
over from Neak Pean's np_water_tools.py and np_air_tools.py.
"""
import numpy as np
from PIL import Image

FRAMES = 4
WHITE = (252, 250, 236)


def picture(pixels):
    out = np.clip(np.asarray(pixels, float), 0, 255).round().astype(np.uint8)
    out[out[..., 3] == 0] = 0

    return Image.fromarray(out)


def toned(colour, alpha):
    """One colour (or a colour a pixel) under its own alpha, 0..255."""
    rgb = np.broadcast_to(np.array(colour, float), (*alpha.shape, 3))

    return picture(np.dstack([rgb, alpha]))


def stepped(strength, steps=4):
    """0..1 onto `steps` flat tones, their joins left hard: dithered ones show as a screen door."""
    return np.round(np.clip(strength, 0, 1) * steps) / steps


def glow(colour, strength, peak=1.0, steps=4):
    """Light for adding onto the picture: its tone steps down to nothing at the rim."""
    return toned(colour, stepped(strength, steps) * peak * 255)


def inked(rows, colours):
    """A small picture written row by row, a letter a colour, `.` clear."""
    height, width = len(rows), max(len(row) for row in rows)
    out = np.zeros((height, width, 4), np.uint8)
    for y, row in enumerate(rows):
        for x, letter in enumerate(row):
            if letter != '.':
                tone = colours[letter]
                out[y, x] = (*tone[:3], tone[3] if len(tone) > 3 else 255)

    return Image.fromarray(out)


def _spread(size, sigma=1.9):
    away = np.minimum(np.arange(size), size - np.arange(size))
    distance = away[:, None] ** 2 + away[None, :] ** 2

    return np.exp(-distance / (2 * sigma**2))


def soft_threshold(size=32, seed=21):
    """An even but patternless dither (void and cluster), so a shade has no weave of a grid in it."""
    kernel = np.fft.fft2(_spread(size))
    rng = np.random.default_rng(seed)
    crowd = rng.random((size, size)) * 1e-3
    rank = np.zeros((size, size))
    taken = np.zeros((size, size), bool)

    for order in range(size * size):
        spot = np.unravel_index(np.argmin(np.where(taken, np.inf, crowd)), crowd.shape)
        taken[spot] = True
        rank[spot] = order
        one = np.zeros((size, size))
        one[spot] = 1
        crowd += np.fft.ifft2(np.fft.fft2(one) * kernel).real

    return (rank + 0.5) / (size * size)


SOFT = soft_threshold()


def dithered(tone, stretch=4):
    """A tone field put onto whole steps, its grains `stretch` px long."""
    ys, xs = np.mgrid[0 : tone.shape[0], 0 : tone.shape[1]]
    whole = np.floor(tone)

    return (whole + (SOFT[ys % 32, (xs // stretch) % 32] < tone - whole)).astype(int)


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


def dot(out, x, y, tone, alpha=255):
    row, column = round(y), round(x)
    if 0 <= row < out.shape[0] and 0 <= column < out.shape[1]:
        out[row, column] = (*tone, alpha)
