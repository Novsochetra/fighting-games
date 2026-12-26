"""The stone horse that saved the drowning, out in the lake: the smaller of the two old statues of
`chatgpt/rework/il-horse` (the Pools have the larger), on its broken plinth, in one piece. Its stone is brown ochre, darker
and warmer than the sanctuary's honey, with a little of the lake's air before it.
"""
import numpy as np

from np_art import pieces
from np_even import even
from np_zone_island_kit import aired, blank, picture_of, still, unplummed, values_of

# the painting's 1536 columns at the size that makes him 50 wide
ACROSS = 126
# less red than he is painted, and the air
OCHRE, HAZE, AIR = np.array([0.95, 1.09, 0.98]), 0.2, (172, 204, 196)
# rows of his plinth that lie under the water
DROWNED = 3


def horse():
    statue = pieces(even('il-horse', ACROSS), smallest=100)[1]
    values = values_of(unplummed(statue))
    values[..., :3] *= OCHRE

    return aired(picture_of(values[:-DROWNED]), HAZE, AIR)


def in_water(piece, beat):
    """His reflection and the foam round his foot, on one of the lake's four beats."""
    out = blank(piece.width + 8, piece.height // 2 + 3)
    out.alpha_composite(still(piece, 0.5), (4 + (0, 1, 0, -1)[beat], 1))
    values = values_of(out)
    for x, long in ((4, 6), (25, 9), (42, 5)):
        values[0, x + beat % 2:x + long + (beat + 1) % 3] = (206, 224, 214, 180)

    return picture_of(values)
