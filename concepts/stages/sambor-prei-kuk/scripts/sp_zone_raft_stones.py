"""The dark red stones of the Old Moat's ruins, each given what the painting left out: sun along its upper edge, a
deeper foot, a crack with a lit lip across the bigger ones. And the ruins behind the far landing, stood back into the
light over the water so the steps the hero climbs read before them. Called by sp_zone_raft.py.
"""
import numpy as np
from scipy import ndimage

from sp_layers_west_kit import image, rgba

RED = [(40, 44, 54), (74, 48, 52), (108, 60, 52), (138, 78, 58), (178, 118, 78)]
# a stone smaller than this keeps its painting; one bigger than that is cracked
LEAST, BIG = 14, 44
AIR = np.array((150.0, 180.0, 186.0))


def red_stones(values, stone):
    red, green = values[..., 0], values[..., 1]
    found = stone & (red > green * 1.22) & (red > 58) & (red < 168)
    labels, count = ndimage.label(ndimage.binary_opening(found, np.ones((2, 2))))

    return [ndimage.binary_fill_holes(labels == number) for number in range(1, count + 1)]


def edged(values, part):
    """`part`: one stone. Its top row in the sun, half lit at its right end, the row under it and its foot in turn"""
    columns = np.nonzero(part.any(axis=0))[0]
    first, last = part.argmax(axis=0), part.shape[0] - 1 - part[::-1].argmax(axis=0)
    for i, x in enumerate(columns):
        sunny = i < len(columns) * 0.68
        values[first[x], x, :3] = RED[4 if sunny else 3]
        if last[x] - first[x] > 2:
            values[last[x], x, :3] = RED[1]
            if sunny and i % 5:
                values[first[x] + 1, x, :3] = RED[3]


def cracked(values, part, rng):
    rows, columns = np.nonzero(part)
    x = int(columns.min() + (columns.max() - columns.min()) * rng.uniform(0.35, 0.65))
    for y in range(rows.min(), rows.min() + max(3, round((rows.max() - rows.min()) * 0.8))):
        if part[y, x]:
            values[y, x, :3] = RED[0]
            if part[y, x + 1] and y % 2:
                values[y, x + 1, :3] = RED[3]

        x += int(rng.integers(-1, 2))


def lit_stones(picture, stone, seed=6):
    """`stone`: a mask of the masonry, without its openings"""
    values, rng = rgba(picture), np.random.default_rng(seed)
    for part in red_stones(values, stone):
        if part.sum() < LEAST:
            continue

        edged(values, part)
        if part.sum() > BIG:
            cracked(values, part, rng)

    return image(values)


def stood_back(picture, start, end, most=0.24):
    """paler and cooler from the column `start` on, by `most` from `end`, in four steps that end on ragged columns"""
    values = rgba(picture)
    ys, xs = np.mgrid[0:values.shape[0], 0:values.shape[1]]
    share = np.clip((xs + (ys // 5 * 7) % 23 - start) / (end - start), 0, 1)
    share = (np.ceil(share * 4) / 4 * most)[..., None]
    values[..., :3] = values[..., :3] * (1 - share) + AIR * share

    return image(values)
