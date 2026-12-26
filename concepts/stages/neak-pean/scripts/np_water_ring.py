"""Painted water made as long as a strip needs, joined to itself sideways, and brought to a zone's tone."""
import numpy as np
from PIL import Image

# how many columns two lengths share where they are joined
OVER = 28
WEIGHTS = np.array([0.3, 0.59, 0.11])


def light_of(rows):
    return rows @ WEIGHTS


def _cuts(left, right):
    """Where each row goes over from the one to the other: where they are most alike, near the row above's."""
    apart = np.abs(left - right).sum(2) + 0.6 * np.roll(np.abs(left - right).sum(2), -1, 1)

    return 2 + apart[:, 2:-3].argmin(1)


def joined(first, second):
    out = np.concatenate([first, second[:, OVER:]], axis=1)
    start = first.shape[1] - OVER
    for i, cut in enumerate(_cuts(first[:, -OVER:], second[:, :OVER])):
        out[i, start + cut : first.shape[1]] = second[i, cut:OVER]

    return out


def ring(rows, width):
    """The rows as a strip of `width` columns whose last meets its first."""
    long = rows
    while long.shape[1] < width + OVER:
        long = joined(long, rows[:, ::-1] if long.shape[1] == rows.shape[1] else rows)

    out = long[:, :width].copy()
    for i, cut in enumerate(_cuts(long[:, width : width + OVER], long[:, :OVER])):
        out[i, :cut] = long[i, width : width + cut]

    return out


def evened(means, by=4):
    """Row after row of a painting without the jumps from one row to the next."""
    pad = np.pad(means, ((by, by), (0, 0)), mode='edge')

    return np.stack([pad[i : i + 2 * by + 1].mean(0) for i in range(len(means))])


def toned(rows, tones, colour=0.35):
    """Every row's middle tone taken over to its zone's; the painter's light and dark lie on it as they
    were, in proportion, with `colour` of their own hue."""
    places, colours = zip(*tones)
    aims = np.stack([np.interp(range(len(rows)), places, channel) for channel in zip(*colours)], axis=1)
    middle = evened(rows.mean(1))
    away = rows - middle[:, None]
    grey = light_of(away)[..., None]
    gain = (light_of(aims) / light_of(middle))[:, None, None]

    return aims[:, None] + (grey * (1 - colour) + away * colour) * gain


def hushed(picture, multiply=(0.86, 0.92, 0.86), roof=172, over=0.4, colour=0.8):
    """Falling and broken water in the dark water's own light: one multiply for the whole piece, and what is
    still lighter than `roof` keeps only `over` of the rest, so that it foams and does not glare."""
    pixels = np.asarray(picture.convert('RGBA')).astype(float)
    grey = light_of(pixels[..., :3])[..., None]
    rows = (grey + (pixels[..., :3] - grey) * colour) * np.array(multiply)
    light = np.maximum(light_of(rows)[..., None], 1e-6)
    rows *= np.where(light > roof, (roof + (light - roof) * over) / light, 1)
    pixels[..., :3] = np.clip(rows, 0, 255) * (pixels[..., 3:] > 0)

    return Image.fromarray(pixels.round().astype(np.uint8))
