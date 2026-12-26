"""The maps of the Rubble Field's four screens for ChatGPT, off the floors of 24-beng-mealea-field-ground.js and
the decks of 24-beng-mealea-field.js: in the colours of bm_new_layout.py. Each screen begins this many pixels into
the zone, and lies over the next one a little."""
import sys

from bm_new_layout import EARTH, STONE, WATER, WOOD, drawn

ROAD, FOOT, WIDE = 184, 216, 384
# (from this pixel of the zone on, its rise, matter)
GROUND = [
    (-60, 0, EARTH), (60, 8, STONE), (76, 16, STONE), (92, 24, STONE), (108, 32, STONE), (124, 40, STONE),
    (140, 48, STONE), (156, 16, STONE), (172, 0, STONE), (188, -8, STONE), (220, -16, STONE), (268, -8, STONE),
    (300, -16, STONE), (412, -8, STONE), (428, 0, STONE), (620, 16, STONE), (636, 32, STONE), (652, 48, STONE),
    (700, 40, STONE), (716, 32, STONE), (876, -16, STONE), (924, -24, WATER), (940, -16, STONE), (956, -8, STONE),
    (972, -24, WATER), (1004, -8, STONE), (1036, 16, STONE), (1052, 40, STONE), (1068, 48, STONE), (1084, 56, STONE),
    (1100, 64, STONE), (1148, 56, STONE), (1300, 56, STONE),
]
# (from, to, rise, matter, how thick)
DECKS = [
    (188, 252, 56, WOOD, 6), (252, 364, 48, WOOD, 6), (444, 604, 64, WOOD, 6), (640, 688, 96, WOOD, 5),
    (876, 924, 32, STONE, 16), (1020, 1068, 88, WOOD, 6),
]
# (from, top row, to, bottom row, colour)
POSTS = [
    (192, 134, 198, 192, WOOD), (242, 134, 248, 200, WOOD), (258, 142, 264, 200, WOOD), (308, 142, 314, 200, WOOD),
    (354, 142, 360, 200, WOOD), (450, 126, 456, 184, WOOD), (498, 126, 504, 184, WOOD), (544, 126, 550, 184, WOOD),
    (592, 126, 598, 184, WOOD),
]
# the great thing of each screen, and what else stands there
THINGS = [
    (262, 44, 330, 136), (572, 0, 650, 184), (702, 44, 882, 152), (786, 106, 808, 152), (1094, 0, 1190, 120),
    (1106, 66, 1132, 120),
]
SCREENS = {'wood': 0, 'tree': 352, 'library': 640, 'end': 880}


def within(start, box):
    left, right = max(box[0], start) - start, min(box[1], start + WIDE) - start

    return (left, right) if right > left else None


def screen_at(start):
    floors, blocks, things = [], [], []
    for (left, rise, matter), (right, *_) in zip(GROUND, GROUND[1:]):
        if span := within(start, (left, right)):
            floors.append((*span, ROAD - rise, matter, FOOT - ROAD + rise))

    for left, right, rise, matter, thick in DECKS:
        if span := within(start, (left, right)):
            floors.append((*span, ROAD - rise, matter, thick))

    for left, top, right, bottom, colour in POSTS:
        if span := within(start, (left, right)):
            blocks.append((span[0], top, span[1], bottom, colour))

    for left, top, right, bottom in THINGS:
        if span := within(start, (left, right)):
            things.append((span[0], top, span[1], bottom))

    return {'lake': False, 'floors': floors, 'blocks': blocks, 'things': things}


if __name__ == '__main__':
    for name, start in SCREENS.items():
        drawn(screen_at(start)).save(f'{sys.argv[1]}/layout-{name}.png')
