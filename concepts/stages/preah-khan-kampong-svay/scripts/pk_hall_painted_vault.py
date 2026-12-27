"""The broken vault over the hall, `gallery/vault`, and the length of its carved band that comes loose, `gallery/roof-plug`
(`_vault_band`). The vault is laid with the last of the near masonry he falls past (`_fall_foot`), whose lowest blocks come down into
its first course: what lies over the hall's first row is of the picture of the way down (`_fall`), the rest is the vault. Its torn
left end is that of `gal-landing`, the rest the sheet's, `gal-landing-parts`. Its lowest stones hang on the undersides of
`GALLERY_VAULT`; between 192 and 224 it is open for the stone that falls.

    ~/flux3-env/bin/python pk_hall_painted_vault.py
"""
from functools import cache

import numpy as np

from pk_hall_painted_fall_foot import FIRST as FOOT
from pk_hall_painted_fall_foot import RIMMED, near
from pk_hall_painted_fall_lay import JOINT, RIM, single
from pk_hall_painted_fall_stones import LIGHT, STONE
from pk_hall_painted_keep import kept
from pk_hall_painted_scene import FIRST, NOBODYS, OVER, dark, in_colours, put, stone_of, taken, tall
from pk_hall_painted_vault_band import PLUG_AT, VAULT_AT, banded, plug, sat
from pk_hall_painted_west_light import facing_the_sun
from pk_hall_painted_west_stones import AIR, TOP, as_painted, joined, laid, lay_stone

PAST, LAST = 302, 90
# the lowest block of the near masonry at the tear: its number there, rows higher, how much of its light. The two beside it are too
# low to come down into the vault; whole stones of the plain wall lie there: (number, kind, lightness, column, row)
BLOCK, TOO_LOW = (40, 3, 0.95), (41, 42)
BLOCKS = ((84, 'wine', 22, 173, -21), (5, 'umber', 25, 237, -18))
# where no block of it is any more: columns, and from which row up
TORN_OFF = np.s_[-10:, 264:]
# (column and row in the painting, kind, how light), the left part and the right one each moved as a whole
LEFT = as_painted('p', (104, 0), (62, 20, 'brown', 25), (85, 20, 'wine', 22), (103, 17, 'brown', 25), (78, 32, 'umber', 23))
RIGHT = as_painted(
    'p', (100, 0), (121, 22, 'sand', 26), (176, 17, 'sand', 35), (161, 32, 'umber', 27),
    (184, 32, 'brown', 33), (180, 47, 'sand', 34),
)
# the small one that shows under the broken courses stands on the band, two rows lower than the others are moved
ON_THE_BAND = as_painted('p', (100, 2), (129, 51, 'sand', 24))
# where the roof broke, each course ends at another column
AT_THE_BREAK = ((('p', 50, 48, 'rust'), 22, 173, 42), (('p', 256, 30, 'brown'), 23, 219, 25), (('p', 152, 47, 'umber'), 27, 235, 41))
# (how, how light, offset, row)
OVER_THEM = (
    (('f', 239, 3, 'brown', 6, 3), 24, 141, 4), (('b', 237, 172, 'brown', 2, -1), 24, 181, 6), (('a', 210, 18, 'umber', 4), 24, 222, 8),
    (('b', 28, 43, 'umber', 6), 22, 149, 28),
)
# and one that lies in the shade of the masonry over it; its broken end is the end of the wall there, or bare mortar met the sky
IN_THE_SHADE = (('a', 363, 34, 'umber', 0, 0, True), 26, 268, -8)
# its torn left end: a box of the painting, from each of its rows on the first column that is of the vault, how many columns and to
# which row it is moved, rows higher
TORN = (
    ((154, 3, 185, 19), ((3, 166), (5, 161), (18, 163)), -45, 2, 4),
    ((154, 19, 193, 34), ((19, 163), (20, 162), (27, 157)), -45, 22, 4),
    ((154, 34, 193, 42), ((34, 157),), -45, 43, 5), ((200, 30, 221, 42), ((30, 200),), -49, 42, 3),
)
# what hangs under it: box, its outline where the headroom is higher than it is painted, first offset, how much of its light
HANGING = (
    ((42, 71, 62, 89), (), 127, 0.66), ((62, 71, 81, 80), (), 146, 0.62), ((143, 71, 172, 88), ((71, 143, 172), (80, 157, 172)), 243, 0.78),
)
HANGS_FROM, OF_BROWN = 71, 'umber'
# where no sky is seen between two stones, and the line under the band
SHUT = ((150, 0, 188, 58), (188, 0, 237, 22), (236, 0, 272, 58), (120, -2, 150, 58), (264, -6, 290, 26), (112, 40, 120, 58), (114, 70, 189, 71),
        (228, 70, 270, 71))
