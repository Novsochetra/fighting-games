"""What grows on a bare brick wall (`sp_mason.Wall`): dry grass, moss, a fig's roots, and the damp at its foot."""
import numpy as np

from sp_mason import FLAT, light_at, rgb

GRASS = ['#6a6440', '#948650', '#c2a660', '#e4cc88']
MOSS = ['#38463c', '#56603e', '#7a7c48', '#a49c5a']
ROOT = ['#4c4640', '#8a7a62', '#bca884', '#dccaa2']


def tuft(array, x, y, seed, tall=5, wide=3):
    """dry grass out of (x, y) of a finished picture, its blades bending away from each other"""
    rng = np.random.default_rng(seed)
    height, width = array.shape[:2]
    for column in range(x - wide, x + wide + 1):
        if 0 <= column < width and rng.random() < 0.8:
            array[y, column] = (*rgb(GRASS[0]), 255)

    for number in range(int(rng.integers(5, 8))):
        foot = x + int(rng.integers(-wide, wide + 1))
        bend = np.sign(foot - x) or (-1) ** number
        long = int(rng.integers(max(2, tall - 3), tall + 1))
        for i in range(long):
            column, row = int(foot + bend * (i * i // (long * 2 + 1))), y - i
            if 0 <= column < width and row >= 0:
                array[row, column] = (*rgb(GRASS[min(3, 1 + i * 3 // long)]), 255)


def moss(wall, clumps, seed):
    """cushions of it, thickest on the joints: [(x, y, wide, tall)], lumpy, lit on top"""
    rng = np.random.default_rng(seed)
    for x, y, wide, tall in clumps:
        lumps = np.convolve(rng.uniform(0.2, 1.3, wide + 2), (0.25, 0.5, 0.25), 'same')
        for i in range(wide):
            ends = min(1, (min(i, wide - 1 - i) + 1) / 3)
            high = max(1, round(tall * lumps[i] * ends))
            lit = light_at(wall, x + i, y) > 0.45
            for row in range(high):
                if wall.solid(x + i, y - row):
                    step = 3 if row == high - 1 else 2 if row >= high - 2 else 1 - (rng.random() < 0.4)
                    wall.paint(x + i, y - row, MOSS[max(0, step - (not lit))])


def root(wall, points, seed, wide=2):
    """a pale root let down over the face through `points`, throwing a thin shade on its right"""
    rng = np.random.default_rng(seed)
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        for i in range(abs(y1 - y0) + 1):
            y = y0 + i
            x = round(x0 + (x1 - x0) * i / max(1, y1 - y0))
            if not wall.solid(x, y):
                continue

            lit = light_at(wall, x, y)
            for j in range(wide):
                wall.paint(x + j, y, ROOT[int(np.clip(round(lit * 3.4) - j + (rng.random() < 0.15), 0, 3))])

            if wall.solid(x + wide, y) and wall.kind[y, x + wide] != FLAT:
                wall.add(x + wide, y, -1.6)

        wide = max(1, wide - (1 if rng.random() < 0.5 else 0))


def gripped(wall, roots, tones, seed=1):
    """a fig's roots over its foot, each `(points, wide)` from the ground up: thick below, a finger's width
    where they end, round, lit on the left, with a dark seam and a shade beside them"""
    rng = np.random.default_rng(seed)
    for points, wide in roots:
        rows = [(y, x0 + (x1 - x0) * (y0 - y) / max(1, y0 - y1))
                for (x0, y0), (x1, y1) in zip(points, points[1:]) for y in range(y0, y1, -1)]
        for i, (y, x) in enumerate(rows):
            across = max(1, round(wide * (1 - i / len(rows)) ** 0.8 + rng.uniform(-0.2, 0.4)))
            left = round(x - across / 2)
            lit = light_at(wall, min(left, wall.edge(y) - 1), y) > 0.42
            for j in range(across):
                share = (j + 0.5) / across
                step = 3 if share < 0.3 else 2 if share < 0.65 else 1
                wall.paint(left + j, y, tones[max(0, step - (not lit) - (i % 11 == 4))])

            wall.paint(left + across, y, tones[0])
            wall.add(left + across + 1, y, -1.6)


def damp(wall, rows):
    """the water drawn up its foot: darker the lower it stands, its edge a tide line of pale salt"""
    line = wall.height - rows
    for x in range(wall.width):
        edge = line + round(3 * np.sin(x / 5.0) + 2 * np.sin(x / 2.3))
        for y in range(edge, wall.height):
            wall.add(x, y, -0.7 - 1.3 * (y - edge) / rows)

        if x % 7 not in (2, 3):
            wall.add(x, edge, 0.8)
