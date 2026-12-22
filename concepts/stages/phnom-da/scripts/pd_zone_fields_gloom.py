"""The dark side of the washed-out clay: the last pixels over every underside, the side of a post turned
from the light, and what of a post stands right under its slab. Two flat steps of umber over the road's
own pixels, their edges as broken as the clods they lie on; grass and roots stay as light as they are."""
import numpy as np

from pd_kit_matter import noise
from pd_zone_fields_day import ROAD
from pd_zone_fields_spec import FOOT, surfaces, undersides
from pd_zone_fields_tools import blank, picture

UMBER = (28, 21, 18)
FAINT, DEEP = 0.34, 0.56
# each stretch's first and last world column
STRETCHES = {'dike': (352, 624), 'road': (704, 880), 'levee': (1056, 1456)}
# what is no clay: the sandbags of the arch's pier (columns, rows)
SPARED = ((1150, 1186, 146, 216),)
# how far under the turf the shade may begin
TURF = 11
FAR = 99


def runs(solid, axis, reverse):
    """How many solid pixels there are from each to the end of its run along an axis; `FAR` where the run
    goes on past the picture."""
    cells = np.moveaxis(solid, axis, 0)
    cells = cells[::-1] if reverse else cells
    out = np.zeros(cells.shape, int)
    count = np.full(cells.shape[1:], FAR)
    for i, line in enumerate(cells):
        count = np.where(line, np.minimum(count + 1, FAR), 0)
        out[i] = count

    return np.moveaxis(out[::-1] if reverse else out, 0, axis)


def massive(solid):
    """Clay, not a root or a stalk before the air."""
    wide = np.minimum(runs(solid, 1, False), FAR) + np.minimum(runs(solid, 1, True), FAR)
    tall = np.minimum(runs(solid, 0, False), FAR) + np.minimum(runs(solid, 0, True), FAR)

    return solid & (wide > 6) & (tall > 4)


def under_slab(first, last):
    """How far each row lies under the slab beside a post, column by column."""
    clay = undersides(first, last)
    near = np.full(last - first, -FAR)
    for x in np.flatnonzero(clay >= FOOT):
        beside = clay[max(0, x - 22):x + 23]
        beside = beside[beside < FOOT]
        if len(beside):
            near[x] = beside.max()

    return np.arange(FOOT)[:, None] - near[None]


def gloom(name):
    first, last = STRETCHES[name]
    road = ROAD[:, first:last]
    solid = road[..., 3] > 200
    red, green = road[..., 0].astype(int), road[..., 1].astype(int)
    clay = massive(solid) & (green < red + 3)
    size = (last - first, FOOT)
    clods = noise(size, (6, 4), 610) * 2.6 + noise(size, (2, 2), 611) * 0.7
    below = runs(solid, 0, True) + clods
    right = runs(solid, 1, True) + clods * 0.7
    slab = under_slab(first, last) + clods
    level = np.zeros(solid.shape)
    level[(below < 10) | (right < 6.5) | ((slab > -7) & (slab < 9))] = FAINT
    level[(below < 4.6) | (right < 2.4)] = DEEP
    rows, columns = np.mgrid[0:FOOT, first:last]
    level[rows < surfaces(first, last)[None] + TURF + clods] = 0
    for left, end, top, foot in SPARED:
        level[(columns >= left) & (columns < end) & (rows >= top) & (rows < foot)] = 0
    out = blank(*size)
    out[..., :3] = UMBER
    out[..., 3] = (level * clay * 255).round()
    out[out[..., 3] == 0] = 0
    top = int(np.flatnonzero(out[..., 3].any(1))[0])
    print(f'gloom {name}: middle {(first + last) / 2 - 300}, first row {top}')

    return picture(out[top:])


def gloom_pieces():
    return {f'fields-gloom-{name}': gloom(name) for name in STRETCHES}
