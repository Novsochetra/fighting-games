"""What Banteay Chhmar's water is drawn with (bc_water*.py): noise that tiles sideways and loops over
its frames, a patternless dither whose grains lie level as ripples do, and the colours of each zone's
water. The way of it is Neak Pean's; the colours are ours, from the direction's colour script.
"""
import numpy as np
from PIL import Image

from bc_art import save

FRAMES = 4
WHITE = (248, 250, 232)
CREAM = (240, 236, 196)

# the face seen from above (far edge, pale, near), the body behind the road from the line down, and
# the sheet before it: its colour and its share at the line and in the deep, and its rays' strength.
# `spark` is the brightest stroke on its line.
LOOKS = {
    # small jade pools left by the dry season: olive jade over clay
    'baray': {
        'face': [(238, 240, 202), (172, 206, 154), (128, 178, 134)],
        'body': [(112, 164, 122), (92, 144, 110), (74, 122, 98), (60, 100, 86), (50, 82, 74)],
        'tint': [(172, 212, 152), (108, 164, 120), (68, 120, 98), (46, 90, 80)],
        'share': (0.30, 0.66),
        'rays': 0.08,
        'spark': (252, 250, 224),
    },
    # the causeway's lake, jade to a deep teal (the plain look: what names no other)
    'causeway': {
        'face': [(230, 238, 214), (150, 196, 170), (104, 166, 150)],
        'body': [(84, 146, 136), (62, 124, 122), (46, 104, 108), (34, 84, 92), (26, 68, 80)],
        'tint': [(140, 196, 168), (64, 138, 128), (30, 94, 100), (18, 64, 80)],
        'share': (0.16, 0.72),
        'rays': 0.10,
        'spark': WHITE,
    },
    # a teal mirror under a thinning sun: cooler, silver on its face
    'moat': {
        'face': [(232, 236, 220), (166, 192, 182), (118, 162, 162)],
        'body': [(98, 144, 146), (76, 122, 130), (58, 102, 114), (44, 84, 100), (34, 68, 86)],
        'tint': [(156, 192, 182), (82, 134, 138), (44, 96, 110), (28, 70, 92)],
        'share': (0.20, 0.70),
        'rays': 0.07,
        'spark': (250, 250, 236),
    },
    # a still dark-teal pool under the wall, pewter on its face
    'gallery': {
        'face': [(196, 222, 196), (58, 128, 122), (38, 100, 104)],
        'body': [(30, 86, 92), (24, 72, 82), (20, 60, 72), (18, 49, 63), (17, 42, 55)],
        'tint': [(70, 146, 132), (36, 100, 102), (22, 68, 80), (16, 48, 64)],
        'share': (0.40, 0.80),
        'rays': 0.03,
        'spark': (226, 240, 210),
    },
    # the wheel's pit in lamplight: steel blue water that takes the amber of the lamps
    'yard': {
        'face': [(255, 224, 154), (62, 132, 136), (40, 102, 118)],
        'body': [(36, 92, 112), (30, 76, 102), (26, 64, 90), (23, 53, 78), (21, 45, 66)],
        'tint': [(120, 160, 136), (44, 104, 118), (28, 72, 98), (20, 52, 76)],
        'share': (0.36, 0.76),
        'rays': 0.05,
        'spark': (255, 232, 170),
    },
    # a black-teal mirror with the stars of the eclipse in it
    'heart': {
        'face': [(164, 222, 196), (16, 66, 76), (12, 52, 66)],
        'body': [(11, 48, 62), (10, 40, 55), (10, 34, 48), (10, 30, 43), (10, 27, 38)],
        'tint': [(36, 110, 104), (16, 66, 74), (10, 44, 58), (9, 32, 46)],
        'share': (0.56, 0.88),
        'rays': 0.0,
        'spark': (214, 246, 214),
    },
}

# the far water's haze: how far each look goes toward the air over it
HAZE = {'baray': (0.28, (224, 214, 176)), 'causeway': (0.34, (210, 216, 200)),
        'moat': (0.36, (200, 208, 198)), 'gallery': (0.22, (150, 164, 156)),
        'yard': (0.2, (150, 130, 120)), 'heart': (0.12, (60, 104, 104))}
PLAIN = 'causeway'


def picture(pixels):
    out = np.clip(np.asarray(pixels, float), 0, 255).round().astype(np.uint8)
    out[out[..., 3] == 0] = 0

    return Image.fromarray(out)


def _spread(size, sigma=1.9):
    away = np.minimum(np.arange(size), size - np.arange(size))

    return np.exp(-(away[:, None] ** 2 + away[None, :] ** 2) / (2 * sigma**2))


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


def blended(one, other, share):
    return np.array(one, float) * (1 - share) + np.array(other, float) * share


def keep_all(found):
    for name, image in found.items():
        save(image, f'fx/{name}.png')

    return found
