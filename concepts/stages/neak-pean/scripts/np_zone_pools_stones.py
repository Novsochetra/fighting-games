"""The Four Pools' holy stones, each whole and flat from the side: the round sanctuary between its two
nagas, the stone horse lying on its plinth, and the small tiered chapel over the vault.
"""
import numpy as np

from np_art import MISSION, graded, painting, pieces, trimmed
from np_even import even
from np_layers_temple_kit import image, light_of, pixels

REWORK = MISSION / 'chatgpt/rework'
CHAPEL_TONE = (0.93, 0.98, 0.85)
# the few pixels of the candle's flame, too small to come through the cut: (column, row) and its light
EDGE, HEART, CORE = (226, 142, 60), (250, 206, 104), (255, 246, 200)
FLAME = {(25, 70): EDGE, (25, 71): HEART, (24, 72): EDGE, (25, 72): CORE, (26, 72): EDGE, (25, 73): CORE}
# the sanctuary's trees and moss, dark, in the light, and on their lit rims
LEAF_LIGHT, LEAVES = (30, 110, 190), [(44, 50, 34), (112, 116, 66), (156, 154, 94)]


def chapel(width=139):
    """Seen from the front, its one candle in the door: honey-grey stone a step darker than the road's lit kerb."""
    whole = trimmed(painting(REWORK / 'o-chapel.png', width=width, colours=40))
    values = pixels(graded(whole, multiply=CHAPEL_TONE, saturation=0.84))
    values = old_leaves(values, whole)
    for (column, row), light in FLAME.items():
        values[row, column, :3] = light

    return image(values)


def temple(width=219):
    """The round sanctuary of the lake with its fourteen cobras, seen from the pools: its old sandstone, its leaves long dry."""
    whole = trimmed(even('il-nagas', width))
    values = pixels(graded(whole, multiply=(0.96, 1.02, 0.94), saturation=0.78))

    return image(old_leaves(values, whole))


def old_leaves(values, whole):
    """What the painter made green, in the olive of old leaves."""
    red, green, blue = (pixels(whole)[..., i].astype(int) for i in range(3))
    leaves = (green > red * 0.94) & (green - blue > 30) & (values[..., 3] > 0)
    values[leaves, :3] = olive(light_of(pixels(whole)[leaves].astype(float)))

    return values


def olive(light):
    """Old leaves as light as the painter's green ones."""
    return np.stack([np.interp(light, LEAF_LIGHT, tones) for tones in zip(*LEAVES)], -1).round().astype(np.uint8)


def horse(width=141):
    """The larger of the two painted statues, its plinth as wide as the camp's kerb can carry: the ochre of
    the paintings a step nearer to the kerb's honey, its garland of marigolds long dry."""
    whole = pieces(painting(REWORK / 'il-horse.png', width=width, colours=40))[0]
    stone = pixels(graded(whole, multiply=(1.02, 1.1, 0.95), saturation=0.75))
    dry = pixels(graded(whole, multiply=(0.86, 0.98, 0.8), saturation=0.7))
    red, _, blue = (pixels(whole)[..., i].astype(int) for i in range(3))
    garland = red - blue > 125
    stone[garland] = dry[garland]

    return image(stone)
