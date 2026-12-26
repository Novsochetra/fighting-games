"""The maps of the Gallery Roofs' four screens for ChatGPT, off the floors of 24-beng-mealea-roofs-ground.js and the
roofs of 24-beng-mealea-roofs.js: in the colours of bm_new_layout.py, and nearly black what lies in the shade inside
the galleries. Each screen begins this many pixels into the zone, and lies over the next one a little."""
import sys

from bm_new_layout import STONE, WATER, WOOD, drawn

ROAD, FOOT, WIDE = 184, 216, 384
SHADE, INSIDE = '#2b221d', '#4a3a2e'
# (from this pixel of the zone on, its rise)
GROUND = [
    (-190, 56), (-176, 48), (-64, 56), (-48, 64), (16, 64), (112, 80), (160, 80), (176, 64), (192, 0), (208, 16), (224, 32), (256, 16),
    (272, 8), (352, -8), (368, -16), (416, -8), (432, 0), (448, 8), (512, -16), (608, 0), (640, 16), (656, 0),
    (672, -16), (688, -8), (816, -16), (880, 8), (896, 40), (912, 64), (976, 56), (992, 48), (1008, 40), (1088, 48),
    (1104, 56), (1160, 56),
]
# the roofs one runs on, with the galleries open under them: (from, to, rise, how thick)
ROOFS = [
    (288, 512, 80, 32), (512, 528, 64, 32), (528, 608, 48, 16), (672, 688, 48, 16), (688, 720, 56, 16), (720, 880, 72, 32),
]
# (from, to, rise, how thick)
WOODEN = [(32, 80, 112, 6), (192, 288, 64, 12), (612, 668, 48, 5)]
STONES = [(416, 464, 112, 10), (736, 768, 112, 40)]
# the open galleries: what lies in the shade behind the hero, from the roof's underside to the floor
OPEN = [
    (16, 112, 144, 200, SHADE), (112, 160, 136, 200, SHADE), (288, 512, 136, 216, INSIDE), (512, 528, 152, 216, INSIDE),
    (528, 608, 152, 216, INSIDE), (672, 688, 152, 216, INSIDE), (688, 720, 144, 216, INSIDE), (720, 880, 144, 216, INSIDE),
    (928, 976, 144, 216, INSIDE), (976, 992, 152, 216, INSIDE), (992, 1104, 160, 216, INSIDE), (1104, 1160, 152, 216, INSIDE),
]
PILLARS = [(16, 200, 160, 216), (56, 144, 72, 200), (104, 144, 120, 200), (600, 152, 614, 184), (668, 152, 680, 200), (928, 144, 944, 216)]
POOLS = [(512, 196, 608, 216), (944, 188, 1160, 216)]
# the great thing of each screen
THINGS = [(330, 0, 470, 110), (700, 24, 804, 112), (1026, 52, 1114, 146)]
SCREENS = {'ridge': -188, 'fig': 176, 'hearth': 512, 'porch': 768}


def spans(start, boxes):
    for left, top, right, bottom, *rest in boxes:
        first, last = max(left, start) - start, min(right, start + WIDE) - start
        if last > first:
            yield first, top, last, bottom, *rest


def screen_at(start):
    galleries = [(left, top, right, bottom, colour) for left, right, top, bottom, colour in OPEN]
    blocks = [*spans(start, galleries)]
    blocks += [*spans(start, [(*pillar, STONE) for pillar in PILLARS])]
    blocks += [*spans(start, [(*pool, WATER) for pool in POOLS])]
    ground = []
    for (left, rise), (right, _) in zip(GROUND, GROUND[1:]):
        over_open = next(
            (top for first, last, top, *_ in OPEN if first <= left and right <= last and top > ROAD - rise), FOOT
        )
        ground.append((left, ROAD - rise, right, over_open, STONE))

    decks = [(left, ROAD - rise, right, ROAD - rise + thick, STONE) for left, right, rise, thick in ROOFS + STONES]
    decks += [(left, ROAD - rise, right, ROAD - rise + thick, WOOD) for left, right, rise, thick in WOODEN]
    floors = [
        (left, right, top, colour, foot - top) for left, top, right, foot, colour in spans(start, ground + decks)
    ]

    return {'lake': False, 'floors': floors, 'blocks': blocks, 'things': [*spans(start, THINGS)]}


if __name__ == '__main__':
    for name, start in SCREENS.items():
        drawn(screen_at(start)).save(f'{sys.argv[1]}/layout-{name}.png')
