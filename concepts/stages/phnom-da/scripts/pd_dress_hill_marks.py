"""Marks for bare faces, drawn in each zone's own tile colours: cracks, moss, vines and dripstone. All
hang from their top row or sit in the wall."""
import numpy as np
from PIL import Image

from pd_dress_hill_tone import MOSS, RAMPS


def blank(width, height):
    return np.zeros((height, width, 4), np.uint8)


def crack(zone, height, seed):
    """A split that wanders down the wall, its right lip catching the light."""
    rng = np.random.default_rng(seed)
    ramp = RAMPS[zone]
    pixels = blank(17, height)
    x = 8
    for y in range(height):
        x = int(np.clip(x + rng.choice([-1, 0, 0, 0, 1]), 3, 13))
        thick = 2 if height * 0.15 < y < height * 0.6 and rng.random() < 0.55 else 1
        pixels[y, x : x + thick] = (*ramp[0], 255)
        if rng.random() < 0.6 and 1 < y < height - 3:
            pixels[y, x + thick] = (*ramp[6], 210)

    for start in rng.integers(height // 5, height * 3 // 4, 2):
        row = np.nonzero(pixels[start, :, 3] == 255)[0]
        x, way = int(row[0]), int(rng.choice([-1, 1]))
        for step in range(1, int(rng.integers(4, 7))):
            column = x + way * step
            if 0 <= column < 17 and start + step // 2 < height:
                pixels[start + step // 2, column] = (*ramp[0], 255)

    return cropped(pixels)


def cropped(pixels):
    picture = Image.fromarray(pixels)

    return picture.crop(picture.getchannel('A').getbbox())


def moss(width, height, seed, bright=0):
    """A cushion that hangs over an edge: level on top, ragged and dark below, thin at its ends."""
    rng = np.random.default_rng(seed)
    pixels = blank(width, height)
    walk = np.convolve(rng.random(width + 6), np.ones(4) / 4, 'valid')[:width]
    ends = np.minimum(1, (np.minimum(np.arange(width), np.arange(width)[::-1]) + 0.5) / (width / 4))
    tall = np.round((0.25 + (walk - walk.min()) / np.ptp(walk)) / 1.25 * height * ends).astype(int)
    for x in range(width):
        for y in range(tall[x]):
            share = y / max(tall[x] - 1, 1)
            shade = 4 - share * 3 + rng.normal(0, 0.45) + bright
            pixels[y, x] = (*MOSS[int(np.clip(round(shade), 1 if y else 2, 4))], 255)
        if tall[x] > 1:
            pixels[tall[x] - 1, x] = (*MOSS[0 if tall[x] > 2 else 1], 255)

    return cropped(pixels)


LEAF = [(0, 0, 4), (1, 0, 3), (0, 1, 3), (1, 1, 2), (1, 2, 1)]


def creeper(width, height, seed):
    """Strands of leaves over an edge, as over every terrace of the picture to reach: thick where
    they come over it, each strand ending at a length of its own."""
    rng = np.random.default_rng(seed)
    pixels = blank(width + 4, height)
    roots = np.arange(1, width, 4)
    for i, root in enumerate(roots):
        middle = 1 - abs(i - (len(roots) - 1) / 2) / max(len(roots) / 2, 1)
        length = int(height * (0.35 + 0.65 * middle) * rng.uniform(0.6, 1))
        x = int(root)
        for y in range(0, length, 2):
            x = int(np.clip(x + rng.choice([-1, 0, 1]), 1, width))
            shade = -1 if y > length * 0.6 and rng.random() < 0.5 else 0
            flip = rng.random() < 0.5
            for across, down, tone in LEAF:
                column, row = x + (1 - across if flip else across), y + down
                if row < height:
                    pixels[row, column] = (*MOSS[max(tone + shade, 0)], 255)

    top = np.asarray(moss(width, 5, seed + 9, 1))
    where = top[..., 3] > 0
    left = (pixels.shape[1] - top.shape[1]) // 2
    pixels[: top.shape[0], left : left + top.shape[1]][where] = top[where]

    return cropped(pixels)


def column(width, height, seed):
    """Dripstone that has grown from floor to roof: narrow at its waist, streaked, lit on its left."""
    rng = np.random.default_rng(seed)
    ramp = RAMPS['cave']
    pixels = blank(width + 2, height)
    grain = rng.normal(0, 1, (height // 5 + 2, width + 4))
    for y in range(height):
        away = abs(2 * y / (height - 1) - 1)
        half = width / 2 * (0.7 + 0.3 * away**2.2) - (0.5 if rng.random() < 0.12 else 0)
        left, right = int(round(width / 2 + 0.5 - half)), int(round(width / 2 + 0.5 + half))
        for x in range(left, right + 1):
            across = (x - left) / max(right - left, 1)
            shade = 5.6 - across * 4.8 + grain[(y + x * 3 % 7) // 5, x] - (1.4 if y < 3 else 0)
            pixels[y, x] = (*ramp[int(np.clip(round(shade), 0, 7))], 255)
        pixels[y, right] = (*ramp[0], 255)

    return cropped(pixels)
