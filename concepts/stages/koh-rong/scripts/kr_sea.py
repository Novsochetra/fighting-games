"""The sea under the decks, as the scene's `seaStrip` draws it (handoff.md): opaque strips with the
waterline on row 0 that tile sideways, from `kr-water-dusk` and `kr-water-night` (their wavelet
bands, scaled as the plates are), and a thin crest band. The glow is never in them.
"""
import numpy as np
from PIL import Image

from kr_cut import WIDE, array, fold, painting, picture, scaled

WIDTH = 456
OVERLAP = 48
# the painting rows of each sea's wavelet band, from just under its far edge down
BANDS = {'sea-dusk': ('kr-water-dusk', 60, 330), 'sea-night': ('kr-water-night', 40, 330)}
SURFACE = {'sea-dusk': (250, 226, 180), 'sea-night': (176, 222, 226)}


def seamless(image):
    # the last OVERLAP columns blended into the first, so the strip tiles without a step
    values = array(image)
    head, tail = values[:, :OVERLAP], values[:, WIDTH:WIDTH + OVERLAP]
    ramp = np.linspace(0, 1, OVERLAP)[None, :, None]
    values[:, :OVERLAP] = tail * (1 - ramp) + head * ramp

    return picture(values[:, :WIDTH])


def surfaced(image, colour, seed=3):
    # the waterline: a broken bright line on row 0 and a softer one under it
    rng = np.random.default_rng(seed)
    values = array(image)
    run = 0
    for x in range(values.shape[1]):
        run = run - 1 if run > 0 else (int(rng.integers(3, 12)) if rng.random() < 0.5 else -int(rng.integers(2, 6)))
        if run > 0:
            values[0, x, :3] = values[0, x, :3] * 0.3 + np.array(colour) * 0.7
            values[1, x, :3] = values[1, x, :3] * 0.7 + np.array(colour) * 0.3

    return picture(values)


def foamed(image, seed=5):
    # the dusk sea meets the strand in a lip of foam: scalloped white over its first rows
    rng = np.random.default_rng(seed)
    values = array(image)
    x = 0
    while x < values.shape[1]:
        width, depth = int(rng.integers(6, 14)), int(rng.integers(2, 4))
        for i in range(width):
            if x + i < values.shape[1]:
                reach = depth if 1 < i < width - 2 else depth - 1
                values[:reach, x + i, :3] = (246, 238, 222) if i % 5 else (255, 250, 240)
        x += width

    return picture(values)


def deepened(image, colour=(30, 92, 110), share=0.4):
    # the painting's pale shallows taken toward a deep dusk teal under the foam, so the sea at the
    # strand's toe reads as water and not a pale box (round 4)
    values = array(image)
    values[3:, :, :3] = values[3:, :, :3] * (1 - share) + np.array(colour) * share

    return picture(values)


def strip(name):
    source, top, bottom = BANDS[name]
    image = painting(source).convert('RGBA')
    band = scaled(image.crop((0, top, image.width, bottom)), WIDE)
    band = seamless(band.crop((0, 0, WIDTH + OVERLAP, band.height)))

    band = foamed(deepened(band)) if name == 'sea-dusk' else band

    return fold(surfaced(band, SURFACE[name]), 32)


def crest():
    # a thin foam band laid over the waterline in front of piles and hulls
    values = array(strip('sea-night'))[:6]
    bright = values[..., :3].mean(axis=2)
    values[..., 3] = np.clip((bright - 60) * 3, 0, 255)

    return fold(picture(values), 16)


def seas():
    return {'sea-dusk': strip('sea-dusk'), 'sea-night': strip('sea-night'), 'sea-front': crest()}
