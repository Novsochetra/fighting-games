"""What the open water throws up into the levee's hollow: the pale sky off the flood, wavering on the clay's
underside and on the inner sides of its two posts, and neither on the air between nor on what grows there. Four pictures of added
light for one spot, each alone a moment of it."""
import numpy as np

from pd_fx_shimmer import folds
from pd_zone_fields_day import ROAD, added
from pd_zone_fields_gloom import runs

SKY = np.array((206, 222, 214), float)
# the hollow with the clay round it (world columns, rows), and the row its water lies at
LEFT, RIGHT, TOP, WATER = 1184, 1288, 122, 184
# how far into the clay the light goes, from below and from the side
DEEP, ASIDE = 6, 4


def turned_to_water(solid):
    """Each pixel's share by how near under it the air is, or beside it: whole on the edge, none further in."""
    under = np.clip(1 - (runs(solid, 0, True) - 1) / DEEP, 0, 1)
    middle = solid.shape[1] // 2
    beside = np.hstack([runs(solid, 1, True)[:, :middle], runs(solid, 1, False)[:, middle:]])

    return np.maximum(under, np.clip(1 - (beside - 1) / ASIDE, 0, 1) * 0.8) * solid


def bounce(beat):
    box = ROAD[TOP:WATER, LEFT:RIGHT]
    solid = box[..., 3] > 200
    clay = box[..., 1].astype(int) < box[..., 0].astype(int) + 3
    share = turned_to_water(solid) * clay * (0.25 + 0.9 * folds(solid.shape, beat, 67, (8, 19)))
    level = np.round(np.clip(share, 0, 1) * 6) / 6

    return added(level[..., None] * SKY * (0.05 + 0.42 * box[..., :3].mean(-1, keepdims=True) / 255))


def bounce_pieces():
    print(f'bounce: middle {(LEFT + RIGHT) / 2 - 300}, first row {TOP}')

    return {f'fields-bounce-{beat}': bounce(beat) for beat in range(4)}
