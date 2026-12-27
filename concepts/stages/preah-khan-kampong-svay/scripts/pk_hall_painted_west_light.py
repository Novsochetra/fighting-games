"""The light on the hall left of the split tower, laid on its layers (`_west_stones`): the last sun
along the edges in the open, the small flame under the landing, and the dark of what the water wets."""
import numpy as np

from pk_hall_painted_fall_light import chance
from pk_hall_painted_fall_stones import KIND, LIGHT, STONE
from pk_hall_painted_west_stones import AIR, IN_THE_OPEN, UNDER_A_ROOF

# the last sun along the upper edge of what is walked on, which goes so many rows down a worn corner, and is dimmer where the
# stone is darker than so much of the rest
SUN, BEND, WORN = 61, 2, 0.97
# how unevenly the stones take the light of a flame, and by how many rows the mark of the water differs
UNEVEN, MARK = 0.12, 2


def crowned(layer, first=0, past=None, kind=IN_THE_OPEN):
    """What lies in the open: the last sun is one thin line along the upper edge of each stone, down to the bend of its corners,
    and dimmer where that is worn."""
    stone, light = layer[..., STONE] > 0, layer[..., LIGHT]
    over = stone & ~np.pad(layer[..., STONE] != AIR, ((1, 0), (0, 0)))[:-1]
    over[BEND:] = False
    over[:, :first] = False
    over[:, past or over.shape[1]:] = False
    worn = over & (light < np.median(light[over]) * WORN)
    layer[over, LIGHT], layer[over, KIND] = SUN, kind
    layer[worn, KIND] = UNDER_A_ROOF

    return layer


def facing_the_sun(layer, first, gone=()):
    """From this column on the last stones of a wall stand in the evening: a thin light on their upper and right edges, but where
    those are worn; `gone`: (column, row) where it is broken, or a whole edge would be one bright line."""
    stone, there = layer[..., STONE] > 0, np.pad(layer[..., STONE] != AIR, ((1, 0), (0, 1)))
    edge = stone & (~there[:-1, :-1] | ~there[1:, 1:])
    edge[:, :first] = False
    edge &= layer[..., LIGHT] >= np.median(layer[edge, LIGHT]) * WORN
    for column, row in gone:
        edge[row, column] = False
    layer[edge, LIGHT], layer[edge, KIND] = SUN, UNDER_A_ROOF

    return layer


def lit_from(layer, at, reaches):
    """The light of a small flame on the stones round it, in flat steps: (how far, times as light), the nearest first. Each stone
    takes it a little nearer or further."""
    rows, columns = np.mgrid[:layer.shape[0], :layer.shape[1]]
    far = np.hypot(columns - at[0], rows - at[1]) * (1 + chance(layer[..., STONE], 3) * UNEVEN)
    more = np.select([far < reach for reach, _light in reaches], [light for _reach, light in reaches], 1)
    layer[..., LIGHT] *= more

    return layer


def in_the_shade_of(layer, front, steps):
    """What lies behind the edge of `front` (where that is) is in its shade: (how many pixels from it, how much of the light is
    left), the nearest first; from above it falls twice as far."""
    left = np.ones(front.shape)
    for reach, light in steps[::-1]:
        near = [np.roll(front, (down, across), (0, 1)) for down in range(2 * reach + 1) for across in range(-reach, reach + 1)]
        left[np.any(near, 0)] = light
    layer[..., LIGHT] *= left

    return layer


def wetted(layer, steps):
    """What stands near the water is wet: `steps`: (row, how much of its light is left from there on). The mark the water leaves
    is on another row on every stone."""
    rows = np.arange(len(layer))[:, None] + np.round(chance(layer[..., STONE], 11) * MARK)
    layer[..., LIGHT] *= np.select([rows >= row for row, _left in steps[::-1]], [left for _row, left in steps[::-1]], 1)

    return layer
