"""The carved wall's registers: the paintings of the relief laid onto one short run of stone tones, their
painted shade evened out, and made small enough that three registers stand over one another.
"""
import numpy as np
from PIL import Image

from bc_fit import shrunk
from bc_layers_temple_read import read

LIGHT = np.array([0.3, 0.59, 0.11])
# share of the darkest pixels in each tone: joint, shade, ground, form, lit edge
STEPS = (0.13, 0.36, 0.64, 0.87)
WINDOW = 23


def blurred(values, window):
    """A box blur, its edges repeated."""
    for axis in (0, 1):
        pad = [(window, window) if side == axis else (0, 0) for side in (0, 1)]
        total = np.cumsum(np.pad(values, pad, mode='edge'), axis=axis)
        size = values.shape[axis]
        high = np.take(total, np.arange(size) + 2 * window, axis=axis)
        low = np.take(total, np.arange(size), axis=axis)
        values = (high - low) / (2 * window)

    return values


def toned(picture, steps=STEPS):
    """0 (joint) to 4 (lit edge) for every pixel, whatever shade the painting laid over it."""
    light = np.asarray(picture)[..., :3].astype(float) @ LIGHT
    even = light - blurred(light, WINDOW)
    spread = np.sqrt(blurred(even ** 2, WINDOW)) + 6
    # a joint is dark by itself, not only beside what is round it
    even = even / spread - 0.5 * (light < 30)

    return np.digitize(even, np.quantile(even, steps))


def grey(tones):
    values = np.zeros((*tones.shape, 4), np.uint8)
    values[..., :3] = (tones * 40 + 30)[..., None]
    values[..., 3] = 255

    return Image.fromarray(values, 'RGBA')


def carving(name, rows, scale, columns=None):
    """The tones of one register of a painting, `scale` of its own size."""
    picture = read(name)
    left, right = columns or (0, picture.width)
    register = grey(toned(picture)[rows[0]:rows[1], left:right])
    if scale < 1:
        register = shrunk(register, width=round(register.width * scale))

    return (np.asarray(register)[..., 0].astype(int) - 30) // 40
