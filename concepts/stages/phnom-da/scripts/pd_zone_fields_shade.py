"""The shade the washed-out dikes throw: on what is seen through each hollow, deepest right under the clay
and behind each post, and on the flood before it, where the slab's shadow lies and each post's picture
breaks up in the water. One picture for each stretch of dike, laid at its own place in the world."""
import numpy as np

from pd_kit_matter import noise
from pd_zone_fields_spec import FOOT, ROAD, in_water, surfaces, undersides
from pd_zone_fields_tools import blank, picture

SHADE, WET = (34, 37, 26), (48, 39, 24)
# each stretch's first and last world column
STRETCHES = {'dike': (352, 624), 'road': (704, 880), 'levee': (1056, 1456)}
# how far under the clay each step of the shade reaches, and how strong it is
STEPS = ((6, 0.56), (11, 0.44), (17, 0.32), (24, 0.2), (32, 0.1))
WATERLINE = ROAD + 8


def smoothed(rows, reach=6):
    padded = np.pad(rows.astype(float), reach, 'edge')

    return np.convolve(padded, np.ones(2 * reach + 1) / (2 * reach + 1), 'valid')


def lattice(size, cells, seed):
    width, height = size

    return noise((max(width, 32), max(height, 32)), cells, seed)[:height, :width]


def open_side(first, last, clay, reach=28):
    """Under a slab that ends in the open, over lower ground, the day comes in from its end: how much of
    the shade it takes there, column by column."""
    walk = surfaces(first, last)
    ends = np.flatnonzero((clay[:-1] < FOOT) & (walk[1:] > clay[:-1]))
    out = np.zeros(last - first)
    for end in ends:
        for step in range(min(reach, end + 1)):
            out[end - step] = max(out[end - step], (reach - step) * 1.4)

    return out


def under(first, last, seed):
    """Seen through the hollows: from its first row, the highest underside's, down to the waterline."""
    clay = undersides(first, last)
    open_ = clay < FOOT
    top = clay[open_].min()
    width, height = last - first, WATERLINE + 4 - top
    rows = np.arange(height)[:, None] + top
    ceiling = smoothed(np.where(open_, clay, clay[open_].mean()))
    # the light comes from the left: right of a post lies its shade
    after = np.zeros(width)
    for x in range(1, width):
        after[x] = 9 if not open_[x - 1] and open_[x] else max(0, after[x - 1] - 0.7)
    deep = rows - ceiling[None] - after[None] + open_side(first, last, clay)[None] + lattice((width, height), (7, 3), seed) * 2.4
    alpha = np.zeros((height, width))
    for reach, share in reversed(STEPS):
        alpha[deep < reach] = share
    alpha[(rows < clay[None] - 4) | ~open_[None].repeat(height, 0)] = 0
    out = blank(width, height)
    out[..., :3] = SHADE
    out[..., 3] = (alpha * 255).round().astype(np.uint8)
    out[out[..., 3] == 0] = 0

    return picture(out), top


def on_water(first, last, seed, beat, tall=20):
    """On the flood before the dike, from its line down: the slab's shade, and darker under each post its
    own picture; both let go in level strokes that lengthen and part as the water moves."""
    walk = surfaces(first, last)
    width = last - first
    post = smoothed(in_water(first, last).astype(float), 3)
    slab = smoothed((walk < ROAD - 24).astype(float), 5)
    rows = np.arange(tall)[:, None]
    ripple = np.stack([np.roll(lattice((width, tall), (11, 1.3), seed)[row], (beat if row % 2 else -beat)) for row in range(tall)])
    # each post's picture wavers from row to row
    post = np.stack([np.roll(post, round(np.sin(row * 1.1 + beat * 1.5 + seed) * (0.6 + row * 0.16))) for row in range(tall)])
    reach = 7 + 6 * slab[None] + 6 * post
    share = (0.3 * slab[None] + 0.26 * post) * (rows + ripple * 5 < reach) * np.where(rows > reach * 0.55, 0.62, 1)
    out = blank(width, tall)
    out[..., :3] = WET
    out[..., 3] = (np.round(np.clip(share, 0, 1) * 8) / 8 * 255).astype(np.uint8)
    out[out[..., 3] == 0] = 0

    return picture(out)


def shade_pieces():
    out = {}
    for i, (name, (first, last)) in enumerate(STRETCHES.items()):
        out[f'fields-under-{name}'], top = under(first, last, 520 + i)
        print(f'fields-under-{name}: world {first} to {last}, its first row {top}')
        out.update({f'fields-wet-{name}-{beat}': on_water(first, last, 540 + i, (0, 1, 2, 1)[beat]) for beat in range(4)})

    return out
