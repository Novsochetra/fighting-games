"""Each stone of Baray's Edge in a few firm tones of its own. Ageing gives every stone another tone, and the
sun and the wet fade over its rows, so one painted colour became a hundred: here a stone gets its own planes
back, and the lone pixels in them go."""
import numpy as np
from PIL import Image

import np_zone_edge_age as age
import np_zone_edge_stone as stones
from np_planes import calmed
from np_settle import firm, settled

# how near two tones of one stone, and of two stones, are to count as one
OWN, SHARED = 0.042, 0.014
# a speck: how many pixels it has at the most, and how near it is to what is round it
DRY, SOAKED = (2, 0.09), (6, 0.11)


def by_stone(pixels, labels, mask):
    order = np.argsort(labels[mask], kind='stable')
    spots, numbers = np.argwhere(mask)[order], labels[mask][order]
    for part in np.split(spots, np.flatnonzero(np.diff(numbers)) + 1):
        rows, columns = part.T
        colours, index, counts = np.unique(pixels[rows, columns, :3], axis=0, return_inverse=True, return_counts=True)
        pixels[rows, columns, :3] = colours[firm(colours, counts, OWN)][index.reshape(-1)]


def firmed(painted, aged, tide):
    """`painted` is the wall before its ageing, whose hues still tell stone from root; `tide` the first wet row."""
    mask, out = age.red_stone(painted), aged.copy()
    by_stone(out, age.stones_of(painted, stones.joined), mask)
    only = np.where(mask[..., None], out, 0).astype(np.uint8)
    out[mask] = np.asarray(settled(Image.fromarray(only), SHARED))[mask]

    for rows, (small, near) in ((slice(0, tide), DRY), (slice(tide, None), SOAKED)):
        calm = np.asarray(calmed(Image.fromarray(out[rows]), small, near))
        out[rows][mask[rows]] = calm[mask[rows]]

    return out
