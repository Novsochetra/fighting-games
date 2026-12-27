"""The isle in the last water with its temple and its two old trees (`baray/isle-painted`), out of the finished scene `baray-scene`:
there it has the light of this hour, and what it gives back on the water is painted under it. The sky, the far shore and the
mud round it go; it stands in a bay of the bed's own plates.

    ~/flux3-env/bin/python pk_baray_painted_isle.py
"""
from functools import cache

import numpy as np

from pk_baray_painted_bed import ENDS
from pk_baray_painted_isle_end import fallen, stepped
from pk_baray_painted_mud import FOOT_OF_MUD, ground, laid
from pk_baray_painted_tones import graded, in_few, kept, whole
from pk_sheet import onto, palette_of
from pk_wall_painted_cut import LUMA, lay_on, painting
from pk_wall_painted_stones import STEPS, moved, parts

SCENE = 'baray-scene'
# the layer's picture: offset 300 of the zone at the layer's own speed (0.75) is its first column. A column of the painting lies
# so many further on in it, so the tower's middle, 308 there, is 763
LAYER, WIDE, HIGH, MOVED = 300, 744, 216, 455 - 300
# the isle in the painting: its columns and rows, the row its grass begins on, and the row of its foot
BOX, GRASS, FOOT = (170, 40, 384, 158), 135, 158
# no stone and no leaf has so much blue as the sky behind them; at the isle's rim so much blue and light is half sky, or half far
# shore. The mud beside the wall's ends is as light as this
SKY_BLUE, RIM, MUD_LIGHT = 114, (92, 150), 140
# the far shore is greyer than any stone; between the boughs, left of the temple, the sky is lighter than any leaf
GREY, TEMPLE, LEAF_LIGHT = 25, 281, 185

# honey sandstone, rust laterite one step calmer than painted, old leaves
COLOURED = (('#f3b56c', '#f4ca8c'), ('#e09a55', '#dfa565'), ('#b8703a', '#b57f4b'), ('#7a4426', '#7a5238'), ('#4a2818', '#4b352a'),
            ('#b04c26', '#9f5a39'), ('#8a3a22', '#7f4832'), ('#5a281a', '#57352a'),
            ('#b8a03c', '#aba24f'), ('#8a7a2e', '#81803f'), ('#5a5428', '#585b34'), ('#d0b84a', '#c3b768'))
COLOURS, OWN = 56, 0.4
# the shore of the bay it stands in: the column of the layer its first one lies on
SHORE_AT, MUD_COLOURS = 196, 30
# its west end stops so many columns short of that from this row on, under two plates: turned over or not, and column and row here
SHORT, SHORT_FROM = 14, 159
LAST_PLATES = (('boat', True, 165, 166), ('leaf', False, 193, 159))
# and one lies over the edge of the east one, with a second beside it: the crack round the first goes on over that to the next joint
EAST_PLATES = (('gull', False, 536, 160), ('tooth', False, 572, 161))


def alone(mask):
    """The largest piece of a mask: what the sky has left in it is no isle."""
    found = parts(mask)
    names, counts = np.unique(found[found > 0], return_counts=True)

    return found == names[counts.argmax()]


def wall(art, light):
    """Under its grass the isle is a wall with two ends, and beyond them there is mud."""
    own = (light < MUD_LIGHT) | (art[..., 1] > 0.85 * art[..., 0]) & (art[..., 2] < RIM[0])
    own[:, :12] = own[:, -4:] = False
    ends = np.array([(row[0], row[-1]) for row in map(np.flatnonzero, own)])
    usual = np.median(ends, 0)
    ends = np.where(np.abs(ends - usual) > 6, usual, ends)
    columns = np.arange(own.shape[1])

    return (columns >= ends[:, :1]) & (columns <= ends[:, 1:])


def before_the_sky(art, light):
    """Leaves, trunks and stones, without what shines through between them."""
    on = art[..., 2] < SKY_BLUE
    on &= (art[..., 2] < RIM[0]) | (art[..., 0] - art[..., 1] > GREY)
    trees = np.arange(BOX[0], BOX[2]) < TEMPLE
    on &= ~(trees & (light > LEAF_LIGHT))
    for _ in range(2):
        rim = on & ~np.all([moved(on, step) for step in STEPS], 0)
        on &= ~(rim & (art[..., 2] > RIM[0]) & (light > RIM[1]))

    # the temple has no hole that the evening shines through
    return on | ~trees & ~alone(~on)


def without_sky(art):
    """The evening behind the temple has tinted the rim of its stones: such a pixel takes the stone beside it."""
    columns = np.arange(BOX[0], BOX[2])
    above = np.arange(BOX[1], BOX[3])[:, None] < GRASS - 8
    stone = (art[..., 3] > 0) & (columns >= TEMPLE) & above
    tinted = stone & (art[..., 0] - art[..., 1] < GREY) & (art[..., :3] @ LUMA > 60)
    for step in ((0, 1), (0, -1), (1, 0), (-1, 0), (0, 2), (0, -2)):
        found = tinted & moved(stone & ~tinted, step)
        art[found] = moved(art, step)[found]
        tinted &= ~found

    return art


@cache
def isle():
    """The isle alone, from its first column and row in the box."""
    x0, y0, x1, y1 = BOX
    art = whole(painting(SCENE))[y0:y1, x0:x1]
    light, grass = art[..., :3] @ LUMA, GRASS - y0
    on = np.concatenate([before_the_sky(art[:grass], light[:grass]), wall(art[grass:], light[grass:])])
    art[~alone(on)] = 0

    return without_sky(art)


@cache
def bay(slits=False):
    """The mud with a bay for the one isle: on both sides of it the bed goes on under the bank, which hides less than the
    painting has."""
    columns, rows = np.arange(WIDE) - SHORE_AT, np.arange(FOOT_OF_MUD)[:, None]
    west = ENDS[0] + 4 - SHORT * (rows >= SHORT_FROM)
    on = ground(columns, (columns < west) | (columns >= ENDS[1]), slits)
    for thin in LAST_PLATES if slits else (*LAST_PLATES, *EAST_PLATES):
        laid(on, *thin)

    return on


@cache
def mud_ramp():
    """The colours of all this mud: chosen before the slits in it and the east shore's edge were closed."""
    return palette_of([bay(slits=True)], MUD_COLOURS)


def layer():
    stones = in_few(graded(isle(), COLOURED, OWN), COLOURS, rounds=0)
    on = lay_on(onto(bay(), mud_ramp()), stepped(stones, BOX[:2]), BOX[0] + MOVED, BOX[1])

    return fallen(on, stones, BOX[:2])


if __name__ == '__main__':
    kept('isle-painted', layer())
