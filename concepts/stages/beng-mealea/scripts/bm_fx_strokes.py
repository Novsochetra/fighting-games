"""Light and smoke drawn as strokes: a path of close points, each with its own width and strength."""
import numpy as np


def stroke(size, x, y, half, bright):
    """The cover, 0 to 1, of a stroke through the points: soft at its rim, whole in its middle. `half` is
    half its width and `bright` its strength, for all of it or point by point."""
    width, height = size
    half, bright = np.broadcast_to(half, x.shape), np.broadcast_to(bright, x.shape)
    rows, columns = np.mgrid[0:height, 0:width]
    away = np.hypot(columns[..., None] - x, rows[..., None] - y)

    return (np.clip((half + 0.55 - away) / (half * 0.55 + 0.5), 0, 1) * bright).max(-1)


def walked(start, turns, step):
    """A path from `start` that heads each way of `turns` for one `step`: curls are turns that grow."""
    x = start[0] + np.cumsum(np.cos(turns)) * step
    y = start[1] - np.cumsum(np.sin(turns)) * step

    return x, y


def tapered(count, start=0.3, end=0.7):
    """0 to 1 to 0 along a stroke: thickest between `start` and `end` (shares of its length)."""
    along = (np.arange(count) + 0.5) / count

    return np.clip(np.minimum(along / start, (1 - along) / (1 - end)), 0, 1) ** 0.8
