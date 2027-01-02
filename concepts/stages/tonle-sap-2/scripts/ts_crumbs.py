"""Takes off a finished piece what hangs loose in the air."""
import numpy as np
from PIL import Image

# a twig painted thin can lose its tip once small: what hangs loose and is smaller than this many pixels goes
CRUMB = 12


def joined(seen, start):
    """every painted pixel that hangs together with this one; they leave `seen`"""
    seen.remove(start)
    part, edge = [start], [start]
    while edge:
        x, y = edge.pop()
        near = {(x + i, y + j) for i in (-1, 0, 1) for j in (-1, 0, 1)} & seen
        seen -= near
        part += near
        edge += near

    return part


def without_crumbs(picture):
    pixels = np.asarray(picture).copy()
    seen = {(int(x), int(y)) for y, x in np.argwhere(pixels[..., 3] > 0)}
    while seen:
        part = joined(seen, next(iter(seen)))
        if len(part) < CRUMB:
            for x, y in part:
                pixels[y, x] = 0

    return Image.fromarray(pixels)
