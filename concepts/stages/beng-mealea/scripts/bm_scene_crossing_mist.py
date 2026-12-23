"""The morning's mist on the far bank: long level banks of it, round on top and flat below, that step down
at their ends. What stands behind one is gone, what stands before it is dark on it."""
import numpy as np
from PIL import Image

from bm_kit_matter import noise
from bm_scene_crossing_parts import clear, picture

# the body of it, its lit back, its thin foot
TONES = np.array(((221, 232, 199), (238, 243, 214), (207, 224, 189)), float)


def bank(canvas, spot, seed, veil=0):
    """One: (middle, its foot's row, how long, how thick). A `veil` of so many rows of level wisps thins out
    over it, so what stands in the mist goes into it and is not cut off by it."""
    middle, foot, long, thick = spot
    size = (long + 8, thick * 2 + 6 + veil)
    x = (np.arange(size[0])[None] - size[0] / 2) / (long / 2)
    up = foot - (np.arange(size[1])[:, None] + foot - size[1] + 1)
    swell = noise(size, (max(9, long // 7), 40), seed)[0][None] * 0.34 + noise(size, (max(5, long // 16), 40), seed + 1)[0][None] * 0.16
    # its ends go down in steps, as anything level does in pixels
    crest = np.floor(thick * np.sqrt(np.clip(1 - x ** 2, 0, 1)) * (0.92 + swell) + 0.35)
    solid = (up >= 0) & (up < crest)
    tones = np.where(up >= crest - 1, 1, np.where((up == 0) & (np.abs(x) > 0.5), 2, 0))
    if veil:
        over = 1 - (up - crest + 1) / (veil + 1)
        wisps = noise(size, (11, 1.3), seed + 7) * 0.62 + 0.5
        solid |= (up >= crest) & (up < crest + veil) & (crest > 0) & (wisps < over)

    layer = clear(*canvas.size)
    layer.paste(picture(TONES[np.where(solid, tones, 0)], solid), (round(middle - size[0] / 2), foot - size[1] + 1))
    canvas.alpha_composite(layer)

    return canvas


def adrift(number):
    """One that goes with the wind, by itself: two banks in one, the shorter on the back of the longer, and what
    is under it seen through the rents in it."""
    long, thick, seed = ((168, 5, 61), (118, 4, 77))[number]
    out = bank(clear(long + 12, thick * 3), (long // 2 + 6, thick * 3 - 1, long, thick), seed)

    return torn(bank(out, (round(long * (0.62 - number * 0.3)), thick * 2, long // 3, thick), seed + 5), seed)


def drifting():
    """The strip they go along, before the temple and behind the shore's trees and the still mist these stand in: as
    wide as the shore, so there is never a third of them, and round again."""
    out = clear(784, 26)
    for number, (x, foot) in enumerate(((310, 25), (640, 22))):
        one = adrift(number)
        out.alpha_composite(one, (x, foot - one.height + 1))

    return sifted(out)


def sifted(image):
    """Its upper edge is seen through, every other pixel of two rows."""
    pixels = np.asarray(image).copy()
    y, x = np.mgrid[0:image.height, 0:image.width]
    up = np.cumsum(pixels[..., 3] > 0, 0)
    pixels[(up > 0) & (up < 3) & ((x + y) % 2 > 0)] = 0

    return Image.fromarray(pixels)


def torn(image, seed):
    """Long level rents, most of them along its foot and toward its ends, so no line of it is ruled."""
    pixels, random = np.asarray(image).copy(), np.random.default_rng(seed)
    tall, wide = pixels.shape[:2]
    for row in range(tall):
        x = int(random.integers(0, 14))
        while x < wide:
            out_there = abs(x / wide - 0.5) * 2
            long = int(random.integers(3, 8) + 9 * out_there)
            if random.uniform() < (0.75 if row == tall - 1 else 0.5 if row == tall - 2 else 0.14) + out_there * 0.3:
                pixels[row, x:x + long] = 0

            x += long + int(random.integers(4, 15))

    return Image.fromarray(pixels)


def misted(canvas, spots, seed=40, veil=0):
    for i, spot in enumerate(spots):
        bank(canvas, spot, seed + i * 3, veil)

    return canvas


# behind the shore's trees, before the temples: lower and longer where the great tower stands
FAR_BANKS = ((96, 119, 150, 5), (172, 123, 190, 7), (262, 121, 130, 6), (238, 115, 74, 3), (410, 122, 150, 6), (470, 117, 120, 4), (452, 124, 210, 6),
          (548, 122, 120, 5), (650, 118, 150, 5), (724, 122, 130, 6))
# on the water where the bank goes in, and the thickest of it in the inlet
NEAR_BANKS = ((52, 146, 40, 3), (184, 146, 46, 3), (272, 146, 62, 3), (400, 136, 58, 3), (384, 144, 30, 2), (512, 147, 46, 3), (684, 146, 60, 4))
