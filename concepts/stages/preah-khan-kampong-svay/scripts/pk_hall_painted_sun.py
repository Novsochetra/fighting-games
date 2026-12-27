"""The low sun of `gal-far`, as light that lies on the open sky of the evening behind the split of the tower."""
import numpy as np

from pk_wall_painted_cut import painting

FAR = 'gal-far'
# its middle in `gal-far` and here on the painting's columns and the game's rows, how far its light goes to the side and up, in
# how many steps, and its colour
SUN_THERE, SUN, REACH, RINGS, SUN_LIGHT = (245, 107), (247, 102), (66, 40), 12, (0.62, 1.35, 2)
# the columns of `gal-far` that have nothing of it; no light is more than this
NO_SUN, MOST = (300, 330), (255, 194, 66)


def sunlight():
    """What the sun of `gal-far` adds to the sky round it, ring by ring from its middle, so that the tree before it is not in
    it."""
    art, (x, y), (wide, high) = painting(FAR), SUN_THERE, REACH
    rows, columns = np.mgrid[y - high // 2:y + 6, x - wide:x + wide + 1]
    ring = (np.hypot((columns - x) / wide, (rows - y) / high) * RINGS).astype(int)
    adds = art[rows, columns] - np.median(art[rows[:, 0]][:, slice(*NO_SUN)], 1, keepdims=True)
    lit = adds[..., 0] > 0
    rings = [np.percentile(adds[lit & (ring == i)], 75, axis=0) for i in range(1, RINGS)]

    return np.minimum.accumulate([rings[0], *rings]) * SUN_LIGHT


def around_the_sun(rows, columns):
    """What it adds at these rows of the game and columns of the painting."""
    (x, y), (wide, high) = SUN, REACH
    far = np.hypot((columns - x) / wide, (np.minimum(rows, y) - y) / high) * RINGS

    return np.stack([np.interp(far, range(RINGS + 1), [*channel, 0]) for channel in sunlight().T], 2)
