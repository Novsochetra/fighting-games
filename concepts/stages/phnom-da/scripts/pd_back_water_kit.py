"""Helpers for the backdrops of the fields, the canal and the village (`pd_back_water.py`): a
painting mended before Pixelize, stray pixels cleaned off its pieces, air, reflections and shores.
"""
import hashlib
import json

import numpy as np
from PIL import Image

from pd_art import CACHE, backdrop_colour, grown, painting, raw_path

KEY = (255, 0, 200)


def mended(name, fixes=()):
    """The painting's own picture on one flat backdrop, so no mixed pixel is left at an edge, with
    `fixes` made: ('erase', x0, y0, x1, y1) or ('copy', x0, y0, x1, y1, to_x, to_y), in its pixels."""
    CACHE.mkdir(parents=True, exist_ok=True)
    mark = hashlib.md5(json.dumps([name, fixes]).encode()).hexdigest()[:8]
    out = CACHE / f'bw-{name}-{mark}.png'
    if out.exists():
        return str(out)

    rgb = np.asarray(Image.open(raw_path(name)).convert('RGB')).copy()
    for kind, x0, y0, x1, y1, *to in fixes:
        if kind == 'erase':
            rgb[y0:y1, x0:x1] = backdrop_colour(rgb)
        else:
            rgb[to[1]:to[1] + y1 - y0, to[0]:to[0] + x1 - x0] = rgb[y0:y1, x0:x1].copy()

    Image.fromarray(flat_keyed(rgb)).save(out)

    return str(out)


def flat_keyed(rgb):
    """The backdrop in one flat colour. At an edge the backdrop is mixed into the thing before it:
    what is mostly backdrop goes, and the rest has the backdrop's share taken out of it."""
    wide = rgb.astype(float)
    back = backdrop_colour(wide)
    red, green, blue = wide[..., 0], wide[..., 1], wide[..., 2]
    clear = (np.abs(wide - back).sum(-1) < 90) | ((red > green + 60) & (blue > green + 45))

    pinkness = np.minimum(red, blue) - green
    share = np.clip(pinkness / (min(back[0], back[2]) - back[1]), 0, 1) * grown(clear, 3)
    clear |= share > 0.45
    own = (wide - share[..., None] * back) / np.maximum(1 - share, 0.3)[..., None]
    out = np.clip(own, 0, 255).round().astype(np.uint8)
    out[clear] = KEY

    return out


def pixels_of(picture):
    return np.asarray(picture.convert('RGBA')).copy()


def picture_of(pixels):
    pixels = np.clip(pixels, 0, 255).astype(np.uint8)
    pixels[pixels[..., 3] == 0] = 0

    return Image.fromarray(pixels)


def neighbours(array, fill=0):
    """The eight neighbours of every pixel, stacked in front."""
    padded = np.pad(array, [(1, 1), (1, 1)] + [(0, 0)] * (array.ndim - 2), constant_values=fill)
    rows, columns = array.shape[:2]
    around = [(y, x) for y in range(3) for x in range(3) if (y, x) != (1, 1)]

    return np.stack([padded[y:y + rows, x:x + columns] for y, x in around])


def despeckled(picture, passes=2):
    """A plant's last pixels of backdrop: single warm ones among cool ones, and pale greyish ones
    along its edge, take the colour most of their neighbours have. Crumbs of a pixel or two go."""
    pixels = pixels_of(picture)
    for _ in range(passes):
        solid = pixels[..., 3] > 0
        red, green, blue = (pixels[..., i].astype(int) for i in range(3))
        warm = solid & (red > green + 14) & (red > blue + 14)
        leaf = solid & (green > np.maximum(red, blue) + 5)
        near_leaf = neighbours(leaf).sum(0)
        stray = warm & (neighbours(warm).sum(0) <= 2) & (neighbours(solid & ~warm).sum(0) >= 2)
        edge = neighbours(solid).sum(0) < 7
        stray |= solid & ~leaf & edge & (green > 70) & (near_leaf >= 3)
        for y, x in np.argwhere(stray):
            pixels[y, x, :3] = common_colour(pixels, leaf if near_leaf[y, x] else solid & ~warm, y, x)

    return without_crumbs(picture_of(pixels))


def without_crumbs(picture, smallest=3):
    pixels = pixels_of(picture)
    for rows, columns in joined_spots(pixels[..., 3] > 0):
        if len(rows) < smallest:
            pixels[rows, columns] = 0

    return picture_of(pixels)


