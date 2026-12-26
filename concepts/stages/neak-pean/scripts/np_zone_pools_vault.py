"""The vault under the first chapel, the right of `o-pit`: worn ring stones, one cracked and one slipped,
and a brick wall at its back with a ledge of candles. It is built into the wall: its outer edge is the wall's
own mortar, open where a ring stone runs into the bricks beside it.
"""
import numpy as np

from np_layers_temple_kit import image, light_of, pixels
from np_pools_paint import stonework, things
from np_rides_edges import beside_clear

# darker than this is the painter's outline; it becomes mortar, and a shade lighter where the day falls on it
INK, MORTAR, LIT = 40, (52, 38, 30), (72, 54, 41)
# ring stones without a line round them: where on the picture, (first column, first row, last column, last row)
RUNS_IN = ((3, 21, 14, 41), (0, 62, 5, 74), (30, 0, 44, 9), (80, 12, 93, 27))


def bedded(piece):
    """The arch without a sticker's edge."""
    values = pixels(piece)
    edge = beside_clear(np.pad(values[..., 3] > 0, 1))[1:-1, 1:-1]
    ink = edge & (light_of(values.astype(float)) < INK)
    rows, columns = np.indices(ink.shape)
    values[ink, :3] = np.where((rows + columns < 70)[..., None], LIT, MORTAR)[ink]
    for left, top, right, foot in RUNS_IN:
        inside = (slice(top, foot + 1), slice(left, right + 1))
        values[inside][ink[inside]] = 0

    return image(values)


def layers():
    return {'dress/pool-vault': bedded(stonework(things('o-pit', 256, 40)[1]))}
