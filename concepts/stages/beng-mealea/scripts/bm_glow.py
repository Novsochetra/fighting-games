"""Light drawn additive over the game: each glow one colour whose cover steps down over a few
dithered levels, so no hard rim, no smooth blur and no box shows. Black adds nothing and is clear."""
import numpy as np
from PIL import Image

from bm_pieces import trimmed
from bm_source import painting

BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16 + 1 / 32
LEVELS = 6


def threshold(height, width):
    return np.tile(BAYER, (height // 4 + 1, width // 4 + 1))[:height, :width]


def dithered(cover, levels=LEVELS):
    level = np.floor(cover * levels)

    return ((level + (threshold(*cover.shape) < cover * levels - level)) / levels).clip(0, 1)


def light(cover, colour, peak):
    cover = dithered(cover) * peak
    rgb = np.asarray(colour, float)[None, None] * cover[..., None]

    return Image.fromarray(np.dstack([rgb, np.where(cover > 0, 255, 0)]).round().astype(np.uint8))


def rounded(width, height, power=1.3):
    """How much light reaches each pixel of a round pool, 1 in its middle."""
    y, x = np.mgrid[0:height, 0:width]
    far = np.hypot((x - (width - 1) / 2) / (width / 2), (y - (height - 1) / 2) / (height / 2))

    return np.clip(1 - far, 0, 1) ** power


def halo(size, colour, peak=0.85, power=1.6):
    return light(rounded(size, size, power), colour, peak)


def pool(width, height, colour, peak=0.7, power=1.3):
    """The light a lamp lays on the floor or the wall behind it."""
    return light(rounded(width, height, power), colour, peak)


def relit(image, ramps, lit):
    """A drawn wall in lamp light: every step of its `ramps` goes to the same step of `lit`. Amber only
    added to blue stone comes out grey or mauve, so what stands by a lamp is painted warm."""
    pixels = np.asarray(image.convert('RGBA'))
    out = pixels.copy()
    for step, colour in ((step, colour) for ramp in ramps for step, colour in enumerate(ramp)):
        out[(pixels[..., :3] == colour).all(-1), :3] = lit[min(step, len(lit) - 1)]

    return Image.fromarray(out)


def dissolved(under, over, cover):
    """`over` where the light (`cover`, 0 to 1) falls, dithered out into `under`."""
    near = threshold(*cover.shape) < cover

    return Image.fromarray(np.where(near[..., None], np.asarray(over.convert('RGBA')), np.asarray(under.convert('RGBA'))))


def shaft(width, height, colour, lean=0.35, peak=0.55):
    """Day through a gap at the upper left: it leans right as it falls, and is widest at its foot."""
    y, x = np.mgrid[0:height, 0:width]
    down = y / (height - 1)
    middle = width * 0.25 + lean * y
    half = width * (0.14 + 0.18 * down)
    across = np.clip(1 - np.abs(x - middle) / half, 0, 1)

    return light(across ** 0.9 * (1 - 0.55 * down), colour, peak)


def dithered_alpha(image, levels=(0, 90, 150, 210)):
    """Soft cover (smoke, a contact shadow) in a few levels instead of a blur."""
    pixels = np.asarray(image.convert('RGBA')).copy()
    cover, steps = pixels[..., 3] / 255, np.array(levels) / 255
    place = np.clip(np.searchsorted(steps, cover, side='right') - 1, 0, len(steps) - 1)
    low, high = steps[place], steps[np.minimum(place + 1, len(steps) - 1)]
    between = np.where(high > low, (cover - low) / np.maximum(high - low, 1e-6), 0)
    pixels[..., 3] = (np.where(threshold(*cover.shape) < between, high, low) * 255).round()

    return Image.fromarray(pixels)


def shadowed(image, colour, depth=4, alpha=150):
    """The picture `depth` rows taller, a flat dark ellipse under its foot, so it stands and never
    floats."""
    out = np.zeros((image.height + depth, image.width, 4), np.uint8)
    y, x = np.mgrid[0:out.shape[0], 0:out.shape[1]]
    far = np.hypot((x + 0.5 - image.width / 2) / (image.width / 2), (y + 0.5 - image.height) / depth)
    out[..., :3] = np.asarray(colour)[:3]
    out[..., 3] = np.clip(1.4 - far * 1.2, 0, 1) * (far < 1) * alpha
    under = dithered_alpha(Image.fromarray(out))
    under.alpha_composite(image.convert('RGBA'))

    return under


def black_fx(name, box=None, scale=1.0, gain=1.0, floor=10):
    """A soft light painted on flat black (mist, a shaft, dapple). Flames and sparks are hard: snap
    those with `snapped(name, keyed=False)`."""
    image = painting(name).crop(box) if box else painting(name)
    size = (max(1, round(image.width * scale)), max(1, round(image.height * scale)))
    pixels = np.asarray(image.resize(size, Image.Resampling.LANCZOS)).astype(float) * gain
    alpha = np.where(pixels.max(axis=2) > floor, 255, 0)
    out = np.dstack([np.clip(pixels, 0, 255), alpha]).round().astype(np.uint8)
    out[alpha == 0] = 0

    return trimmed(Image.fromarray(out))
