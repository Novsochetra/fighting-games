"""ChatGPT's pictures of the rework (`chatgpt/rework/`), one painted pixel to one game pixel, and the pieces
that lie on their magenta. Nothing here draws: it only reads, keys and cuts."""
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

PICTURES = Path(__file__).resolve().parents[1] / 'chatgpt/rework'
# the pictures as they were, for what stays of them
BEFORE = PICTURES / 'before'
SQUARE = 4
SMALLEST = 40


def picture(name):
    image = Image.open(PICTURES / f'{name}.png').convert('RGB')

    return np.asarray(image)[SQUARE // 2 :: SQUARE, SQUARE // 2 :: SQUARE].astype(int)


def magenta(values, slack=90):
    red, green, blue = (values[..., i] for i in range(3))

    return (np.minimum(red, blue) - green > slack) & (np.abs(red - blue) < slack)


def unpinked(values, clear):
    # an edge pixel the key has bled into takes the colour of its nearest clean neighbour
    red, green, blue = (values[..., i] for i in range(3))
    blush = np.minimum(red, blue) - green
    pink = ~clear & ((blush > 36) | ((blush > 12) & ndimage.binary_dilation(clear, iterations=2)))
    nearest = ndimage.distance_transform_edt(clear | pink, return_indices=True)[1]
    clean = values.copy()
    clean[pink] = values[tuple(axis[pink] for axis in nearest)]

    return clean


def keyed(name):
    values = picture(name)
    clear = magenta(values)
    alpha = np.where(clear, 0, 255)[..., None]

    return np.concatenate([np.where(clear[..., None], 0, unpinked(values, clear)), alpha], axis=2)


def pieces(name):
    # every piece that lies alone on the sheet, by rows and then from left to right: (x, y, picture)
    sheet = keyed(name)
    marks, _ = ndimage.label(ndimage.binary_dilation(sheet[..., 3] > 0, iterations=1), np.ones((3, 3)))
    found = []
    for i, (rows, columns) in enumerate(ndimage.find_objects(marks), start=1):
        part = np.where((marks[rows, columns] == i)[..., None], sheet[rows, columns], 0)
        if (part[..., 3] > 0).sum() >= SMALLEST:
            found.append((columns.start, rows.start, trimmed(part)))

    return sorted(found, key=lambda one: (one[1] // 40, one[0]))


def trimmed(part):
    solid = part[..., 3] > 0
    rows, columns = np.flatnonzero(solid.any(axis=1)), np.flatnonzero(solid.any(axis=0))

    return part[rows[0] : rows[-1] + 1, columns[0] : columns[-1] + 1]


def smaller(part, share):
    # whole painted pixels only, so its edges stay hard and its colours its own
    rows, columns = (max(1, round(size * share)) for size in part.shape[:2])
    down = ((np.arange(rows) + 0.5) * part.shape[0] / rows).astype(int)
    across = ((np.arange(columns) + 0.5) * part.shape[1] / columns).astype(int)

    return part[down][:, across]


def saved(part, path):
    Image.fromarray(part.astype(np.uint8), 'RGBA').save(path)
