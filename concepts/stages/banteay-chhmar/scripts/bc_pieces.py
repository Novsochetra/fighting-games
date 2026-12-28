"""The separate things of a cut picture: connected pixels, numbered left to right."""
import numpy as np
from PIL import Image

SMALLEST = 12


def grown(mask, by):
    out = mask.copy()
    for _ in range(by):
        spread = out.copy()
        spread[1:] |= out[:-1]
        spread[:-1] |= out[1:]
        spread[:, 1:] |= out[:, :-1]
        spread[:, :-1] |= out[:, 1:]
        out = spread

    return out


def runs_of(mask):
    """(row, first column, column past the last) of every run of set pixels, in reading order."""
    edged = np.zeros((mask.shape[0], mask.shape[1] + 2), np.int8)
    edged[:, 1:-1] = mask
    steps = np.diff(edged, axis=1)
    starts, ends = np.argwhere(steps == 1), np.argwhere(steps == -1)

    return [(int(row), int(left), int(right)) for (row, left), (_, right) in zip(starts, ends)]


def root_of(parents, item):
    while parents[item] != item:
        parents[item] = parents[parents[item]]
        item = parents[item]

    return item


def joined(runs):
    """A parent for every run: runs of neighbouring rows that touch, corners too, share a root."""
    parents = list(range(len(runs)))
    rows = {}
    for index, (row, left, right) in enumerate(runs):
        for other in rows.get(row - 1, []):
            if runs[other][1] <= right and left <= runs[other][2]:
                parents[root_of(parents, index)] = root_of(parents, other)

        rows.setdefault(row, []).append(index)

    return parents


def labelled(mask):
    """Connected pieces, 8 ways, numbered from 1."""
    runs = runs_of(mask)
    parents = joined(runs)
    labels = np.zeros(mask.shape, int)
    numbers = {}
    for index, (row, left, right) in enumerate(runs):
        root = root_of(parents, index)
        labels[row, left:right] = numbers.setdefault(root, len(numbers) + 1)

    return labels, len(numbers)


def boxed(picture, gap=2, smallest=SMALLEST, rows=False):
    """(box, piece) for each separate thing, cut to its edges with only its own pixels. Things nearer
    than `gap` pixels count as one. Left to right, or the upper half first with `rows`."""
    pixels = np.asarray(picture)
    solid = pixels[..., 3] > 0
    labels, count = labelled(grown(solid, gap // 2))
    found = []

    for label in range(1, count + 1):
        mine = (labels == label) & solid
        if mine.sum() < smallest:
            continue

        down, across = np.nonzero(mine)
        box = (int(across.min()), int(down.min()), int(across.max()) + 1, int(down.max()) + 1)
        only = pixels.copy()
        only[~mine] = 0
        found.append((box, Image.fromarray(only).crop(box)))

    middle = picture.height / 2
    found.sort(key=lambda item: (rows and (item[0][1] + item[0][3]) / 2 > middle, item[0][:2]))

    return found


def pieces(picture, gap=2, smallest=SMALLEST, rows=False):
    return [piece for _, piece in boxed(picture, gap, smallest, rows)]