def common_colour(pixels, allowed, y, x):
    window = (slice(max(y - 1, 0), y + 2), slice(max(x - 1, 0), x + 2))
    colours, counts = np.unique(pixels[window][allowed[window]][:, :3], axis=0, return_counts=True)

    return colours[counts.argmax()]


def aired(picture, colour, share, foot_share=None, step=6):
    """Mixed toward the air's `colour`; `foot_share` is how much of it lies at the picture's foot,
    reached in bands of `step` rows so the colours stay few."""
    pixels = pixels_of(picture).astype(float)
    rows = np.arange(pixels.shape[0]) // step * step / max(pixels.shape[0] - 1, 1)
    foot = share if foot_share is None else foot_share
    shares = (share + (foot - share) * rows ** 2)[:, None, None]
    pixels[..., :3] = pixels[..., :3] * (1 - shares) + np.array(colour) * shares

    return picture_of(pixels.round())


def ramped(picture, ramp):
    """Every pixel in one of the `ramp`'s colours by its brightness, darkest first."""
    pixels = pixels_of(picture)
    solid = pixels[..., 3] > 0
    light = pixels[..., :3] @ np.array([0.3, 0.59, 0.11])
    edges = np.quantile(light[solid], np.linspace(0, 1, len(ramp) + 1)[1:-1])
    pixels[..., :3] = np.array(ramp)[np.digitize(light, edges)]

    return picture_of(pixels)


def few_colours(picture, count):
    """The whole layer in `count` colours, so its pieces share one palette; alpha as it is. Lamp
    light keeps its own few, or the small windows would lose their heart to the greys."""
    pixels = pixels_of(picture)
    red, blue = pixels[..., 0].astype(int), pixels[..., 2].astype(int)
    solid = (pixels[..., 3] > 0) & ~((red > 200) & (red > blue + 80))
    strip = Image.fromarray(pixels[solid][:, :3][None])
    pixels[solid, :3] = np.asarray(strip.quantize(count, Image.Quantize.MEDIANCUT, kmeans=3,
                                                  dither=Image.Dither.NONE).convert('RGB'))[0]

    return picture_of(pixels)


def fixed_painting(name, width, fixes=()):
    return painting(mended(name, fixes), width)


def things(picture, smallest=60, reach=4):
    """The picture's separate things, left to right, each with the crumbs that lie beside it (a
    pole's tip, a loose straw). Things that only nearly touch stay apart; far crumbs are dropped."""
    pixels = pixels_of(picture)
    spots = joined_spots(pixels[..., 3] > 0)
    count = len(spots)
    boxes = [(xs.min(), ys.min(), xs.max() + 1, ys.max() + 1) for ys, xs in spots]
    big = [i for i in range(count) if len(spots[i][0]) >= smallest]
    owner = {i: i for i in big}
    for i in range(count):
        if i not in owner and big:
            nearest = min(big, key=lambda one: box_distance(boxes[one], boxes[i]))
            if box_distance(boxes[nearest], boxes[i]) <= reach:
                owner[i] = nearest

    return [gathered(pixels, [spots[i] for i in owner if owner[i] == one])
            for one in sorted(big, key=lambda one: boxes[one][0])]


def joined_spots(solid):
    """The [rows, columns] of every connected thing, 8 ways, found run by run so that a whole
    painting takes a moment."""
    runs, parents, before = [], [], []

    def root(run):
        while parents[run] != run:
            run = parents[run]

        return run

    for y in range(solid.shape[0]):
        edges = np.flatnonzero(np.diff(np.pad(solid[y].astype(int), 1)))
        here = []
        for start, end in zip(edges[::2], edges[1::2]):
            here.append((len(runs), start, end))
            runs.append((y, start, end))
            parents.append(len(parents))
            for other, left, right in before:
                if left <= end and right >= start:
                    parents[root(here[-1][0])] = root(other)

        before = here

    groups = {}
    for index, (y, start, end) in enumerate(runs):
        groups.setdefault(root(index), []).append((y, start, end))

    return [(np.concatenate([np.full(end - start, y) for y, start, end in group]),
             np.concatenate([np.arange(start, end) for _, start, end in group]))
            for group in groups.values()]


def box_distance(box, other):
    across = max(box[0] - other[2], other[0] - box[2], 0)
    down = max(box[1] - other[3], other[1] - box[3], 0)

    return max(across, down)


def gathered(pixels, spots):
    only = np.zeros_like(pixels)
    for spot in spots:
        only[spot] = pixels[spot]

    picture = picture_of(only)

    return picture.crop(picture.getchannel('A').getbbox())
