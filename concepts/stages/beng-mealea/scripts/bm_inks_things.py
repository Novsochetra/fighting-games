"""Small painted things for the sheet of inks: crowns, decks, water, cloth and lamps, each out of one
ramp's tones, to see the ramps at work."""
import numpy as np
from PIL import Image

from bm_glow import threshold
from bm_kit_matter import LIGHT, noise, paint
from bm_kit_masonry import cut_up
from bm_kit_wood import log, post

CLAY_LAMP = ('.######.##', '455443##.2', '3443321.2.', '.332211...', '..3221....', '..2111....')
FLAME_ROWS = ('..5..', '..5..', '.456.', '.466.', '34664', '35663', '.343.')


def drawn(rows, colours):
    """A picture out of rows of digits, each the step of a ramp."""
    steps = {'.': np.nan, '#': 5.0}

    return paint(np.array([[steps.get(mark, mark) for mark in row] for row in rows], float), colours)


def sky(size, colours, seed):
    """Bands of air, dithered into each other, with long clouds that catch the light."""
    width, height = size
    down = np.arange(height)[:, None] / height
    clouds = np.maximum(0, noise(size, (70, 9), seed) - 0.15) * 1.7
    tones = down ** 0.8 * (len(colours) - 1.6) + clouds
    # each band stays plain and only its last third is dithered into the next, or the whole sky buzzes
    part = np.clip((tones % 1 - 0.5) * 3 + 0.5, 0, 1)

    return paint(np.floor(tones) + (threshold(height, width) < part), colours)


def clumps(size, count, seed):
    """Where the leaf balls of a crown sit: the lowest and the outer ones first, so the lit ones lap
    over them."""
    width, height = size
    random = np.random.default_rng(seed)
    angle, far = random.uniform(0, 2 * np.pi, count), np.sqrt(random.uniform(0, 1, count))
    x, y = width / 2 + np.cos(angle) * far * width * 0.36, height * 0.52 + np.sin(angle) * far * height * 0.32
    order = np.argsort(-y - 0.25 * x)

    return zip(x[order], y[order], random.uniform(0.13, 0.22, count) * min(width, height * 1.5))


def crown(size, colours, seed, count=16):
    """A tree's crown or a bush, clump by clump, each lit on its upper left."""
    width, height = size
    tones = np.full((height, width), np.nan)
    y, x = np.mgrid[0:height, 0:width] + 0.5
    random = np.random.default_rng(seed)
    ragged = random.uniform(-1.6, 1.6, (height, width))
    for middle, row, wide in clumps(size, count, seed):
        across, down = (x - middle) / wide, (y - row) / (wide * 0.8)
        far = np.hypot(across, down)
        lit = across * LIGHT[0] + down * LIGHT[1]
        high = 1.1 * (0.5 - row / height)
        inside = far * wide + ragged < wide
        tones = np.where(inside, 2.7 + lit * 2.4 + high + ragged * 0.55, tones)

    return paint(np.clip(tones, 0, len(colours) - 1), colours)


def fern(size, colours, seed, fronds=7):
    width, height = size
    random = np.random.default_rng(seed)
    tones = np.full((height, width), np.nan)
    for i, lean in enumerate(np.linspace(-1, 1, fronds)[random.permutation(fronds)]):
        long = height * random.uniform(0.75, 1.0) * (1 - 0.25 * abs(lean))
        for step in range(int(long * 1.4)):
            share = step / (long * 1.4)
            x = width / 2 + lean * width * 0.46 * share
            y = height - 1 - np.sin(share * np.pi * 0.72) * long
            tone = 1.4 + share * 3.4 - 0.8 * (lean > 0) + 0.5 * (i % 2)
            for side in (-1, 0, 1):
                row, column = round(y + abs(side) * (step % 2)), round(x + side)
                if 0 <= row < height and 0 <= column < width:
                    tones[row, column] = tone - (side > 0) * 1.2

    return paint(np.clip(tones, 0, len(colours) - 1), colours)


def deck(width, legs, colours, seed):
    """Plank ends on a beam, on round posts `legs` tall."""
    random = np.random.default_rng(seed)
    tones = np.full((13 + legs, width), np.nan)
    for i in range(4, width, 26):
        tones[7:, i:i + 5] = post(6 + legs, 5, seed + i, base=3)

    tones[7:13] = log(width, 6, seed, base=2.6)
    left = 0
    for wide in cut_up(width, (6, 10), random):
        face = np.array([6, 5, 4.4, 4, 3.3, 2.2])[:, None] + random.normal(0, 0.35)
        tones[:6, left:left + wide - 1] = face + random.normal(0, 0.25, (6, wide - 1))
        tones[1:6, left + wide - 1] = 0.4
        left += wide

    tones[6] = 0.3

    return paint(np.clip(tones, 0, len(colours) - 1), colours)


def water(size, colours, seed):
    """A bright line where it meets the air, broken glints under it, deeper and darker below."""
    width, height = size
    down = np.arange(height)[:, None] / height
    streaks = noise((width, 64), (22, 2.4), seed)[:height]
    tones = 3.2 - down * 2.6 + streaks * 1.3
    glint = (streaks > 0.3 + down * 0.45) & (np.arange(height)[:, None] % 3 == 1)
    tones = np.where(glint, len(colours) - 1.8 - down * 2, tones)
    tones[0] = len(colours) - 1.6

    return paint(np.clip(tones, 0, len(colours) - 1), colours)


def cloth(size, colours, seed):
    """A cloth on a line: folds, a hem, and its lower edge in the wind."""
    width, height = size
    across = np.arange(width)
    fold = np.sin(across * 0.9 + seed) * 1.0 + np.sin(across * 0.37 + seed) * 0.6
    foot = height - 3 + (np.sin(across * 0.5 + seed) * 2).round()
    tones = 2.9 + fold[None] - np.arange(height)[:, None] / height * 0.9
    tones[4::6] += 0.7
    tones[np.arange(height)[:, None] >= foot[None]] = np.nan

    return paint(np.clip(tones, 0, len(colours) - 1), colours)


def picture(values):
    return Image.fromarray(np.asarray(values, np.uint8))
