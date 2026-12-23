"""Pictures made smaller, wider or whole without ever blending two pixels."""
from collections import Counter

import numpy as np
from PIL import Image

from bm_pieces import LINE, WEIGHTS

CLEAR = (0, 0, 0, 0)


def kept_lines(size, wanted):
    # a texture gives up or repeats lines of its plain middle, and is never scaled
    if wanted <= size:
        return [*range((wanted + 1) // 2), *range(size - wanted // 2, size)]

    middle = size // 2

    return [*range(middle), *(middle + i % (size - middle) for i in range(wanted - size)), *range(middle, size)]


def fitted(image, width, height):
    """A texture (a plank, a shaft, never an object) by dropping or repeating its middle lines."""
    pixels = np.asarray(image.convert('RGBA'))

    return Image.fromarray(pixels[np.ix_(kept_lines(image.height, height), kept_lines(image.width, width))])


def shares(size, wanted):
    edges = np.linspace(0, size, wanted + 1)
    at = np.arange(size)

    return np.array([np.clip(np.minimum(at + 1, high) - np.maximum(at, low), 0, 1) for low, high in zip(edges, edges[1:])])


def shrunk(image, width=None, height=None):
    """Any smaller size: a pixel takes the colour most of its share holds, a dark line first. Fold the
    picture before it (`onto`), or no colour holds a share."""
    scale = width / image.width if width else height / image.height
    if scale > 1:
        raise ValueError('this would enlarge the art: use it at its own size, or twice it')

    pixels = np.asarray(image.convert('RGBA'))
    across = shares(image.width, max(1, round(image.width * scale)))
    down = shares(image.height, max(1, round(image.height * scale)))
    kinds, inverse = np.unique(pixels.reshape(-1, 4), axis=0, return_inverse=True)
    inverse = inverse.reshape(pixels.shape[:2])
    held = np.stack([down @ (inverse == kind) @ across.T for kind in range(len(kinds))])

    clear = kinds[:, 3] == 0
    dark = ~clear & (kinds[:, :3] @ WEIGHTS < LINE)
    paint = held[~clear].sum(axis=0)
    lined = held[dark].sum(axis=0) >= 0.45 * paint
    allowed = np.where(lined[None], dark[:, None, None], ~clear[:, None, None])
    out = kinds[np.where(allowed, held, -1).argmax(axis=0)]
    out[paint < 0.5 * held.sum(axis=0)] = 0

    return Image.fromarray(out.astype(np.uint8))


def block_colour(block):
    solid = [colour for colour in block if colour[3]]
    if len(solid) < 2:
        return CLEAR

    lightness = lambda colour: float(np.dot(colour[:3], WEIGHTS))
    lines = [colour for colour in solid if lightness(colour) < LINE]
    if len(lines) >= 2:
        return min(lines, key=lightness)

    return Counter(solid).most_common(1)[0][0]


def halved(image):
    """Exactly half, its dark lines kept."""
    pixels = np.asarray(image.convert('RGBA'))
    pixels = np.pad(pixels, ((0, image.height % 2), (0, image.width % 2), (0, 0)), mode='edge')
    height, width = pixels.shape[0] // 2, pixels.shape[1] // 2
    blocks = pixels.reshape(height, 2, width, 2, 4).swapaxes(1, 2).reshape(-1, 4, 4)
    out = [block_colour([tuple(colour) for colour in block.tolist()]) for block in blocks]

    return Image.fromarray(np.array(out, np.uint8).reshape(height, width, 4))


def doubled(image):
    return image.resize((image.width * 2, image.height * 2), Image.Resampling.NEAREST)


def outlined(image, colour):
    """Every pixel that touches clear in `colour`: one of the zone's outline inks."""
    pixels = np.asarray(image.convert('RGBA')).copy()
    solid = np.pad(pixels[..., 3] > 0, 1)
    held = solid[:-2, 1:-1] & solid[2:, 1:-1] & solid[1:-1, :-2] & solid[1:-1, 2:]
    pixels[solid[1:-1, 1:-1] & ~held] = (*np.asarray(colour)[:3], 255)

    return Image.fromarray(pixels)


def framed(piece, width, height):
    """The piece on a frame's bottom, in its middle."""
    if piece.width > width or piece.height > height:
        raise ValueError(f'a piece of {piece.size} does not fit a frame of {(width, height)}')

    frame = Image.new('RGBA', (width, height))
    frame.paste(piece, ((width - piece.width) // 2, height - piece.height), piece)

    return frame


def even_width(image):
    # a sprite is drawn at half its size, so an odd one would land on half a world pixel
    out = Image.new('RGBA', (image.width + image.width % 2, image.height))
    out.paste(image, (0, 0))

    return out


def seam(pixels, left, right):
    one, other = pixels[:, left], pixels[:, right]
    alpha = (one[:, 3] > 0) != (other[:, 3] > 0)
    colour = ((one[:, :3] - other[:, :3]) ** 2).sum(axis=1)

    return alpha.sum() * 30000 + colour[~alpha].sum()


def repeat_cut(image, period):
    """The `period` columns whose two ends match best, so the strip tiles sideways."""
    if image.width < period + 2:
        raise ValueError(f'a strip {image.width} wide has no {period} columns to choose')

    pixels = np.asarray(image.convert('RGBA')).astype(float)
    lefts = range(image.width - period - 1)
    left = min(lefts, key=lambda x: seam(pixels, x, x + period) + 0.5 * seam(pixels, x + 1, x + period + 1))

    return image.crop((left, 0, left + period, image.height))


def hemmed(image, rows):
    # a layer drawn higher than its paint would show sky when a shake drops it
    pixels = np.asarray(image).copy()
    pixels[:rows] = pixels[rows:2 * rows][::-1]

    return Image.fromarray(pixels)
