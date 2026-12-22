"""What grows in the Cave where the day comes in, and nowhere else: moss laid over the rock at the three
openings, thick at the lip, let down in threads with a leaf here and there."""
import numpy as np

from pd_hill_kit import picture_of
from pd_kit_matter import noise, ramp

MOSS = ramp('#2a2f20', '#3b4326', '#525d2e', '#707b3b', '#929b50')
# each patch: how wide and tall, how far its longest thread hangs
PATCHES = [(38, 14, 14), (26, 13, 20), (46, 14, 12)]


def green(kind, stir=0):
    """A few cushions that run into each other, thin at their edges so the stone shows between them. With `stir`
    the ends of what hangs from them have gone a pixel over in the draught."""
    wide, tall, long = PATCHES[kind]
    random = np.random.default_rng(481 + kind)
    pixels = np.zeros((tall + long + 4, wide, 4))
    y, x = np.mgrid[0:tall, 0:wide]
    near = 1 - np.hypot((x + 0.5) / wide * 2 - 1, ((y + 0.5) / tall * 2 - 1) * 0.92)
    lump = noise((64, 32), (6, 5), 483 + kind)[:tall, :wide]
    grain = noise((64, 32), (2.4, 2.2), 485 + kind)[:tall, :wide]
    solid = near + lump * 0.4 + grain * 0.5 > 0.34
    above = np.roll(solid, 1, 0)
    above[0] = False
    tones = 1.5 + lump * 0.9 + grain * 1.5 + (solid & ~above) * 1.2 - (y / tall) * 0.8
    pixels[:tall][solid, :3] = MOSS[np.clip(tones, 0, 4).round().astype(int)][solid]
    pixels[:tall][solid, 3] = 255
    for column in range(1, wide - 1):
        rows = np.flatnonzero(solid[:, column])
        if len(rows) and random.random() < 0.26:
            thread(pixels, (column, rows[-1] + 1), int(long * random.uniform(0.2, 1.0)), random)
    if stir:
        low = int(tall * 0.75) + 2
        pixels[low:] = np.roll(pixels[low:], stir, axis=1)

    return picture_of(pixels)


def thread(pixels, start, long, random):
    x, top = float(start[0]), start[1]
    for step in range(long):
        x = np.clip(x + random.uniform(-0.4, 0.4), 1, pixels.shape[1] - 2)
        pixels[top + step, int(x)] = (*MOSS[1 + (step % 4 == 1)], 255)
        if step % 4 == 2 and step < long - 1:
            pixels[top + step, int(x) + random.choice((-1, 1))] = (*MOSS[2], 255)