# from this offset on the evening falls on it, but for these pixels of an upright edge, by offset and row
IN_THE_SUN, NOT_LIT = 258, ((284, 49), (284, 51), (284, 52), (284, 53))
# a bit of a joint that lay by itself on a small stone, in the sky: its row, its first offset and past its last
LOOSE = (49, 229, 232)


def of_the_way_down():
    """The near masonry with its joints, as far as it stands."""
    front, there, _gone = near()
    front = front.copy()
    front[front[..., STONE] == AIR, STONE] = NOBODYS
    front[~there] = 0
    torn = front[TORN_OFF]
    torn[(torn[..., STONE] != AIR) & (np.arange(TORN_OFF[1].start, front.shape[1]) >= 290)] = 0
    torn[torn[..., STONE] != AIR, STONE] = NOBODYS

    return front[FIRST - FOOT:]


@cache
def vault():
    """The near masonry and under it the vault, on one layer."""
    on = tall()
    on[:OVER] = of_the_way_down()
    dark(on, *SHUT)
    all_of_it = (*OVER_THEM, *LEFT, *RIGHT, *ON_THE_BAND, *AT_THE_BREAK)
    stones = laid((PAST, OVER + LAST), [(how, light, column, row + OVER) for how, light, column, row in all_of_it])
    stones = facing_the_sun(joined(stones), IN_THE_SUN, [(column, row + OVER) for column, row in NOT_LIT])
    part = on[:OVER + LAST, :PAST]
    own = (stones[..., STONE] > 0) | (part[..., STONE] == AIR) & (stones[..., STONE] != AIR)
    part[own] = stones[own]

    how, light, column, row = IN_THE_SHADE
    lay_stone(on, how, light, column, row + OVER)
    name, higher, light = BLOCK
    stone, column, row = stone_of(near()[0], name)
    put(on, stone, column, row + FOOT - TOP, light=light, higher=higher)
    on[np.isin(np.abs(on[..., STONE]), TOO_LOW)] = (JOINT, 0, NOBODYS)
    for number, kind, light, column, row in BLOCKS:
        stone = single(number, kind, light)
        stone[..., LIGHT] = np.minimum(stone[..., LIGHT], light + RIMMED)
        put(on, stone, column - RIM, row - RIM)
    for box, outline, across, row, higher in TORN:
        rows = [(first, left, box[2]) for first, left in outline]
        put(on, taken('a', box, rows=rows), box[0] + across, row, light=0.8, higher=higher)
    banded(sat(on))
    for box, outline, column, light in HANGING:
        put(on, taken('p', box, rows=outline), column, HANGS_FROM, OF_BROWN, light)

    return on


def main():
    art = in_colours(vault())
    row, first, past = LOOSE
    art[OVER + row, first:past] = 0
    kept('vault', art[OVER:OVER + LAST, VAULT_AT:PAST], 56, camera=VAULT_AT, anchor='left', behind=False)
    kept('roof-plug', plug(), 32, camera=PLUG_AT[0], top=PLUG_AT[1], behind=False)


if __name__ == '__main__':
    main()
