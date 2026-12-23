"""What gives way under a blow: the barricade, the timber prop and the block it holds."""
from bm_props_bits import beam, splintered
from bm_props_breaks_camp import in_a_row
from bm_props_heaps import sack
from bm_props_hides import rubble
from bm_props_matter import blank, lay, put
from bm_props_parts import girt, knot, roped, shaded
from bm_props_roof import cracked
from bm_props_shapes import stone
from bm_props_wood import bamboo, board, upright
from bm_props_worn import chipped, shouldered, sunlit

FENCE = (52, 36)


def foot_stones(out):
    rubble(out, [(1, 25, 13, 11), (38, 24, 13, 12), (28, 28, 11, 8)], 71, odd=(1,))
    sunlit(out, 6)

    return lay(out, sack(17, 10, 4, base=0.6), 12, 26)


def barricade():
    """Three boards tied across slanted stakes, blocks and a sack to keep their feet."""
    out = blank(*FENCE)
    for start, end in (((8, 33), (14, 0)), ((44, 33), (38, 0)), ((24, 33), (28, 2))):
        beam(out, start, end, 5, 'bamboo', 3, base=0.6)

    for y, left, right in ((5, 1, 50), (12, 0, 52), (19, 2, 51)):
        put(out, board(right - left, 8, 80 + y, base=0.64 - 0.008 * y, streak=0.2), 'new_timber', left, y)

    for x, y in ((10, 6), (10, 14), (38, 6), (38, 14)):
        knot(out, x, y)

    return foot_stones(out)


def barricade_hit():
    """The top board snapped, all of it leaning over."""
    out = blank(*FENCE)
    for start, end in (((8, 33), (19, 3)), ((44, 33), (46, 4)), ((24, 33), (33, 8))):
        beam(out, start, end, 5, 'bamboo', 3, base=0.6)

    beam(out, (4, 12), (24, 16), 7, 'new_timber', 81, base=0.62)
    splintered(out, (25, 16), (1, 0.3), 4)
    beam(out, (49, 6), (34, 12), 7, 'new_timber', 85, base=0.6)
    splintered(out, (33, 12), (-1, 0.4), 5)
    beam(out, (1, 17), (50, 23), 7, 'new_timber', 92, base=0.58)
    knot(out, 13, 11)
    knot(out, 42, 7)

    return foot_stones(out)


def barricade_down():
    out = blank(*FENCE)
    beam(out, (2, 28), (30, 22), 6, 'new_timber', 81, base=0.6)
    beam(out, (24, 26), (50, 31), 6, 'new_timber', 92, base=0.56)
    beam(out, (14, 33), (22, 19), 4.4, 'bamboo', 3, base=0.6)
    beam(out, (6, 33), (46, 33), 6, 'new_timber', 85, base=0.5)
    rubble(out, [(1, 28, 11, 8), (39, 27, 12, 9), (28, 30, 10, 6)], 71, odd=(1,))

    return lay(out, sack(17, 8, 4, base=0.6), 12, 28)


def barricade_sheet():
    return in_a_row([barricade(), barricade_hit(), barricade_down()])


def prop_stone():
    """The block a prop held up: a cracked lintel's end."""
    out = put(blank(28, 16), stone(28, 16, 17, base=0.56), 'odd_stone')

    chipped(cracked(out, ((17, 1, 11), (9, 2, 6)), 2), (27, 0, 4), (0, 15, 2), seed=3)

    return shouldered(sunlit(out, 5), 0, 8, 4, deep=2, tufts=False)


def timber_prop():
    """Two canes and a baulk wedged under a cracked stone, 55 tall as the engine knocks it."""
    out = blank(28, 56)
    put(out, upright(bamboo, 6, 36, 3, base=0.5), 'bamboo', 15, 18)
    put(out, upright(board, 8, 36, 5, base=0.58), 'new_timber', 8, 18)
    put(out, board(22, 5, 6, base=0.66), 'new_timber', 3, 15)
    put(out, board(24, 5, 7, base=0.6), 'new_timber', 2, 51)
    for y in (24, 41):
        girt(out, y, 7, 22, thick=3)

    lay(out, prop_stone(), 0, 0)
    shaded(out, (4, 20, 24, 22), 0.2)

    return out


def timber_prop_fallen():
    out = blank(48, 14)
    put(out, bamboo(38, 6, 3, base=0.52), 'bamboo', 5, 2)
    put(out, board(40, 8, 5, base=0.58), 'new_timber', 2, 6)
    beam(out, (37, 12), (45, 2), 4.6, 'new_timber', 6, base=0.62)
    for x in (12, 28):
        roped(out, x, 3, 14, thick=3)

    return out
