"""The six things a raider of the river, the bridge or the stair crouches behind, cut from the ordered
pictures, and the myna that sits on one and gives him away. Each is drawn under the names
`phnom-banan-dress-covers.js` and the ambush tells already use, on the canvas the road was laid out
with. `python pb_dress_day_covers.py` draws the six covers alone.
"""
from pb_covers_tools import doubled, lined, masked, placed, settled, shaped, thing, without
from pb_dress_day_life import mynas
from pb_dress_day_tools import keep, small


# the two heaps under the canvas: (middle, half width, top row)
LOAD = ((15, 15.5, 0), (29, 12.5, 4))


def humped(x, humps):
    """The top row of a load at column x under round humps of (middle, half width, top)."""
    rows = [top + round(14 * (1 - (1 - ((x - middle) / half) ** 2) ** 0.5))
            for middle, half, top in humps if abs(x - middle) <= half]

    return min(rows, default=99)


def heap(cloth):
    """The canvas of the bamboo stack, thrown over what lies in the boat and roped down."""
    out = shaped(cloth, lambda x, y: y >= humped(x, LOAD))
    for x in (10, 30):
        for y in range(humped(x, LOAD) + 1, out.height):
            out.putpixel((x, y), (214, 160, 92, 255) if y % 3 else (108, 66, 40, 255))
            out.putpixel((x + 1, y), (108, 66, 40, 255))

    return out


def boat():
    """The beached boat on its logs, its middle planks taken out, a covered load in it."""
    hull = without(thing('covers-day', 0), columns=((36, 45), (52, 61)))
    load = heap(thing('covers-day', 1).crop((28, 0, 70, 20)))
    # the near gunwale and all under it lie before the load
    front = hull.crop((0, 14, 80, 34))

    return placed((80, 38), (hull, 0, 5), (load, 19, 0), (front, 0, 19))


def bamboo():
    """Bamboo under canvas, shorter, up on two sleepers."""
    stack = without(thing('covers-day', 1), columns=((10, 13), (38, 48), (55, 65), (79, 82)))
    sleeper = doubled(thing('covers-day', 0).crop((13, 27, 28, 33)), rows=(2, 3))

    return placed((62, 41), (sleeper, 4, 33), (sleeper, 42, 33), (stack, 0, 0))


def fish_baskets():
    return without(thing('covers-day', 2), columns=((9, 11), (18, 19), (36, 37), (44, 46)),
                   rows=((8, 10), (25, 27), (41, 43)))


def juice_cart():
    """The stall on its wheel: shorter posts and shaft, fewer canes."""
    return without(thing('covers-day', 3),
                   columns=((2, 14), (16, 19), (33, 45), (47, 49), (57, 58), (65, 66)),
                   rows=((6, 10), (18, 25), (31, 34), (56, 58)))


def sack_sledge():
    """Two sacks roped on the sledge and a third laid across them."""
    painted = thing('covers-day', 4)
    sledge = without(painted, columns=((11, 23), (56, 62)))
    top = masked(painted.crop((10, 0, 41, 20)),
                 lambda x, y: ((x - 15) / 15.5) ** 2 + ((y - 13) / 8.5) ** 2 <= 1
                 or (y < 7 and 9 <= x <= 21))
    top = lined(top, (110, 68, 44, 255))

    return placed((60, 42), (sledge, 0, 7), (top, 16, 0))


def ox_cart():
    """A load of bamboo left standing on its wheel."""
    cart = small(thing('camp-things', 3), width=65)
    standing = placed((62, 41), (cart, -3, 41 - cart.height))
    # one more layer of canes on top, behind the stakes, to stand as high as a crouching man
    canes = standing.crop((17, 6, 42, 13))

    return placed((62, 41), (canes, 17, 1), (standing, 0, 0))


MADE_HERE = {
    'hide-boat': boat,
    'hide-bamboo': bamboo,
    'hide-ox-cart': ox_cart,
    'hide-fish-baskets': fish_baskets,
    'hide-juice-cart': juice_cart,
    'hide-sack-sledge': sack_sledge,
}


def build():
    for name, make in MADE_HERE.items():
        keep(name, settled(make()), 'covers')
    mynas()


if __name__ == '__main__':
    for name, make in MADE_HERE.items():
        keep(name, settled(make()), 'covers')
