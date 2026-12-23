"""Her head tipped a few degrees to one side: whole rows and columns of it are slid along each other, so every pixel
of the painter's is kept and none is drawn twice, and her lines stay a pixel thick."""
import numpy as np

from bm_ap_inks import CLEAR


def slid(grid, by):
    """Every row so many pixels along."""
    out = np.full(grid.shape, CLEAR)
    wide = grid.shape[1]
    for y, step in enumerate(np.round(by).astype(int)):
        part = grid[y, max(-step, 0) : wide - max(step, 0)]
        out[y, max(step, 0) : max(step, 0) + len(part)] = part

    return out


def tilted(grid, middle, degrees):
    """Clockwise about the middle of her face."""
    way = np.radians(degrees)
    down, along = (np.arange(size) - at for size, at in zip(grid.shape, middle[::-1]))
    aside = slid(grid, -np.tan(way / 2) * down)

    return slid(slid(aside.T, np.sin(way) * along).T, -np.tan(way / 2) * down)


def turned(points, degrees):
    """Where the spots of an untilted head lie on it, measured from the middle of her face."""
    way = np.radians(degrees)

    return points @ np.array([(np.cos(way), np.sin(way)), (-np.sin(way), np.cos(way))])
