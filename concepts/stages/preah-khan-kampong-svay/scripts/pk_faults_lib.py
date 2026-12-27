"""What the finders of pk_faults.py share: pictures as arrays, windows over them and the islands in them."""
from pathlib import Path

import numpy as np
from PIL import Image

KEY = (255, 0, 255)
SCREEN = (384, 216)
GAME = Path(__file__).resolve().parents[4] / 'apps/web/games/steel-and-dust-2'


def rgb_of(path):
    return np.asarray(Image.open(path).convert('RGB')).astype(np.int16)


def luma(rgb):
    return rgb @ np.array([0.299, 0.587, 0.114])


def solid_of(rgb):
    return (rgb != np.array(KEY)).any(axis=2)


def box_sum(values, width, height):
    """the sum of every window of the size, by its top left corner"""
    total = np.pad(np.cumsum(np.cumsum(values.astype(np.float64), 0), 1), ((1, 0), (1, 0)))
    return total[height:, width:] - total[:-height, width:] - total[height:, :-width] + total[:-height, :-width]


def _spread(values):
    """how far the pixels round each one differ, in its brightest channel's steps"""
    padded = np.pad(values, ((1, 1), (1, 1), (0, 0)), 'edge')
    height, width = values.shape[:2]
    around = np.stack([padded[y : y + height, x : x + width] for y in range(3) for x in range(3)])
    return (around.max(axis=0) - around.min(axis=0)).max(axis=2)


def shows(picture, screen):
    """where a screen shows the picture, under a thin veil of dust or light too"""
    apart = screen - picture
    same = np.abs(apart).max(axis=2) <= 2
    veiled = (_spread(apart) <= 3 + 0.3 * _spread(picture)) & (np.abs(apart).max(axis=2) <= 60)
    return same | veiled


def _join(parent, first, second):
    while parent[first] != first:
        first = parent[first]
    while parent[second] != second:
        second = parent[second]
    parent[max(first, second)] = min(first, second)


def runs_of(row):
    edges = np.flatnonzero(np.diff(np.concatenate([[0], row.astype(np.int8), [0]])))
    return list(zip(edges[::2], edges[1::2]))


def islands(mask):
    """each patch of set pixels that touch, corners too: its box (x0, y0, x1, y1), its area and its runs"""
    parent, runs, above = [], [], []
    for y in range(mask.shape[0]):
        here = []
        for left, right in runs_of(mask[y]):
            name = len(parent)
            parent.append(name)
            runs.append((y, left, right))
            for other, (start, end) in above:
                if start <= right and end >= left:
                    _join(parent, name, other)
            here.append((name, (left, right)))
        above = here
    found = {}
    for name, (y, left, right) in enumerate(runs):
        root = name
        while parent[root] != root:
            root = parent[root]
        found.setdefault(root, []).append((y, left, right))
    return [_island(each) for each in found.values()]


def _island(runs):
    rows, lefts, rights = zip(*runs)
    return {
        'box': (int(min(lefts)), int(min(rows)), int(max(rights)), int(max(rows)) + 1),
        'area': int(sum(right - left for _, left, right in runs)),
        'runs': runs,
    }


def overlap(first, second):
    """the share two boxes have in common of all they cover"""
    across = min(first[2], second[2]) - max(first[0], second[0])
    down = min(first[3], second[3]) - max(first[1], second[1])
    if across <= 0 or down <= 0:
        return 0
    areas = [(box[2] - box[0]) * (box[3] - box[1]) for box in (first, second)]
    return across * down / (sum(areas) - across * down)
