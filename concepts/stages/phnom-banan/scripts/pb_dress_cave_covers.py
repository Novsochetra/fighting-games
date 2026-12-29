"""The seven things a fighter hides behind in the caves and on the towers, cut from the ordered
pictures, each at least as big as its box in the tells, and the bats that give him away: a huddle on
top, then their burst.
"""
import numpy as np
from PIL import Image

from pb_covers_tools import doubled, lined, masked, placed, settled, shaped, thing, without
from pb_dress_cave_draw import inked
from pb_dress_cave_life import BAT
from pb_dress_cave_tools import canvas, moving, outlined, still
from pb_dress_day_tools import graded

PERCHED = ('.d.....d.', '.dm...md.', '..mmmmm..', '..memem..', '.dlmmmwd.', 'dlwwmwwwd', 'dlwdwdwwd',
           'dwwdwdwwd', '.d.m.m.d.')
TURNED = ('d....d...', 'dm..md...', 'mmmmm....', 'emem.....') + PERCHED[4:]
WINGS = (('dd.........dd', 'dwd.......dwd', 'dwwd.d.d.dwwd', 'dwwwdmmmdwwwd', '.dwwwememwwd.',
          '..d.dmmmd.d..', '.....d.d.....'),
         ('.............', '.....d.d.....', 'ddd..mmm..ddd', 'dwwwwememwwwd', 'dwwwwmmmwwwwd',
          '.d.d.d.d.d.d.', '.............'),
         ('.....d.d.....', '.....mmm.....', '...ddememdd..', '.dwwwmmmwwwd.', 'dwwd.d.d.dwwd',
          'dwd.......dwd', 'dd.........dd'))


def huddle(looking):
    """Three bats shoulder to shoulder on whatever is hidden behind."""
    out = canvas(23, 12)
    for index, x in enumerate((0, 14, 7)):
        rows = TURNED if looking == index else PERCHED
        out.alpha_composite(inked(rows, BAT), (x, 3 if index < 2 else 1))

    return out


def burst(beat):
    """Six bats leave one spot, up and outward, their wings beating out of step."""
    out = canvas(60, 48)
    flights = ((-5, -3), (4, -4), (-2, -5), (2, -3), (-4, -1), (6, -2))
    for index, (across, up) in enumerate(flights):
        x = 23 + across * beat * 3 // 4
        y = 36 + up * beat + (index % 3) * 2 - 2
        out.alpha_composite(inked(WINGS[(beat + index) % 3], BAT), (max(0, min(47, x)), max(0, min(41, y))))

    return out


def crates():
    """The covered crates, one of their three crossed panels taken out; the canvas over them is
    narrowed beside its sag instead, so it still hangs in the middle."""
    painted = thing('covers-cave', 0)
    boxes = without(painted, columns=((20, 23), (29, 47), (53, 56)), rows=((30, 31),))
    cloth = without(painted, columns=((22, 34), (45, 57)), rows=((30, 31),))
    over = masked(cloth, lambda x, y: y < 23 or (y < 34 and pale(cloth.getpixel((x, y)))))
    under = masked(boxes, lambda x, y: y >= 23)

    return placed((55, 45), (under, 0, 0), (graded(over, (1.0, 0.93, 0.8)), 0, 0))


def pale(colour):
    """Canvas, not wood: a light warm grey."""
    red, green, _, alpha = colour

    return alpha > 0 and green > 110 and green > red * 0.74


def one_tub():
    tub = without(thing('covers-cave', 1).crop((8, 0, 31, 17)), columns=((11, 14),))

    return shaped(tub, lambda x, y: y < 14 or 1 <= x <= 18)


def tub_sledge():
    """Two tubs on the runners and a third set across their rims, their water a dark rim."""
    sledge = without(thing('covers-cave', 1),
                     columns=((1, 6), (18, 21), (31, 53), (64, 67)))
    low = darkened(sledge, 8)

    return placed((56, 42), (low, 0, 9), (darkened(one_tub(), 8), 18, 0))


def darkened(picture, rows):
    """The water seen from above in the tubs, in their first `rows`, turned to their dark inside."""
    values = np.asarray(picture).copy()
    red, green, blue, alpha = np.moveaxis(values[:rows].astype(int), -1, 0)
    water = (alpha > 0) & (green > red + 6) & (blue > red - 24)
    values[:rows][water] = (74, 46, 36, 255)

    return Image.fromarray(values)


def sacks():
    """Two sacks side by side and a third set on them."""
    painted = thing('covers-cave', 2)
    left = painted.crop((0, 22, 24, 52))
    right = shaped(painted.crop((23, 22, 46, 52)), lambda x, y: y > 8 or x < 20)
    top = shaped(painted.crop((12, 0, 35, 22)),
                 lambda x, y: y < 14 or ((x - 11) / 11.5) ** 2 + ((y - 13) / 8.5) ** 2 <= 1)

    return placed((48, 42), (top, 12, 0), (right, 23, 12), (left, 1, 12))


STONE_LINE = (104, 76, 58, 255)


def stalagmites():
    """The cluster drawn closer: the outer spires cut, the tall one's trunk shortened."""
    close = without(thing('covers-cave', 4), columns=((0, 6), (23, 29), (56, 66)),
                    rows=((12, 15), (30, 35), (44, 49)))

    # one more spire behind, so no notch is left where the man behind them shows his head
    behind = lined(close.crop((16, 0, 30, 34)), STONE_LINE)

    # a warm line round the cream stone, or it is lost on the cream wall behind
    return placed((46, 46), (behind, 10, 6), (lined(close, STONE_LINE), 0, 0))


def guano_cart():
    """The cart tipped on its side, its spill drawn in, its bed a little deeper."""
    cart = without(thing('covers-cave', 5), columns=((14, 22), (55, 57), (68, 82)))

    return doubled(cart, rows=(10, 19, 24))


def cornice():
    """The fallen cornice, two turns of its carving taken out."""
    stone = without(thing('hill-stones', 0), columns=((12, 34), (36, 49)))

    return doubled(stone, rows=(10, 24))


def laterite():
    """The stack of laterite blocks, each block smaller by whole columns and rows."""
    return without(thing('hill-stones', 1), columns=((4, 16), (28, 40), (60, 72)),
                   rows=((6, 10), (26, 31), (45, 50)))


def covers():
    makers = {
        'hide-crates': crates,
        'hide-stalagmites': stalagmites,
        'hide-tub-sledge': tub_sledge,
        'hide-sacks': sacks,
        'hide-guano-cart': guano_cart,
        'hide-cornice': cornice,
        'hide-laterite': laterite,
    }

    return {name: settled(make()) for name, make in makers.items()}


def cover_pieces():
    out = {name: still(picture, sink=1) for name, picture in covers().items()}
    out['bat-cluster'] = moving([outlined(huddle(looking)) for looking in (None, None, 2)], 40)
    out['bat-burst'] = moving([burst(beat) for beat in range(8)], 4)

    return out
