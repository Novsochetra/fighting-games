"""Shaping a cut at its own pixels: longer, level, outlined, and turned without a blur."""
import math

import numpy as np
from PIL import Image

OUTLINE = (38, 18, 20, 255)
# straw, dry olive, moss and its shade: few pixels, which a palette made by share would lose
GROWTH = [(190, 160, 82), (142, 132, 72), (102, 104, 60), (72, 78, 56)]


def values(image):
    return np.asarray(image.convert('RGBA')).copy()


def picture(array):
    return Image.fromarray(array.astype(np.uint8), 'RGBA')


def longer(image, spans):
    """its columns `from` to `to` said again right after themselves, for each of `spans`"""
    array = values(image)
    for start, end in sorted(spans, reverse=True):
        array = np.concatenate([array[:, :end], array[:, start:end], array[:, end:]], axis=1)

    return picture(array)


def best_loop(image, low, high, least):
    """the two columns in a stretch most alike, at least `least` apart: said again, the join is lost"""
    array = values(image)[..., :].astype(int)
    best = min(
        (np.abs(array[:, a - 1:a + 2] - array[:, b - 1:b + 2]).mean(), a, b)
        for a in range(low, high - least)
        for b in range(a + least, high)
    )

    return best[1], best[2]


def tops(image):
    solid = values(image)[..., 3] > 0

    return np.where(solid.any(axis=0), solid.argmax(axis=0), image.height)


def levelled(image, columns, row):
    """each of `columns` slid up or down until its top is on `row`"""
    array = values(image)
    out = array.copy()
    for x, top in zip(columns, tops(image)[columns]):
        out[:, x] = 0
        shift = row - top
        source = array[max(0, -shift):array.shape[0] - max(0, shift), x]
        out[max(0, shift):max(0, shift) + len(source), x] = source

    return picture(out)


def outlined(image, colour=OUTLINE):
    """one dark pixel all round it, outside what is there"""
    array = np.pad(values(image), ((1, 1), (1, 1), (0, 0)))
    solid = array[..., 3] > 0
    near = np.zeros_like(solid)
    near[1:] |= solid[:-1]
    near[:-1] |= solid[1:]
    near[:, 1:] |= solid[:, :-1]
    near[:, :-1] |= solid[:, 1:]
    array[near & ~solid] = colour

    return picture(array)


def scale2x(array):
    """twice the size with its diagonals kept (Scale2x), for a turn that keeps its lines whole"""
    pad = np.pad(array, ((1, 1), (1, 1), (0, 0)), mode='edge')
    up, down, left, right = pad[:-2, 1:-1], pad[2:, 1:-1], pad[1:-1, :-2], pad[1:-1, 2:]
    same = lambda one, two: (one == two).all(axis=2)
    out = np.repeat(np.repeat(array, 2, axis=0), 2, axis=1)
    corners = [
        (0, 0, left, up, right, down),
        (0, 1, up, right, left, down),
        (1, 0, down, left, right, up),
        (1, 1, right, down, up, left),
    ]
    for row, column, one, two, three, four in corners:
        take = same(one, two) & ~same(one, three) & ~same(two, four)
        block = out[row::2, column::2]
        block[take] = one[take]

    return out


def eightfold(image):
    array = values(image)
    for _ in range(3):
        array = scale2x(array)

    return array


def turned_onto(canvas, big, angle, at, foot):
    """a picture (made eightfold) laid on `canvas` turned clockwise by `angle` degrees about its own
    point `foot`, which lands on `at`; every pixel is one of its own, never a blend"""
    height, width = canvas.shape[:2]
    ys, xs = np.mgrid[0:height, 0:width]
    dx, dy = xs + 0.5 - at[0], ys + 0.5 - at[1]

    cos, sin = math.cos(math.radians(angle)), math.sin(math.radians(angle))
    source_x = np.floor((dx * cos + dy * sin + foot[0]) * 8).astype(int)
    source_y = np.floor((-dx * sin + dy * cos + foot[1]) * 8).astype(int)
    inside = (source_x >= 0) & (source_y >= 0) & (source_x < big.shape[1]) & (source_y < big.shape[0])

    taken = np.zeros_like(canvas)
    taken[inside] = big[source_y[inside], source_x[inside]]
    solid = taken[..., 3] > 0
    canvas[solid] = taken[solid]

    return canvas


def grows(array):
    return (array[..., 3] > 0) & (array[..., None, :3] == np.array(GROWTH)).all(axis=-1).any(axis=-1)


def folded(images, colours):
    """one palette for a whole set, hard alpha; what grows on them keeps its own tones"""
    width = sum(image.width for image in images)
    height = max(image.height for image in images)
    sheet = Image.new('RGBA', (width, height))
    x = 0
    for image in images:
        sheet.paste(image, (x, 0))
        x += image.width

    array = values(sheet)
    kept = grows(array)
    paint = (array[..., 3] > 0) & ~kept
    flat = Image.fromarray(array[paint][None, :, :3], 'RGB').quantize(
        colours - (len(GROWTH) if kept.any() else 0),
        method=Image.Quantize.MEDIANCUT, kmeans=4, dither=Image.Dither.NONE,
    )
    array[paint, :3] = np.asarray(flat.convert('RGB'))[0]
    array[array[..., 3] == 0] = 0
    whole = picture(array)

    out, x = [], 0
    for image in images:
        out.append(whole.crop((x, 0, x + image.width, image.height)))
        x += image.width

    return out
