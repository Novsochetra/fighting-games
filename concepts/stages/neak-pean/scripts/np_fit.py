"""Size and colour for a finished cut, never blending two colours: one palette for things that sit
together, a picture made smaller by whole colours with its dark lines kept, a texture fitted by
dropping or repeating lines, and haze for what stands far off.
"""
import numpy as np
from PIL import Image

LINE = 60


def palette_of(images, colours):
    # one palette for everything that must sit together: k-means keeps twice as close as the octree
    solid = np.concatenate([np.asarray(image)[np.asarray(image)[..., 3] > 0][:, :3] for image in images])
    strip = Image.fromarray(solid[None]).quantize(colours, method=Image.Quantize.MEDIANCUT, kmeans=4)

    return np.array(strip.getpalette()[:colours * 3], float).reshape(-1, 3)


def onto(image, palette):
    values = np.asarray(image.convert('RGBA')).copy()
    solid = values[..., 3] > 0
    flat = values[solid][:, :3].astype(float)
    nearest = [((flat[i:i + 4096, None] - palette[None]) ** 2).sum(axis=2).argmin(axis=1) for i in range(0, len(flat), 4096)]
    values[solid, :3] = palette[np.concatenate(nearest)]

    return Image.fromarray(values, 'RGBA')


def kept_lines(size, wanted):
    # a texture gives up or repeats lines of its plain middle, and is never scaled
    if wanted <= size:
        return [*range((wanted + 1) // 2), *range(size - wanted // 2, size)]

    middle = size // 2

    return [*range(middle), *range(middle - (wanted - size), size)]


def fitted(image, width, height):
    values = np.asarray(image)

    return Image.fromarray(values[np.ix_(kept_lines(image.height, height), kept_lines(image.width, width))], 'RGBA')


def shares(size, wanted):
    edges = np.linspace(0, size, wanted + 1)
    at = np.arange(size)

    return [np.clip(np.minimum(at + 1, high) - np.maximum(at, low), 0, 1) for low, high in zip(edges, edges[1:])]


def shrunk(image, width=None, height=None):
    # a folded picture made smaller: each pixel takes the colour most of its share holds, a dark line first
    scale = width / image.width if width else height / image.height
    if scale > 1:
        raise ValueError('this would enlarge the art: use it at its own size, or twice it')

    values = np.asarray(image)
    across = np.array(shares(image.width, max(1, round(image.width * scale))))
    down = np.array(shares(image.height, max(1, round(image.height * scale))))
    kinds, inverse = np.unique(values.reshape(-1, 4), axis=0, return_inverse=True)
    inverse = inverse.reshape(values.shape[:2])
    held = np.stack([down @ (inverse == kind) @ across.T for kind in range(len(kinds))])

    clear = kinds[:, 3] == 0
    dark = ~clear & (kinds[:, :3] @ (0.3, 0.59, 0.11) < LINE)
    paint = held[~clear].sum(axis=0)
    lined = held[dark].sum(axis=0) >= 0.45 * paint
    allowed = np.where(lined[None], dark[:, None, None], ~clear[:, None, None])
    out = kinds[np.where(allowed, held, -1).argmax(axis=0)]
    out[paint < 0.5 * held.sum(axis=0)] = 0

    return Image.fromarray(out.astype(np.uint8), 'RGBA')


def laid(width, items, height=216):
    # (picture, x, foot row) each, its last painted row on the foot row
    out = Image.new('RGBA', (width, height))
    for picture, x, foot in items:
        out.alpha_composite(picture, (x, max(0, foot + 1 - picture.height)), (0, max(0, picture.height - foot - 1)))

    return out


def toward(image, colour, share):
    """Haze: every painted pixel `share` of the way to `colour`. Fold onto a palette after it."""
    values = np.asarray(image.convert('RGBA')).astype(float)
    values[..., :3] += (np.array(colour, float) - values[..., :3]) * share
    values[values[..., 3] == 0] = 0

    return Image.fromarray(values.round().astype(np.uint8), 'RGBA')


def folded(image, colours):
    return onto(image, palette_of([image], colours))
