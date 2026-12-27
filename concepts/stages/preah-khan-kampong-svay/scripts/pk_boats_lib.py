"""What the rides of Preah Khan share: the painting on its own pixels, a cut along a line, and a limb
bent along a new spine pixel by pixel, so that nothing is ever blended.
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve()
STAGE = HERE.parents[1]
GAME = HERE.parents[4] / 'apps/web/games/steel-and-dust-2'
BOATS = GAME / 'assets/sprites/boats'
PIXEL = Path.home() / 'ComfyUI-Shared/output/preah-khan-pixel'
LINE = (16, 14, 24, 255)
SUB = 4


def keyed(name):
    """A ChatGPT picture without its magenta, and without the pink that bled into the edge."""
    image = np.array(Image.open(PIXEL / 'chatgpt' / f'{name}-pixel.png').convert('RGBA')).astype(int)
    red, green, blue = image[..., 0], image[..., 1], image[..., 2]
    ground = (red > 140) & (blue > 140) & (green < 100)
    image[ground] = 0
    bled = ~ground & (np.minimum(red, blue) - green > 26)
    image[bled] = LINE

    return image.astype(np.uint8)


def blank(width, height):
    return np.zeros((height, width, 4), np.uint8)


def mask_of(shape, *polygons):
    mask = Image.new('1', (shape[1], shape[0]))
    for polygon in polygons:
        ImageDraw.Draw(mask).polygon(polygon, fill=1, outline=1)

    return np.array(mask)


def cut(image, mask):
    out = image.copy()
    out[~mask] = 0

    return out


def over(base, layer, dx=0, dy=0):
    """The layer laid on the base, in place; what falls outside is lost."""
    height, width = base.shape[:2]
    ys, xs = np.nonzero(layer[..., 3])
    to_y, to_x = ys + dy, xs + dx
    inside = (to_y >= 0) & (to_y < height) & (to_x >= 0) & (to_x < width)
    base[to_y[inside], to_x[inside]] = layer[ys[inside], xs[inside]]

    return base


def curve(points, params, at):
    """A smooth line through points, each met at its own parameter; straight on past its ends."""
    points, params = np.array(points, float), np.array(params, float)
    slopes = np.gradient(points, params, axis=0)
    at = np.asarray(at, float)
    i = np.clip(np.searchsorted(params, at, side='right') - 1, 0, len(params) - 2)
    span = params[i + 1] - params[i]
    s = ((at - params[i]) / span)[:, None]
    inner = np.clip(s, 0, 1)
    span = span[:, None]
    line = ((2 * inner**3 - 3 * inner**2 + 1) * points[i] + (inner**3 - 2 * inner**2 + inner) * span * slopes[i]
            + (3 * inner**2 - 2 * inner**3) * points[i + 1] + (inner**3 - inner**2) * span * slopes[i + 1])

    return line + (s - inner) * span * np.where(s < 0, slopes[i], slopes[i + 1])


def landed(image, place):
    """Each pixel cut in 4 x 4, each part moved by `place(x, y)`; a pixel of the result is the one
    that covers most of it. Pixels move whole, so no colour is mixed.
    """
    height, width = image.shape[:2]
    ys, xs = np.nonzero(image[..., 3])
    steps = (np.arange(SUB) + 0.5) / SUB
    sub_y, sub_x = [part.ravel() for part in np.meshgrid(steps, steps, indexing='ij')]
    x = (xs[:, None] + sub_x).ravel()
    y = (ys[:, None] + sub_y).ravel()
    source = np.repeat(ys * width + xs, SUB * SUB)
    to_x, to_y = place(x, y)
    to_x, to_y = np.floor(to_x).astype(int), np.floor(to_y).astype(int)
    inside = (to_x >= 0) & (to_x < width) & (to_y >= 0) & (to_y < height)
    target = to_y[inside] * width + to_x[inside]
    pairs, votes = np.unique(target * (width * height) + source[inside], return_counts=True)
    spots, sources = pairs // (width * height), pairs % (width * height)
    order = np.lexsort((votes, spots))
    out = np.zeros_like(image).reshape(-1, 4)
    cover = np.bincount(spots, votes, width * height)
    out[spots[order]] = image.reshape(-1, 4)[sources[order]]
    out[cover < SUB * SUB * 0.4] = 0

    return filled_pinholes(out.reshape(image.shape))


def filled_pinholes(image):
    solid = image[..., 3] > 0
    padded = np.pad(solid, 1)
    around = padded[:-2, 1:-1].astype(int) + padded[2:, 1:-1] + padded[1:-1, :-2] + padded[1:-1, 2:]
    for y, x in zip(*np.nonzero(~solid & (around >= 3))):
        near = [(y + j, x + i) for j, i in ((0, -1), (-1, 0), (0, 1), (1, 0))
                if 0 <= y + j < image.shape[0] and 0 <= x + i < image.shape[1] and solid[y + j, x + i]]
        image[y, x] = image[near[0]]

    return image


def lightness(image):
    return image[..., 0] * 0.299 + image[..., 1] * 0.587 + image[..., 2] * 0.114


def rim(solid):
    padded = np.pad(solid, 1)
    inner = padded[:-2, 1:-1] & padded[2:, 1:-1] & padded[1:-1, :-2] & padded[1:-1, 2:]

    return solid & ~inner


def lined(image, spared=None, line=LINE):
    """The outer edge drawn dark again, on the edge's own pixels, so the size stays."""
    edge = rim(image[..., 3] > 0)
    if spared is not None:
        edge &= ~spared
    image[edge] = line

    return image


def ringed(image, least=46, line=LINE):
    """One pixel of outline outside whatever light edge has none; the canvas must have the room."""
    solid = image[..., 3] > 0
    bare = np.pad(solid & (lightness(image) > least), 1)
    beside = bare[:-2, 1:-1] | bare[2:, 1:-1] | bare[1:-1, :-2] | bare[1:-1, 2:]
    image[beside & ~solid] = line

    return image


def skin_of(image, least=44):
    """The painted outline taken off, up to two pixels of it, for a part that is lined again once it is bent."""
    out = image.copy()
    for _ in range(2):
        out[rim(out[..., 3] > 0) & (lightness(out) < least)] = 0

    return out


def groups(mask):
    """The pieces of a mask, each a list of its pixels, joined by their sides."""
    seen = ~mask
    for start in zip(*np.nonzero(mask)):
        if seen[start]:
            continue
        group = [start]
        seen[start] = True
        for y, x in group:
            for spot in ((y, x + 1), (y, x - 1), (y + 1, x), (y - 1, x)):
                if 0 <= spot[0] < mask.shape[0] and 0 <= spot[1] < mask.shape[1] and not seen[spot]:
                    seen[spot] = True
                    group.append(spot)
        yield group


def swept(image, least=6):
    """Loose crumbs of fewer than `least` pixels taken away."""
    for group in groups(image[..., 3] > 0):
        if len(group) < least:
            image[tuple(zip(*group))] = 0

    return image


def closed(image, most=5):
    """Specks of sky between two limbs, too small to read as a gap, filled with the line."""
    for group in groups(image[..., 3] == 0):
        if len(group) <= most:
            image[tuple(zip(*group))] = LINE

    return image
