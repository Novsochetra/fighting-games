"""What stands before the fight: a few dark plants, roots and stones low on the picture's foot, in uneven
groups with wide gaps, lower than a man's knee where the floor is low, so no blow is ever hidden.
"""
from bc_art import pieces
from bc_layers_temple_kit import by_light, canvas, flipped, put
from bc_layers_temple_read import asked
from bc_layers_temple_stones import heap

NAMES = ('reed', 'lotus', 'fern', 'taro', 'grass', 'root', 'stone', 'vine')
RAMPS = {
    'gallery': [(34, 54, 63), (48, 72, 77), (70, 96, 92), (104, 124, 104)],
    'yard': [(36, 52, 68), (50, 69, 84), (76, 92, 98), (124, 122, 110)],
    'heart': [(24, 46, 56), (34, 62, 68), (52, 84, 80), (110, 122, 86)],
    'sanct': [(32, 46, 60), (46, 62, 72), (74, 84, 82), (170, 134, 82)],
}
# (column, piece, foot row, turned): feet lie under the picture's foot, so only the tops show
FRONTS = {
    'gallery': (2424, [(60, 'fern', 232, 0), (118, 'grass', 238, 0), (402, 'stone', 226, 0), (560, 'taro', 252, 0), (742, 'fern', 236, 1),
                       (1090, 'reed', 250, 0), (1132, 'stone', 230, 1), (1420, 'grass', 236, 1), (1460, 'taro', 256, 1), (1716, 'fern', 234, 0),
                       (1934, 'stone', 226, 1), (2004, 'grass', 236, 0), (2262, 'taro', 250, 0), (2330, 'fern', 238, 1)]),
    'yard': (1330, [(40, 'grass', 238, 0), (92, 'heap', 226, 0), (380, 'stone', 228, 1), (452, 'grass', 240, 1), (900, 'heap', 228, 0),
                    (966, 'grass', 238, 0), (1180, 'stone', 226, 0), (1262, 'fern', 238, 1)]),
    'heart': (1680, [(30, 'fern', 232, 0), (92, 'root', 238, 0), (548, 'taro', 252, 0), (612, 'fern', 236, 1), (826, 'root', 240, 1),
                     (1016, 'stone', 230, 0), (1370, 'fern', 234, 0), (1440, 'grass', 240, 1), (1610, 'fern', 240, 0)]),
    'sanct': (1010, [(40, 'fern', 236, 0), (352, 'grass', 240, 0), (604, 'fern', 242, 1), (902, 'grass', 240, 1),
                     (948, 'fern', 238, 1)]),
}


def front(zone):
    width, marks = FRONTS[zone]
    ramp = RAMPS[zone]
    found = dict(zip(NAMES, pieces(asked('front-plants'), smallest=40)))
    out = canvas(width)
    for x, name, foot, turned in marks:
        piece = heap(84, 34, [*ramp, ramp[3]], x) if name == 'heap' else by_light(found[name], ramp, (46, 84, 124))
        put(out, flipped(piece) if turned else piece, x, foot)

    return out


def layers():
    return {f'{zone}-front': front(zone) for zone in FRONTS}
