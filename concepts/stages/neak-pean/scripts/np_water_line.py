"""Where the water stands, told by as little as can be, both cut from paintings:

    [look-]clear-line-0..3    384 x 16  the open line on row 8: here and there a stroke of light, of the
                                        net under the surface of `i-deep`
    [look-]clear-meets-0..3   384 x 16  against stone and wood: a dark wet band and a few pixels of foam,
                                        after the line at the wall's foot of `d-chamber`

Column by column the line stands `stands()` rows under row 8, and so does the water before the road
(np_water_front.py): nowhere is it ruled from one side of the screen to the other.
"""
from functools import lru_cache

import numpy as np

from np_art import painting
from np_small_cut import REWORK
from np_water_looks import LOOKS
from np_water_ring import light_of
from np_water_tools import FRAMES, long_runs, picture, wavy

WIDTH, TALL, LINE = 384, 16, 8
# the rows of the painted net of light in its two looks, and how much lighter than the water a stroke is
NET, NET_ROWS, KEPT = (44, 142), 4, 46
# how much of the sky the water gives back, open and against a wall
SHINE = {'conduit': (0.4, 0.42), 'well': (0.4, 0.42), 'pools': (0.55, 0.6)}
CREAM = np.array([226, 230, 200], float)
# the painted waterline: its rows in the chamber
WALL_LINE = slice(303, 309)


@lru_cache
def chamber_line():
    """The painter's own line at a wall: the row it lies on, column by column, and how light it is."""
    pixels = np.asarray(painting(str(REWORK / 'd-chamber.png'), width=256, colours=40, keyed=False)).astype(float)
    light = light_of(pixels[WALL_LINE, :, :3])
    light -= np.median(light, axis=1, keepdims=True)
    wide = np.concatenate([light, light[:, ::-1]], axis=1)[:, :WIDTH]

    return wide.argmax(0), np.clip(wide.max(0) / 110, 0, 1)


def level_runs(rows, least):
    """The rows without steps shorter than `least` columns, first and last alike."""
    out = np.asarray(rows, int).copy()
    start = 0
    for x in range(1, len(out)):
        if out[x] != out[x - 1]:
            if x - start < least:
                out[start:x] = out[start - 1]

            start = x

    return out


@lru_cache
def stands():
    """0 to 2 rows: the painter's own long steps, with short ones of a ripple in them."""
    rows, _ = chamber_line()
    calm = np.array([np.median(np.take(rows, range(x - 9, x + 10), mode='wrap')) for x in range(WIDTH)])
    ripple = np.round(wavy((1, WIDTH), 15, 1, 95)[0] * 1.5)

    return level_runs(np.clip(calm - calm.min() + ripple, 0, 2), 5)


def start_of(look):
    return '' if look == 'causeway' else f'{look}-'


def under(look):
    return np.array(LOOKS[look]['body'][0][1], float)


def open_line(look, frame):
    """A stroke of the net in a few places, the others dark."""
    pixels = np.asarray(painting(str(REWORK / 'i-deep.png'), width=WIDTH, colours=32)).astype(float)
    top = NET[frame // 2]
    light = light_of(pixels[top : top + NET_ROWS + 3, :, :3])
    light -= np.median(light)

    lies = wavy((1, WIDTH), 30, 1, 91)[0] + 0.2 * wavy((1, WIDTH), 24, 1, 92 + frame)[0]
    lit = long_runs((light > KEPT) & (lies > 0.62), 3)
    share = np.clip(light / 150, 0, 1)[..., None] * SHINE.get(look, (0.72,))[0]

    out = np.zeros((TALL, WIDTH, 4))
    for x in range(WIDTH):
        row = LINE + stands()[x]
        out[row : row + NET_ROWS, x, :3] = (under(look) + (CREAM - under(look)) * share)[1 : 1 + NET_ROWS, x]
        out[row : row + NET_ROWS, x, 3] = lit[1 : 1 + NET_ROWS, x] * 255

    return picture(out)


def meeting_line(look, frame):
    """The wet band is one to three rows deep and breaks off here and there; its foam comes in crumbs."""
    thick = np.clip(np.round(1.6 + wavy((1, WIDTH), 23, 1, 96)[0] * 1.3), stands(), 3).astype(int)
    _, light = chamber_line()
    lies = wavy((1, WIDTH), 13, 1, 97)[0] + 0.2 * wavy((1, WIDTH), 11, 1, 98 + frame)[0]
    foam = long_runs((light > 0.24) & (lies > 0.78), 2)[0]

    out = np.zeros((TALL, WIDTH, 4))
    dark = np.array(LOOKS[look]['body'][3][1], float)
    shine = SHINE.get(look, (0, 0.74))[1]
    for x in range(WIDTH):
        row = LINE + stands()[x]
        out[row - thick[x] : row, x] = (*dark, 118)
        out[row, x] = (*dark, 150)
        if foam[x]:
            out[row, x] = (*(under(look) + (CREAM - under(look)) * shine * (0.55 + 0.45 * light[x])), 255)

    return picture(out)


def build():
    out = {}
    for look in LOOKS:
        for frame in range(FRAMES):
            out[f'{start_of(look)}clear-line-{frame}'] = open_line(look, frame)
            out[f'{start_of(look)}clear-meets-{frame}'] = meeting_line(look, frame)

    return out
