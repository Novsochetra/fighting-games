"""The maps of the Passages' four screens for ChatGPT, off the floors and the vault of 24-beng-mealea-passages-rock.js
and the decks of 24-beng-mealea-passages.js: in the colours of bm_new_layout.py, and dark blue what one sees deep
behind through the open bays. Each screen begins this many pixels into the zone."""
import sys

from bm_new_layout import STONE, WATER, WOOD, drawn
from bm_new_layout_roofs import spans

ROAD, FOOT, WATER_ROW = 184, 216, 204
DEEP, WALL = '#26364a', '#4a3a2e'
# (from this pixel of the zone on, its rise)
GROUND = [
    (-140, 32), (84, 24), (100, 16), (244, -16), (340, -8), (356, 0), (388, 8), (404, -8), (468, 0), (500, -8), (580, 0),
    (628, -8), (644, -16), (676, 0), (692, 8), (708, -8), (852, 40), (932, 24), (948, 8), (964, -16), (996, 0), (1252, 0),
]
# (from, to, the row of its underside): the vault, as low as it hangs
VAULT = [
    (100, 116, 32), (116, 148, 40), (148, 228, 48), (228, 244, 40), (244, 292, 24), (292, 308, 40), (308, 340, 56),
    (340, 372, 48), (372, 404, 32), (468, 564, 32), (564, 580, 64), (580, 596, 96), (596, 612, 120), (612, 692, 136),
    (692, 708, 112), (708, 756, 48), (756, 836, 40), (836, 868, 24), (868, 916, 40), (916, 964, 48), (964, 980, 40),
]
# (from, to, rise, how thick)
STONES = [
    (148, 228, 64, 12), (404, 468, 40, 10), (500, 580, 40, 10), (372, 436, 96, 10), (468, 564, 96, 10),
    (404, 420, 72, 32), (548, 564, 64, 24), (708, 804, 40, 10), (884, 948, 88, 10),
]
WOODEN = [(244, 276, 8, 5), (308, 356, 8, 5)]
# the pool one wades through, and the black water under all of it
POOLS = [(244, 188, 340, 200), (644, 193, 676, 200), (964, 196, 996, 200), (-140, WATER_ROW, 1252, FOOT)]
# the bays one looks deep into behind the wall: (from, top, to, bottom)
OPEN = [
    (0, 0, 100, 152), (262, 72, 326, 184), (420, 0, 468, 88), (436, 88, 468, 144), (468, 40, 540, 88), (500, 96, 548, 144),
    (980, 0, 1112, 184),
]
# the great thing of each screen
THINGS = [(0, 0, 100, 152), (420, 0, 480, 184), (724, 64, 788, 144), (1006, 78, 1114, 190)]
SCREENS = {'heap': 0, 'hall': 352, 'niche': 676, 'shaft': 868}


def screen_at(start):
    blocks = [(0, 0, 384, FOOT, WALL)]
    blocks += spans(start, [(*bay, DEEP) for bay in OPEN])
    ground = [(left, ROAD - rise, right, WATER_ROW, STONE) for (left, rise), (right, _) in zip(GROUND, GROUND[1:])]
    decks = [(left, ROAD - rise, right, ROAD - rise + thick, STONE) for left, right, rise, thick in STONES]
    decks += [(left, ROAD - rise, right, ROAD - rise + thick, WOOD) for left, right, rise, thick in WOODEN]
    blocks += spans(start, [(left, 0, right, foot, STONE) for left, right, foot in VAULT])
    blocks += spans(start, [(*pool, WATER) for pool in POOLS])
    floors = [
        (left, right, top, colour, foot - top) for left, top, right, foot, colour in spans(start, ground + decks)
    ]

    return {'lake': False, 'floors': floors, 'blocks': blocks, 'things': [*spans(start, THINGS)]}


if __name__ == '__main__':
    for name, start in SCREENS.items():
        drawn(screen_at(start)).save(f'{sys.argv[1]}/layout-{name}.png')
