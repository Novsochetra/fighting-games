"""A field of many small stones for the Cave's far wall: what `pd_kit_matter.cells` gives, but each pixel
only asks the stones laid near it, so a wall of thousands of them takes a second."""
import numpy as np

from pd_kit_matter import noise, seeds

# the stones a pixel asks: this many places of the bond up and down, and to either side
ROUND = [(down, across) for down in (-2, -1, 0, 1, 2) for across in (-2, -1, 0, 1, 2)]


def near_cells(size, stone, seed, sizes=0.22, warp=0.0):
    width, height = size
    down, across = max(1, round(height / stone[1])), max(1, round(width / stone[0]))
    down += down % 2
    y, x = np.mgrid[0:height, 0:width].astype(float)
    if warp:
        x, y = x + warp * noise(size, (8, 8), seed + 71), y + warp * noise(size, (8, 8), seed + 72)

    row, column = np.floor(y * down / height).astype(int), np.floor(x * across / width).astype(int)
    asked = np.stack([((row + dy) % down) * across + (column + dx) % across for dy, dx in ROUND], -1)
    spots, random = seeds(size, stone, seed)
    right = (x[..., None] - spots[asked, 0] + width / 2) % width - width / 2
    under = (y[..., None] - spots[asked, 1] + height / 2) % height - height / 2
    weight = random.uniform(1 - sizes, 1 + sizes, len(spots))
    far = np.hypot(right / stone[0], under / stone[1]) * 2 / weight[asked]
    order = np.argsort(far, axis=-1)[..., :3]
    first, second, third = np.moveaxis(np.take_along_axis(far, order, -1), -1, 0)
    gap = 1 / (1 / (second - first + 1e-6) + 0.55 / (third - first + 1e-6))
    pick = lambda field: np.take_along_axis(field, order[..., :1], -1)[..., 0]
    mine = pick(asked)
    place = np.dstack([pick(right) / stone[0], pick(under) / stone[1]]) * 2 / weight[mine][..., None]

    return dict(stone=mine, gap=gap * min(stone) / 2, place=place, count=len(spots), random=random)
