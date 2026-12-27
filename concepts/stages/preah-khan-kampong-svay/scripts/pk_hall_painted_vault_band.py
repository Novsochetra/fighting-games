"""The carved band of the broken vault over the hall, out of `gal-landing` and `gal-landing-parts`: its two lengths with their
broken ends, the stones that sit on them, and between the two the length that comes loose, `gallery/roof-plug`."""
import numpy as np

from pk_hall_painted_fall_stones import KIND, KINDS, STONE
from pk_hall_painted_scene import OVER, in_colours, put, taken, tall

VAULT_AT = 112
# the carved band: its painting, box, first offset, how much of its light, and from each row on so many columns broken off its ends;
# at a few rows both lengths reach the loose one between them, or it would hang in the open air
BANDS = (
    ('a', (153, 43, 233, 55), VAULT_AT, 0.74, ((0, 2, 2), (2, 0, 0), (5, 1, 0), (6, 1, 2), (8, 3, 4), (10, 5, 4))),
    ('p', (147, 58, 195, 70), 224, 0.76, ((0, 1, 1), (1, 1, 0), (3, 0, 0), (4, 0, 1), (7, 2, 0), (10, 4, 2))),
)
BAND_ROW = 58
# the stones over it sit on it here and there, or the joint would be one ruled bar: first and past the last offset, and by how many
# rows their foot comes down
SITTING = ((112, 122, 1), (125, 130, 2), (134, 141, 2), (145, 148, 1), (154, 159, 1), (161, 168, 2), (175, 180, 2), (237, 243, 1), (246, 257, 2),
           (262, 268, 1))
PLUG_AT = (192, 56)
# the band goes on over the opening: the length that comes loose is what the painting has there
PLUG_BOX, PLUG_LIGHT = (88, 58, 120, 70), 0.7
PLUG_ENDS = ((0, 2, 4), (1, 1, 3), (2, 0, 2), (3, 0, 0), (7, 0, 1), (8, 1, 2), (10, 3, 3))
# a crack of the wine stone of the sheet, darker than this, and where it goes over the band
CRACK, DARKER, CRACK_AT = (74, 32, 86, 40), 30.5, (11, 3)
UNDER_IT = ((63, 71, 80, 75), ((71, 63, 79), (73, 65, 76), (74, 67, 73)), 6, 14)


def without_ends(piece, ends):
    for row, left, right in ends:
        piece[row:, :, 3] = 255
        piece[row:, :left, 3] = piece[row:, piece.shape[1] - right:, 3] = 0

    return piece


def band(letter, box, ends):
    piece = taken(letter, box)
    piece[..., STONE], piece[..., KIND] = 1, KINDS.index('brown')

    return without_ends(piece, ends)


def sat(on):
    """Of each column the last pixel of the stone over the band, once or twice more."""
    for first, past, lower in SITTING:
        for column in range(first, past):
            stones = np.flatnonzero(on[:OVER + BAND_ROW, column, STONE] > 0)
            on[stones[-1] + 1:stones[-1] + 1 + lower, column] = on[stones[-1], column]

    return on


def banded(on):
    for letter, box, column, light, ends in BANDS:
        put(on, band(letter, box, ends), column, BAND_ROW, light=light)

    return on


def plug():
    """Its place in the vault, on a layer of its own."""
    on, (column, row) = tall(), PLUG_AT
    down = BAND_ROW - row
    box, outline, left, under = UNDER_IT
    put(on, taken('p', box, rows=outline), column + left, row + under, 'rust', 0.6)
    put(on, band('p', PLUG_BOX, PLUG_ENDS), column, row + down, 'rust', PLUG_LIGHT)
    crack = taken('p', CRACK)
    crack[crack[..., 0] > DARKER, 3] = 0
    put(on, crack, column + CRACK_AT[0], row + down + CRACK_AT[1], 'rust', PLUG_LIGHT)

    return in_colours(on)[OVER + row:OVER + row + 18, column:column + 32]
