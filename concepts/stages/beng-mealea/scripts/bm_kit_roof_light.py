"""The late sun on a stone roof. It rakes the ridge in amber, and a few rows down the slope the same
stone is grey-brown, then cool blue: three ramps, step for step as light as one another. A stone is on
one of them whole, by how far it lies under the walk line over it (`bands`), so the line between sun and
shade is a line of stones. The blue is the one of the gallery inside, whose stones it is laid against."""
import numpy as np

from bm_kit_matter import paint, ramp

GOLD = ramp('#1f2b38', '#4d4439', '#80623d', '#b38545', '#d8a54e', '#f0c462', '#fbdf8b', '#fff4c6')
BROWN = ramp('#1b2a38', '#38434a', '#5c5a53', '#80735f', '#a28d6b', '#c2a878', '#e0c791', '#f7e7b8')
BLUE = ramp('#14283d', '#1f3f5a', '#2f5975', '#44728f', '#648fa7', '#8fb0b9', '#bdcbbb', '#e8e0bb')
RAMPS = (GOLD, BROWN, BLUE)
SUNNY, WARM, COOL = 0, 1, 2
SHADE = (28, 52, 74)

# how many rows under the walk line the amber ends, and the brown
REACH = 13, 31


def surface(road):
    """The walk line over each column of the road."""
    out = np.zeros(road.width, int)
    for edge in reversed(road.tops()):
        out[edge.left:edge.right] = edge.y

    out[road.span:] = out[road.span - 1]

    return out


def bands(labels, top, seed):
    """The ramp of every stone: `top` is the walk line over each column."""
    height, width = labels.shape
    random = np.random.default_rng(seed)
    below = np.arange(height)[:, None] - top[None]
    names = labels - labels.min()
    count = np.bincount(names.ravel())
    middle = np.bincount(names.ravel(), below.ravel()) / np.maximum(count, 1)
    down = (middle + random.uniform(-3.5, 3.5, len(count)))[names]

    return np.where(down < REACH[0], SUNNY, np.where(down < REACH[1], WARM, COOL))


def painted(tones, band):
    """Tones on the ramp each pixel is on."""
    layers = np.stack([paint(tones, colours) for colours in RAMPS])

    return np.take_along_axis(layers, np.broadcast_to(band, tones.shape)[None, ..., None].astype(int), 0)[0]
