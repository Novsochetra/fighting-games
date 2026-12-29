"""The near side of the Deep: what the bats live on and the mine's own corner with its crystals, its
timber and its lantern, going from slate to torch amber along the road; and the dark in front.
"""
import numpy as np

from pb_fit import toward
from pb_layers_cave_dark import part
from pb_layers_cave_kit import inked, mirrored, placed, read, recoloured
from pb_layers_cave_shrine_near import warming

NEAR_WIDE, FRONT_WIDE = 968, 1320
SHADE = (0x1e, 0x3c, 0x4c)
INK = [(0x0c, 0x1e, 0x2a), (0x12, 0x2b, 0x38), (0x1c, 0x3c, 0x4a), (0x40, 0x54, 0x50)]
CRYSTALS = {'small': (10, 131, 40, 162), 'honey': (50, 107, 92, 162), 'tall': (98, 73, 150, 162), 'hung': (213, 90, 256, 150), 'aqua': (264, 106, 308, 162), 'white': (370, 85, 430, 162)}


def crystal(name):
    return read('crystals', 440, keyed=True).crop(CRYSTALS[name])


def timber():
    return read('mine-rail', 420, keyed=True).crop((146, 109, 243, 187))


def standing(piece, x, foot):
    return piece, x, foot - piece.height


def rock():
    """Ledges with their caps of guano; an edge the picture itself cuts off always ends behind the next
    rock or past the layer's own end."""
    mount, slab, steps = part('mount'), part('slab', 560), mirrored(part('steps', 500))
    items = [
        (part('hang-b'), 128, -2),
        (part('hang-d'), 176, -14),
        standing(part('rocks'), 40, 204),
        standing(part('stand', 560), 176, 200),
        (part('hang-c'), 452, -2),
        (mirrored(slab), 604, 12),
        (mount, 480, 34),
        (mirrored(mount), 600, 62),
        (part('hang-a'), 556, -10),
        (part('hang-f'), 716, -4),
        standing(part('isle'), 668, 180),
        (steps, NEAR_WIDE - steps.width, 200 - steps.height),
        (part('hang-e'), 880, -6),
    ]

    return placed(NEAR_WIDE, items)


# the roof's bat colonies, left and right on the picture read 400 wide
ROOSTS = {'few': (4, 39), 'some': (42, 91), 'waking': (93, 155), 'many': (157, 223), 'stirring': (224, 303), 'crowd': (304, 396)}


def brown(colours):
    # sleeping bats are umber: the picture's rose goes out of them
    red, green, blue = colours.T
    rosy = red > blue + 14

    return np.where(rosy[:, None], colours * (0.86, 0.88, 0.7), colours)


def roost(name):
    left, right = ROOSTS[name]
    piece = read('bat-roost', 400, keyed=True).crop((left, 24, right, 82))

    return recoloured(piece.crop(piece.getbbox()), brown)


def near():
    colonies = [
        (roost('some'), 66, 24),
        (roost('crowd'), 452, 12),
        (roost('waking'), 190, 14),
        (roost('few'), 632, 60),
        (roost('many'), 772, 8),
        (roost('few'), 918, 92),
    ]

    return warming(toward(placed(NEAR_WIDE, [(rock(), 0, 0), *colonies]), SHADE, 0.3), (690, 900))


def mine():
    things = [
        standing(crystal('tall'), 716, 172),
        standing(crystal('honey'), 762, 168),
        standing(crystal('small'), 694, 172),
        standing(timber(), 806, 160),
        standing(crystal('aqua'), 914, 160),
    ]

    return toward(placed(NEAR_WIDE, things), SHADE, 0.3)


def front():
    items = [
        (part('hang-e'), 40, -34),
        standing(part('rocks'), 300, 232),
        (part('hang-a'), 520, -36),
        standing(part('isle'), 560, 226),
        standing(mirrored(part('rocks')), 900, 234),
        (part('hang-c'), 980, -30),
        standing(part('isle', 560), 1210, 228),
    ]

    return inked(placed(FRONT_WIDE, items), INK, (60, 104, 160))
