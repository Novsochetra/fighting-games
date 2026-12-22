"""The sky over the Drowned Fields: the painted one without its stray strokes, and torn low cloud that
drifts before it."""
import numpy as np
from PIL import Image

from pd_art import home, labelled
from pd_fx_air import smoothed
from pd_fx_tools import veil, wavy

# left of this column the sky's pale break has bright strokes of its own
CLEAR_OF_THE_BREAK = 150


def scud(width=720, height=112):
    """Torn low cloud before the still sky: flat dark feet, ragged heads, more air than cloud; it tiles
    sideways."""
    shape = (height, width)
    down = (np.arange(height) / (height - 1))[:, None]
    rags = 0.66 * wavy(shape, 96, 17, 531) + 0.36 * wavy(shape, 38, 9, 532) + 0.2 * wavy(shape, 13, 4.5, 533)
    lie = np.interp(down, [0, 0.3, 0.55, 0.8, 1], [-0.1, -0.02, -0.06, -0.34, -0.95])
    full = np.zeros((216, width))
    full[:height] = smoothed(np.clip((lie + rags) * 1.2, 0, 1))

    return veil(full, (78, 92, 102), levels=6, peak=0.55, stretch=2)


def still_sky(reach=(8, 3), brighter=8, largest=46):
    """The painted sky without the painting's own stray strokes: short pale dashes that lie on the cloud
    and never move. Each is filled with the cloud round it."""
    pixels = np.array(Image.open(home('sky-fields.png')).convert('RGBA'))
    across, down = reach
    light = pixels[..., :3].mean(-1)
    padded = np.pad(light, ((down, down), (across, across)), 'edge')
    windows = np.lib.stride_tricks.sliding_window_view(padded, (2 * down + 1, 2 * across + 1))
    labels, count = labelled((light - np.median(windows, axis=(2, 3)) > brighter) & (np.arange(light.shape[0])[:, None] < 122))
    for label in range(1, count + 1):
        rows, columns = np.nonzero(labels == label)
        long, tall = np.ptp(columns) + 1, np.ptp(rows) + 1
        if len(rows) > largest or long < tall * 2 or long < 6 or columns.min() < CLEAR_OF_THE_BREAK:
            continue
        for row, column in zip(rows, columns):
            pixels[row, column] = pixels[row, columns.min() - 2]

    return Image.fromarray(strawed(pixels))


STRAW = np.array((236, 216, 158), float)


def strawed(pixels, low=74, tall=46, reach=300, most=0.42):
    """The storm comes from the left, and under it the last of the day: the pale break in the cloud goes
    to straw where it lies low, most at the left, only in its light and by the cloud's own steps."""
    height, width = pixels.shape[:2]
    rows, x = np.arange(height)[:, None], np.arange(width)[None]
    light = np.clip((pixels[..., :3].mean(-1) - 128) / 70, 0, 1)
    near = np.clip(1 - np.abs(rows - low) / tall, 0, 1) ** 0.7 * np.clip(1 - x / reach, 0, 1) ** 0.8
    share = (np.round(light * near * 7) / 7 * most)[..., None]
    rgb = pixels[..., :3].astype(float)
    warm = STRAW * (rgb.mean(-1, keepdims=True) / STRAW.mean())
    pixels[..., :3] = np.clip(rgb + (warm - rgb) * share, 0, 255).round().astype(np.uint8)

    return pixels


def flood_pieces():
    return {'fields-scud': scud(), 'fields-sky': still_sky()}
