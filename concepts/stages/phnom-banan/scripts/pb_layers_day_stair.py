"""The Naga Stair's scenery: the hill's forest in three depths. It stands high about him at the foot
and sinks as he climbs, so that the gold plain opens behind it; above the last landing the five
towers show once."""
from pb_layers_day_kit import aired, art, blank, cut, folded, laid_on, mirrored, rgb, tapered, toward, without_plum
from pb_layers_day_hillside import hillside, nearest_trees
from pb_layers_day_stands import stand
# pb_layers_day.py paints it by its name in this module
from pb_layers_day_valley import plate  # noqa: F401
from pb_layers_day_woods import frangipani

TEAL = '#8fb0a8'
# the tall pale tree of the painting stair-mid on 394 columns
PALE_TREE = (300, 0, 394, 172)


def standing(box, width=394):
    scale = width / 394

    return without_plum(cut(art('stair-mid', width if width != 394 else None, colours=32 if width == 394 else 48),
                            tuple(round(edge * scale) for edge in box), gap=0), '#24424a')


def far():
    """641 columns at a slow speed: two far shoulders of the hill, the farther one almost air. Their gap
    lets the gold plain in at the foot of the stair."""
    faint = [(0, -10), (110, 0), (220, -14), (330, -54), (420, -52), (540, -20), (641, 0)]
    out = aired(hillside(641, faint, [((), False), ((), True)]), '#c3cfb4', 0.66, 12)
    line = [(0, -58), (70, -52), (180, -14), (236, -20), (340, -72), (420, -78), (540, -30), (641, -8)]
    out.alpha_composite(aired(hillside(641, line, [((), True), ((), False)], 620), '#8fb0a8', 0.52, 18))

    return folded(out, 28)


def towers():
    """The summit as it is seen from the last landing: the five towers, the last flight, its trees, and
    the bare cliff on the right, where the hill ends and the plain opens."""
    hill = without_plum(art('hill-mid', 420)).crop((40, 0, 398, 216))

    return tapered(aired(hill, '#d9d6b0', 0.2, 40), 60, 12, 7)


def mid():
    """972 columns: the wooded side of the hill, high about the court, open where the plain shows, and
    low by the last landing."""
    line = [(0, -36), (110, -34), (240, -8), (300, -6), (420, -26), (560, -28), (720, 14), (972, 40)]
    woods = hillside(972, line, [((0, 1), False), ((4,), True), ((), False)])
    laid_on(woods, stand('rain', 400), 414, 178)

    return aired(woods, TEAL, 0.24, 40)


def near():
    """1540 columns: the crowns of the nearest trees low along the road, over them a tall pale tree
    and two frangipani in flower."""
    out = blank(1540)
    laid_on(out, aired(standing(PALE_TREE, 300), TEAL, 0.1, 32), 176, 200)
    laid_on(out, aired(frangipani(), TEAL, 0.08, 32), 424, 234)
    laid_on(out, aired(mirrored(frangipani()), TEAL, 0.1, 32), 846, 240)

    trees = aired(nearest_trees(), TEAL, 0.14, 32)
    low = blank(1180, 100)
    for piece, x, down in ((trees, -60, 14), (mirrored(trees), 418, 8), (trees, 890, 4)):
        low.alpha_composite(piece.crop((max(-x, 0), 0, 480, 100 - down)), (max(x, 0), down))

    laid_on(out, tapered(low, 0, 60), 0, 252)

    return folded(out, 40)


# the ordered plants of the foreground on 540 columns
PLANTS = {'fern': (0, 60, 74, 132), 'leaves': (76, 56, 148, 132), 'grass': (148, 60, 208, 132), 'stone': (210, 60, 288, 132),
          'root': (288, 60, 372, 132), 'vine': (490, 30, 540, 140)}


def plant(kind, share=0.4):
    """The foreground stands in its own shade."""
    return folded(toward(cut(art('front-plants', 540), PLANTS[kind], gap=0), rgb('#1f3d3b'), share), 14)


def twig(left):
    """The frangipani twigs that the painting lets hang from the picture's upper edge."""
    box = (32, 0, 94, 40) if left else (127, 0, 214, 40)

    return folded(toward(cut(art('stair-front', None, colours=32), box, gap=0), rgb('#1f3d3b'), 0.16), 18)


def front():
    out = blank(2587)
    for kind, x, foot in (('fern', 96, 232), ('leaves', 134, 238), ('grass', 704, 226), ('stone', 1010, 236), ('fern', 1064, 232),
                          ('leaves', 1500, 234), ('grass', 1560, 228), ('fern', 2010, 228)):
        laid_on(out, plant(kind), x, foot)

    for left, x in ((False, 420), (True, 1240), (False, 1690)):
        out.alpha_composite(twig(left), (x, 0))

    return folded(out, 28)
