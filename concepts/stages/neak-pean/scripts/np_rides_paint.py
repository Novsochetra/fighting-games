"""How the rides' tall walls are put together from paintings: each picture on its own pixels, two of
them that share some courses evened in light where they meet, and joined along the joints between
whole stones. Nothing here paints: every pixel is the painter's, at most a little lighter or darker."""
import heapq

import numpy as np
from PIL import Image

from np_art import MISSION, painting

REWORK = MISSION / 'chatgpt/rework'
GREY = np.array((0.3, 0.59, 0.11))
# the drain's laterite is painted dry and brick red; under the ground it lies in the wet and the dark
WET, DULL = np.array((0.76, 0.86, 0.72)), 0.72


def whole(name, width, colours=40, keyed=False):
    """A painting of the rework folder as rows and columns of colour (with its alpha when `keyed`)."""
    values = np.asarray(painting(str(REWORK / f'{name}.png'), width=width, colours=colours, keyed=keyed))

    return values.copy() if keyed else values[..., :3].copy()


def wetted(stone):
    grey = (stone @ GREY)[..., None]

    return (grey + (stone - grey) * DULL) * WET


def cheapest_way(cost):
    """The way from the left edge to the right one over the cheapest pixels, up, down and across: a
    mask of what lies above it."""
    height, width = cost.shape
    away = np.full(cost.shape, np.inf)
    away[:, 0] = cost[:, 0]
    came = np.full((*cost.shape, 2), -1)
    heap = [(away[y, 0], y, 0) for y in range(height)]
    heapq.heapify(heap)
    while heap:
        length, y, x = heapq.heappop(heap)
        if x == width - 1:
            break

        for row, column in ((y, x + 1), (y + 1, x), (y - 1, x)):
            if 0 <= row < height and length + cost[row, column] < away[row, column]:
                away[row, column] = length + cost[row, column]
                came[row, column] = (y, x)
                heapq.heappush(heap, (away[row, column], row, column))

    lowest = np.full(width, -1)
    while x >= 0:
        lowest[x] = max(lowest[x], y)
        y, x = came[y, x]

    return np.arange(height)[:, None] <= lowest[None]


def smooth(line, reach):
    padded = np.pad(line, reach, mode='edge')

    return np.convolve(padded, np.ones(reach * 2 + 1) / (reach * 2 + 1), mode='valid')


def evened(upper, lower, shared, fades):
    """Both pictures brought to one light where they share `shared` rows, each half of the way, the
    change dying out over `fades` rows."""
    above, below = upper[-shared:].astype(float), lower[:shared].astype(float)
    ratio = np.stack([smooth(above[..., i].mean(0), 34) / np.maximum(smooth(below[..., i].mean(0), 34), 1) for i in range(3)], -1)
    half = np.sqrt(np.clip(ratio, 0.5, 2))
    share = np.clip((np.arange(len(upper)) - (len(upper) - shared - fades)) / fades, 0, 1)[:, None, None]
    first = upper * (1 / half[None]) ** share
    share = np.clip((shared + fades - np.arange(len(lower))) / fades, 0, 1)[:, None, None]

    return np.clip(first, 0, 255), np.clip(lower * half[None] ** share, 0, 255)


def stair_cost(above, below, steps, same):
    """Cheap along the dark joints of the upper picture (of both, where they are the `same` stones),
    dear through a stone; `steps` (a row for each stretch of columns) draws the way from course to
    course, so that it never runs level for long."""
    rows, columns = above.shape[:2]
    dark = (above @ GREY + below @ GREY) / 2 if same else above @ GREY * 0.8 + below @ GREY * 0.2
    apart = np.abs(above - below).sum(-1) / 3 * same
    wanted = np.repeat(np.array(steps), -(-columns // len(steps)))[:columns]

    return 1 + np.maximum(dark - 24, 0) * 0.9 + apart * 0.3 + np.abs(np.arange(rows)[:, None] - wanted[None]) * 0.35


def joined(upper, lower, shared, steps, fades=80, same=True):
    """`lower` under `upper` with `shared` rows of both to join them in, mostly the same stones twice."""
    upper, lower = evened(upper, lower, shared, fades)
    above, below = upper[-shared:], lower[:shared]
    kept = cheapest_way(stair_cost(above, below, steps, same))
    band = np.where(kept[..., None], above, below)

    return np.concatenate([upper[:-shared], band, lower[shared:]])


def lit_down(sheet, stops):
    """One slow change of light from top to foot: `stops` are (row, red, green, blue) factors."""
    rows = [stop[0] for stop in stops]
    gain = np.stack([np.interp(np.arange(len(sheet)), rows, [stop[i] for stop in stops]) for i in (1, 2, 3)], -1)

    return np.clip(sheet * gain[:, None], 0, 255)


def calmed(sheet, reach=26):
    """A pixel that hardly one of its eight neighbours is like takes the commonest colour round it:
    the grain of the painting goes together into clusters, its lines stay."""
    values = np.asarray(sheet).astype(float)
    padded = np.pad(values, ((1, 1), (1, 1), (0, 0)), mode='edge')
    height, width = values.shape[:2]
    around = [(y, x) for y in range(3) for x in range(3) if (y, x) != (1, 1)]
    near = np.stack([padded[y:y + height, x:x + width] for y, x in around])
    alone = (np.abs(near - values[None]).sum(-1) < reach).sum(0) < 2
    middle = np.median(near, 0)
    likest = np.abs(near - middle[None]).sum(-1).argmin(0)
    out = values.copy()
    out[alone] = np.take_along_axis(near, likest[None, ..., None], 0)[0][alone]

    return out


# what the painters' plum lines are turned to: a dark teal on stone, a dark brown on wood and rope
TEAL_INK, BROWN_INK = np.array((0.7, 0.95, 1.0)), np.array((1.3, 0.95, 0.72))


def deplumed(piece, light=1.0, ink=TEAL_INK):
    """`piece` (rgba) in `light`, its plum lines in `ink`."""
    red, green, blue = (piece[..., i].astype(int) for i in range(3))
    plum = (piece[..., 3] > 0) & (blue > green + 6) & (red > green + 6)
    grey = (piece[..., :3] @ GREY)[..., None]
    out = piece.astype(float)
    out[..., :3] = np.where(plum[..., None], grey * ink, out[..., :3] * light)

    return out


def brown_lined(picture):
    """A picture of wood and rope without plum in its lines."""
    values = deplumed(np.asarray(picture.convert('RGBA')), ink=BROWN_INK)

    return Image.fromarray(values.clip(0, 255).round().astype(np.uint8))
