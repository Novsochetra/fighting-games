"""Stone drawn in tones, not colours, so that carving, plain courses and fallen blocks share one light:
0 joint, 1 shade, 2 face, 3 lit, 4 edge toward the sun (upper left); CLEAR is open air.
"""
import numpy as np

from bc_layers_temple_kit import field

CLEAR = -1


def block(width, height, rng, face=2):
    """One worn block: lit along its top and left, shade at its foot and right, a corner knocked off."""
    tones = np.full((height, width), face)
    grain = rng.random((height, width))
    tones[(grain < 0.05) & (face > 1)] = face - 1
    tones[grain > 0.95] = face + 1
    tones[0], tones[:, 0] = min(face + 2, 4), min(face + 1, 4)
    tones[-1], tones[:, -1] = 1, 1
    if height > 5:
        tones[-2, 2:] = np.where(rng.random(width - 2) < 0.45, 1, tones[-2, 2:])

    for corner in ((0, 0), (0, -1), (-1, 0), (-1, -1)):
        tones[corner] = 0

    return tones


def chipped(tones, rng):
    """A crack or a broken corner, so that no two blocks are alike."""
    height, width = tones.shape
    if width < 10 or height < 7:
        return tones

    kind = rng.integers(0, 5)
    if kind == 0:
        x = int(rng.integers(3, width - 3))
        for y in range(height):
            tones[y, np.clip(x, 0, width - 1)] = 0 if y % 4 else 1
            tones[y, np.clip(x + 1, 0, width - 1)] = 3
            x += int(rng.integers(-1, 2))
    elif kind == 1:
        size = int(rng.integers(2, 5))
        for y in range(size):
            tones[y, width - size + y:] = 0

    return tones


def course(width, height, rng, sizes=(12, 26), face=None):
    """A row of blocks end to end, a joint between each two."""
    tones = np.zeros((height, width), int)
    x = -int(rng.integers(0, sizes[0]))
    while x < width:
        wide = int(rng.integers(*sizes))
        look = face if face is not None else int(rng.choice([1, 2, 2, 2, 2, 3]))
        stone = chipped(block(wide, height - 1, rng, look), rng)
        left, right = max(x, 0), min(x + wide, width)
        tones[1:, left:right] = stone[:, left - x:right - x]
        x += wide + 1

    return tones


def courses(width, height, seed, tall=(8, 12), sizes=(12, 26), face=None):
    """Plain walling, its courses of uneven height."""
    rng = np.random.default_rng(seed)
    rows = []
    while sum(len(row) for row in rows) < height:
        rows.append(course(width, int(rng.integers(*tall)), rng, sizes, face))

    return np.concatenate(rows)[:height]


def moulding(width, profile, seed, joints=(24, 40)):
    """A run of moulded stone: `profile` is the tone of each row, upright joints here and there."""
    rng = np.random.default_rng(seed)
    tones = np.repeat(np.array(profile)[:, None], width, 1)
    worn = field((len(profile), width), (5, 2), seed + 3)
    tones[(worn > 0.86) & (tones > 1)] -= 1
    x = int(rng.integers(4, joints[1]))
    while x < width - 1:
        tones[:, x] = 0
        tones[1:-1, x + 1] = np.minimum(tones[1:-1, x + 1] + 1, 4)
        x += int(rng.integers(*joints))

    return tones


def petals(width, seed, size=9, rows=7):
    """A band of lotus petals: pointed, lit on the left, a dark gap between each two."""
    leaf = np.zeros((rows, size), int)
    middle = size // 2
    for y in range(rows):
        half = min(middle, 1 + y)
        leaf[y, middle - half:middle + half + 1] = 2
        leaf[y, middle - half] = 3
        leaf[y, middle + half] = 1

    leaf[1:3, middle] = 4
    leaf[-1] = 1
    band = np.tile(leaf, (1, width // size + 1))[:, :width]
    worn = field((rows, width), (11, 7), seed)
    band[(worn > 0.8) & (band > 1)] -= 1

    return band


def laid(base, tones, x, top):
    """Tones laid over tones; CLEAR lets what is under show, and what falls outside is cut."""
    height, width = tones.shape
    rows = slice(max(top, 0), min(top + height, base.shape[0]))
    columns = slice(max(x, 0), min(x + width, base.shape[1]))
    if rows.start >= rows.stop or columns.start >= columns.stop:
        return base

    part = tones[rows.start - top:rows.stop - top, columns.start - x:columns.stop - x]
    under = base[rows, columns]
    base[rows, columns] = np.where(part == CLEAR, under, part)

    return base
