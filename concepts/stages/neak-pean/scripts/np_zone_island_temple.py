"""The round sanctuary on its island between its two serpents, `chatgpt/rework/il-nagas` on the painting's own
squares (np_even.py), in one piece: nothing of it is moved or redrawn. A little more honey in the light of its stone,
which is the noon's, and the air of the lake before it: thin at the crown, thicker toward its foot, where the
False Naga stands before it. In its door burns one small lamp. Rows are the screen's.
"""
import numpy as np

from np_art import trimmed
from np_even import even
from np_zone_island_kit import picture_of, unplummed, values_of

# the painting's 1536 columns, 7 to a pixel
ACROSS = 219
# the column of the crown's middle on the screen, the same in the piece, and the row the lake cuts the island at
MIDDLE, CROWN, SHORE = 236, 107, 130
PAVING = 136
DOOR = (slice(45, 66), slice(101, 112))
# rows of the painting that lie under the water: its dark foot line
DROWNED = 1
# what the noon makes of the painter's stone: a lighter middle, and more yellow than red
SUN, OPEN = np.array([1.0, 1.045, 1.0]), 0.88
# the lake's air, and how much of it lies on each row of the piece
AIR, HAZE = (164, 200, 184), ((0, 0.07), (54, 0.1), (82, 0.16), (122, 0.2))


def noon(values):
    """Alpha stays as it is."""
    values[..., :3] = 255 * (values[..., :3] / 255) ** OPEN * SUN

    return np.clip(values, 0, 255)


def sanctuary():
    values = noon(values_of(unplummed(trimmed(even('il-nagas', ACROSS)))))
    rows = np.arange(len(values))
    share = np.round(np.interp(rows, *zip(*HAZE)) * 24)[:, None, None] / 24
    values[..., :3] += (np.array(AIR, float) - values[..., :3]) * share
    values[DOOR] = lamplit(values[DOOR])

    return picture_of(values)


def lamplit(room):
    """The flame of a small lamp on the floor of the dark room, and its light on the painted dark."""
    tall, wide = room.shape[:2]
    rows, columns = np.mgrid[0:tall, 0:wide]
    away = np.hypot(columns - wide / 2 + 0.5, rows - tall + 5)
    out = room.copy()
    for reach, share, colour in ((9, 0.3, (150, 84, 44)), (5, 0.55, (206, 126, 58)), (2.6, 0.9, (250, 196, 104))):
        lit = away < reach
        out[lit, :3] += (np.array(colour, float) - out[lit, :3]) * share

    out[tall - 7:tall - 4, wide // 2 - 1:wide // 2 + 1, :3] = (255, 246, 204)

    return out


def left_of(piece):
    """The column its left edge stands at for its crown to stand over MIDDLE."""
    return MIDDLE - CROWN


def door_in(piece, pad):
    """The door's rows and columns in the layer the piece lies on."""
    top, left = SHORE + DROWNED - piece.height, pad + left_of(piece)
    rows, columns = DOOR

    return slice(top + rows.start, top + rows.stop), slice(left + columns.start, left + columns.stop)
