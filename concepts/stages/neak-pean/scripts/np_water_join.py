"""Painted lengths of water put end to end. Two lengths meet along the way across them on which they are
most alike, so no joint is a level line; the last meets the first in the same way, and it runs for ever.
"""
import numpy as np
from PIL import Image

MIRROR = Image.FLIP_LEFT_RIGHT


def turned(picture):
    return picture.transpose(MIRROR)


def placed(picture, size, at):
    cell = Image.new('RGBA', size)
    left, top = at
    seen = picture.crop((max(0, -left), max(0, -top), picture.width, picture.height))
    cell.alpha_composite(seen, (max(0, left), max(0, top)))

    return cell


def seam(cost):
    """The cheapest way down through `cost`, one column to a row, a step aside at most."""
    total = cost.astype(float).copy()
    for row in range(1, len(total)):
        before = np.pad(total[row - 1], 1, constant_values=np.inf)
        total[row] += np.min([before[:-2], before[1:-1], before[2:]], 0)

    way = [int(np.argmin(total[-1]))]
    for row in range(len(total) - 2, -1, -1):
        near = np.arange(max(0, way[-1] - 1), min(total.shape[1], way[-1] + 2))
        way.append(int(near[np.argmin(total[row][near])]))

    return way[::-1]


def seen(pixels):
    """The colours, with nothing where the picture is clear."""
    return pixels[..., :3].astype(float) * (pixels[..., 3:] > 0)


def met(upper, lower):
    """`upper`'s last rows gone over into `lower`'s first, both of one size."""
    way = seam(np.abs(seen(upper) - seen(lower)).sum(-1).T)
    rows = np.arange(len(upper))[:, None]

    return np.where((rows < np.array(way)[None])[..., None], upper, lower)


def endless(lengths, overlap=12):
    """The lengths one under the other and the last over the first again: scrolled, it never ends."""
    pictures = [np.asarray(length) for length in lengths]
    out = []
    for i, picture in enumerate(pictures):
        after = pictures[(i + 1) % len(pictures)]
        out += [picture[overlap:-overlap], met(picture[-overlap:], after[:overlap])]

    return Image.fromarray(np.concatenate(out))


def run_down(body, size, rows):
    """`size` of an endless body as it has run on `rows` down."""
    out = Image.new('RGBA', size)
    for top in range(rows % body.height - body.height, size[1], body.height):
        out.alpha_composite(body.crop((0, max(0, -top), body.width, min(body.height, size[1] - top))), (0, max(0, top)))

    return out
