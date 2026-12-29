"""The ordered paintings of the columns and the mine things: whole columns, spires, a frozen fall,
and the guano carts, timber prop, buffer and trestle.

A slate column is the cream one with each tone taken from the Deep's ramp.
"""
from pb_dress_cave_basin import dripping
from pb_dress_cave_draw import dot
from pb_dress_cave_stone import CREAM, SLATE
from pb_dress_cave_tools import boxes, cut, moving, recoloured, region, still

# width to bring the painting to, by the height its columns then stand
TALL = {96: 320, 128: 430, 168: 562}
COLUMNS = {'column': 0, 'column-twin': 1, 'column-twist': 2}
MINE = 260


def column(index, width):
    return cut('columns.png', index, width)


def paired(out, name, piece, **options):
    """The painting's stone on each cave's own ramp, so it sits with the drawn stone beside it."""
    out[f'sh-{name}'] = still(recoloured(piece, CREAM), **options)
    out[f'dp-{name}'] = still(recoloured(piece, SLATE), **options)


def whole_columns():
    out = {}
    for height, width in TALL.items():
        for name, index in COLUMNS.items():
            if name == 'column' or height == 128:
                paired(out, f'{name}-{height}', column(index, width), behind=True, sink=3)

    return out


def spires(width):
    """The group of needles is one box only on the large painting: the same box, scaled."""
    left, top, right, bottom = (round(edge * width / 540) for edge in boxes('columns.png', 540)[3])
    piece = region('columns.png', (left, top, right, bottom), width)

    return piece.crop(piece.getchannel('A').getbbox())


def growths():
    out = {
        'sh-column-broken-top': moving(dripping(recoloured(column(6, 430), CREAM)), 10),
        'sh-column-broken-foot': still(recoloured(column(7, 430), CREAM), sink=2),
    }
    for name, width in (('40', 320), ('66', 540)):
        paired(out, f'flowfall-{name}', column(4, width), sink=3)
    for name, width in (('48', 220), ('72', 330)):
        paired(out, f'needles-{name}', spires(width), sink=2)

    return out


def glowing(piece, spot):
    """The painted lantern's glass stirs: brighter, plain, dimmer, plain."""
    x, y = spot
    frames = [piece.copy() for _ in range(4)]
    for beat, colour in ((0, (255, 244, 190)), (2, (240, 150, 50))):
        for across, down in ((0, 0), (1, 0), (0, 1), (1, 1)):
            dot(frames[beat], x + across, y + down, colour)

    return frames


def lit_prop(width):
    piece = cut('mine-rail.png', 2, width)
    spot = [piece.width // 2 - 1, round(piece.height * 0.34)]

    return moving(glowing(piece, spot), 9, lit=[spot], behind=True, sink=1)


def mine_things():
    part = lambda index, width=MINE: cut('mine-rail.png', index, width)

    return {
        'dp-rail-bed': still(part(0), sink=2),
        'dp-cart-empty': still(part(1), sink=1),
        'dp-cart-full': still(part(5), sink=1),
        'dp-buffer': still(part(3), sink=1),
        'dp-trestle': still(part(4), behind=True, sink=1),
        'dp-prop-lantern-56': lit_prop(320),
        'dp-prop-lantern-80': lit_prop(430),
    }


def painted_pieces():
    return whole_columns() | growths() | mine_things()
