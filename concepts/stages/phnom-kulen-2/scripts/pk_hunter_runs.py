"""The Prism Hunter's beams as strips that run on without end: where the painting's two ends do not meet, the strip is cut
at the two columns that fit each other best.
"""
import numpy as np
from PIL import Image

PERIODS = range(300, 377, 4)
FITS = 4


def _misfit(pixels, period):
    """how badly each column fits the one a period further on"""
    solid = pixels[..., 3:] > 0
    shown = np.where(solid, pixels[..., :3], 255).astype(int)
    off = np.abs(shown[:, period:] - shown[:, :-period]).sum((0, 2)) + 400 * (solid[:, period:] != solid[:, :-period]).sum((0, 2))

    return np.convolve(off, np.ones(FITS), 'valid')


def endless(strips):
    """all of them to one length"""
    pixels = [np.asarray(one) for one in strips]
    period = min(PERIODS, key=lambda long: sum(_misfit(one, long).min() for one in pixels))
    starts = [int(_misfit(one, period).argmin()) for one in pixels]

    return [one.crop((start, 0, start + period, one.height)) for one, start in zip(strips, starts)]


def side_by_side(strips):
    width, height = strips[0].size
    sheet = Image.new('RGBA', (width * len(strips), height))
    for i, one in enumerate(strips):
        sheet.paste(one, (i * width, 0))

    return sheet
