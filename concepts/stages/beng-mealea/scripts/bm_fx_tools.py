"""What every light and every breath of air of Beng Mealea is made with.

Light is added onto the picture by the game, so a light here is a cover (0 to 1) turned into a few
steps of one ramp, each step dithered into the next: deep and saturated at its rim, pale at its
heart. Smoke, dust and mist are laid on as they are and only thin out, dithered too.
"""
import numpy as np
from PIL import Image

from bm_glow import threshold
from bm_kit_matter import noise

STEPS = 8


def on_grid(width, height):
    """Each pixel's column and row, counted from the picture's middle."""
    y, x = np.mgrid[0:height, 0:width]

    return x - (width - 1) / 2, y - (height - 1) / 2


def sampled(ramp, share):
    """The ramp's colour at `share` (0 to 1) of its way, between two of its steps."""
    at = np.clip(share, 0, 1) * (len(ramp) - 1)
    low = np.floor(at).astype(int)
    high = np.minimum(low + 1, len(ramp) - 1)

    return ramp[low] + (ramp[high] - ramp[low]) * (at - low)[..., None]


def glow_steps(ramp, peak, steps=STEPS):
    """What each step of a light adds: its hue climbs the ramp while its strength climbs to `peak`."""
    share = np.arange(1, steps + 1) / steps
    colours = sampled(ramp, 0.12 + share * 0.88)
    colours *= 255 / colours.max(axis=1, keepdims=True)

    return np.vstack([[0, 0, 0], colours * (share * peak)[:, None]]).round()


def lit_by(cover, colours, seam=1):
    """A cover as light on black in just these colours, the first of them nothing at all. One step is
    dithered into the next over the whole of its width, or, with a larger `seam`, near its rim only."""
    at = np.clip(cover, 0, 1) * (len(colours) - 1)
    part = np.clip((at % 1 - 0.5) * seam + 0.5, 0, 1)
    step = (np.floor(at) + (threshold(*cover.shape) < part)).astype(int)
    colours = np.asarray(colours)[np.minimum(step, len(colours) - 1)]

    return Image.fromarray(np.dstack([colours, np.where(step > 0, 255, 0)]).astype(np.uint8))


def lit(cover, ramp, peak=0.8, steps=STEPS, seam=1):
    return lit_by(cover, glow_steps(ramp, peak, steps), seam)


def round_cover(width, height, core=0.3, share=0.45, power=1.5):
    """A round light: a wide soft skirt with a tight heart in it, nothing left at the picture's edge."""
    x, y = on_grid(width, height)
    far = np.hypot(x / (width / 2), y / (height / 2))
    skirt = np.clip(1 - far, 0, 1) ** power

    return skirt * (1 - share) + share * np.exp(-((far / core) ** 2)) * (far < 1)


def dithered_out(image, cover):
    """The picture where `cover` (0 to 1) holds, dithered away where it thins: whole pixels only."""
    pixels = np.asarray(image.convert('RGBA')).copy()
    pixels[(threshold(*cover.shape) >= cover) | (pixels[..., 3] == 0)] = 0

    return Image.fromarray(pixels)


def painted(tones, ramp):
    """Tones onto a ramp; NaN stays clear."""
    solid = ~np.isnan(tones)
    step = np.clip(np.nan_to_num(tones).round().astype(int), 0, len(ramp) - 1)
    out = np.zeros((*tones.shape, 4), np.uint8)
    out[solid, :3] = ramp[step[solid]]
    out[solid, 3] = 255

    return Image.fromarray(out)


def dots(width, height, spots):
    """A clear picture with single pixels set: (x, y, colour)."""
    out = np.zeros((height, width, 4), np.uint8)
    for x, y, colour in spots:
        if 0 <= round(x) < width and 0 <= round(y) < height:
            out[round(y), round(x)] = (*np.asarray(colour).astype(int)[:3], 255)

    return Image.fromarray(out)


def rough(width, height, lattice, seed):
    """Noise from -1 to 1 whose two sides meet, any size of patch."""
    return noise((width, height), lattice, seed)


def faded(length, start, end):
    """0 to 1 to 0 along a length: up over its first `start`, down over its last `end` (shares)."""
    along = (np.arange(length) + 0.5) / length
    up = np.clip(along / max(start, 1e-6), 0, 1)
    down = np.clip((1 - along) / max(end, 1e-6), 0, 1)
    ease = lambda part: part * part * (3 - 2 * part)

    return ease(up) * ease(down)


def loop_of(count, draw):
    """`count` frames of one loop: `draw(phase)` with the phase from 0 to a full turn."""
    return [draw(2 * np.pi * frame / count) for frame in range(count)]


def numbered(name, frames):
    return {f'{name}-{index}': frame for index, frame in enumerate(frames)}
