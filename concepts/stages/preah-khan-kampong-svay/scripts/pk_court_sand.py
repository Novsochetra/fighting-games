"""The blown sand in the joints of the court's wall: found on the painter's slabs and given three clean tones."""
import numpy as np

from pk_sheet import cut, light, solid
from pk_sheet_stones import is_dark

# rows of sand and air kept over a slab
AIR = 9
# blown sand from its sunny side to its shaded one
SAND = np.array([[255.0, 210.0, 122.0], [244.0, 182.0, 90.0], [194.0, 133.0, 60.0]])


def is_sand(values):
    """Blown sand, which is a deeper yellow than any lit stone."""
    red, green, blue = (values[..., i] for i in range(3))

    return solid(values) & (red > 212) & (blue < red * 0.42) & (green > red * 0.5)


def settled(values, floor):
    """The painter's sand in three clean tones with no red speck in it, its right slopes in the sun. Whatever lies
    over row `floor` is sand; under it only what spills down from there."""
    out = values.copy()
    chips = is_sand(values)
    sand = np.zeros_like(solid(values))
    sand[:floor] = solid(values)[:floor]
    for y in range(floor, len(values)):
        above = sand[y - 1] | np.roll(sand[y - 1], 1) | np.roll(sand[y - 1], -1)
        sand[y] = above & is_sand(values)[y]
    tall = sand[:floor].sum(0)
    falls = tall >= np.roll(tall, -1)
    top = sand & ~np.roll(sand, 1, 0)
    deep = sand & (calmed(values, sand) < 172)
    out[chips & ~sand, :3] *= [0.96, 1, 1.45]
    out[sand, :3] = SAND[1]
    out[deep, :3] = SAND[2]
    out[top & falls[None], :3] = SAND[0]
    under = np.roll(top, 1, 0) & sand & falls[None] & ~deep
    out[under, :3] = SAND[0]

    return out


def calmed(values, mask):
    """How light each masked pixel is among those beside it, so one odd pixel does not count."""
    tone = np.where(mask, light(values), np.nan)
    around = np.stack([np.roll(tone, (down, across), (0, 1)) for down in (-1, 0, 1) for across in (-1, 0, 1)])
    around[:, ~mask] = 0

    return np.nanmedian(around, axis=0)


def drift_of(values, walk, span):
    """The painter's sand alone, down to the line it lies on, to lie in the joints of the wall."""
    low, high = span
    part = cut(values, (low, walk - AIR, high, walk))
    part[AIR - 1][is_dark(part[AIR - 1])] = 0
    sand = settled(part, AIR)

    return sand[np.flatnonzero(solid(sand).any(1)).min():]
