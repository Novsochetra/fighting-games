"""A stone of the Ravine's painted rock given the planes of a broken block: its face in the sun, the side it
turns away in blue-teal steps along an arris that is nowhere straight, and a crack or two with a lit far edge.
"""
import numpy as np
from scipy import ndimage

from sp_layers_west_kit import image, rgba

# the turned side, from its deepest joint to where the sky still reaches it
AWAY = np.array([(26, 38, 50), (36, 54, 66), (48, 70, 82), (64, 88, 98), (86, 108, 112)], float)
JOINT, LIT = np.array([28, 38, 50], float), np.array([236, 186, 128], float)
GREY = np.array([0.3, 0.59, 0.11])


def wander(chance, long, reach, hold=(2, 5)):
    """an edge that steps aside every few rows and never more than `reach` from its line"""
    out, at = [], 0
    while len(out) < long:
        out += [at] * int(chance.integers(*hold))
        at = int(np.clip(at + chance.integers(-2, 3), -reach, reach))

    return np.array(out[:long])


def turned_away(solid, arris, chance):
    """`arris` is where the stone turns, as shares of its width at its top and at its foot"""
    rows, columns = np.nonzero(solid)
    top, foot, left, right = rows.min(), rows.max(), columns.min(), columns.max()
    down = np.clip((np.arange(solid.shape[0]) - top) / max(1, foot - top), 0, 1)
    edge = left + (right - left) * (arris[0] + (arris[1] - arris[0]) * down)

    return solid & (np.arange(solid.shape[1])[None] >= np.round(edge + wander(chance, len(edge), 2))[:, None])


def crack(values, inside, start, chance):
    """down from the stone's top at `start` (a share of its width, then how long, of its height), a pixel
    aside now and then"""
    columns = np.nonzero(inside.any(axis=0))[0]
    x = int(columns.min() + np.ptp(columns) * start[0])
    y = int(inside[:, x].argmax())
    lean = chance.choice((-1, 1))
    for step in range(int(inside.any(axis=1).sum() * start[1])):
        if not (0 <= y + step < inside.shape[0] and 0 < x < inside.shape[1] - 1 and inside[y + step, x]):
            return

        values[y + step, x, :3] = JOINT
        if inside[y + step, x + 1] and step % 4:
            values[y + step, x + 1, :3] = values[y + step, x + 1, :3] * 0.45 + LIT * 0.55

        x += int(lean) if chance.random() < 0.42 else 0
        lean = -lean if chance.random() < 0.16 else lean


# the share of a stone's height that lies in the shade of its foot
FOOT = 0.24


def planed(picture, seed, arris=(0.86, 0.52), cracks=((0.42, 0.5),)):
    """the stone's own light and dark stay its form: they only change colour past the arris and low on its foot"""
    chance = np.random.default_rng(seed)
    values = rgba(picture)
    solid = values[..., 3] > 0
    inside = ndimage.binary_erosion(solid, np.ones((3, 3)))

    light = values[..., :3] @ GREY
    away = turned_away(solid, arris, chance)
    rows = np.nonzero(solid)[0]
    low = rows.max() - np.ptp(rows) * FOOT + wander(chance, solid.shape[1], 3, (2, 6))

    steps = np.clip(np.digitize(light, (46, 82, 118, 158)), 0, 4)
    under = solid & ~away & (np.arange(solid.shape[0])[:, None] > low[None])
    values[under, :3] = values[under, :3] * 0.62 + AWAY[1] * 0.3

    # the turned side has its own steps, darker toward its far edge and its foot
    depth = (np.arange(solid.shape[0])[:, None] > low[None]).astype(int)
    values[away, :3] = AWAY[np.clip(steps - depth, 0, 4)][away]
    for start in cracks:
        crack(values, inside, start, chance)

    return image(values)
