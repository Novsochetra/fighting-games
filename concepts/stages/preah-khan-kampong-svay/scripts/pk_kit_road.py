"""The Laterite Road's ground, `pk-road`, out of ChatGPT's `pk-ground-road`: laterite blocks, dry grass, roots.

    python3 pk_kit_road.py
"""
import numpy as np

from pk_sheet import cut, sheet
from pk_sheet_edges import crested, drooped, end_of, foot_corner, quoin, side, snug, thin_course
from pk_sheet_runs import CELL, before, chained, dried, grass_of, mirrored, planted, relit_teeth, sprig, teeth_of, topped
from pk_sheet_save import save_kit
from pk_sheet_stones import SHADE, stones_of
from pk_sheet_wall import Mason, laid_wall

WIDTH = 512
GRADE = {'saturation': 0.78, 'brightness': 0.91, 'dusk': 0.68}
# (share of the stones, brightness, tint, its share), from the damp end of a drift to the dusty one
TONES = ((1.2, 0.94, SHADE, 0.26), (2.2, 0.88, None, 0), (6, 1, None, 0), (1.6, 1, (150, 84, 56), 0.3))

# where things lie on the halved sheet: (left, top, right, bottom)
WALL, SLANTED = (5, 11, 108, 67), [(15, 28)]
BLOCK, BROKEN, CRACKED = (176, 115, 199, 128), (114, 111, 137, 128), (50, 111, 88, 128)
STRIP_WALK, LEDGE_WALK = 18, 77
# the strip and the ledge in stretches whose ends have low grass, so they can stand in any order
GRASS = [(STRIP_WALK, (118, 160)), (LEDGE_WALK, (66, 128)), (STRIP_WALK, (160, 206)), (LEDGE_WALK, (128, 190)), (STRIP_WALK, (206, 246))]
ENDS = {'l': (61, 77), 'r': (178, 194)}
FRINGE, FRINGE_PARTS = (114, 35, 251, 65), [(117, 158), (158, 220), (220, 249)]
# what hangs in the wall's joints: the painter's roots, then (which, column, course). No tuft grows there: its ledge of
# straw would cut the block it stands before in two
ROOTS = [(132, 43, 147, 64), (190, 44, 204, 62), (228, 50, 239, 66), (91, 92, 100, 107)]
HANGING = [(0, 66, 1), (1, 214, 7), (2, 352, 4), (3, 452, 8), (0, 296, 9), (1, 498, 5)]
UNDER, UNDER_PARTS = (60, 82, 195, 106), [(65, 114), (114, 178), (178, 191)]


def mason(stones, seed, **more):
    return Mason(stones, seed=seed, tones=TONES, lit={'top': 0.45}, **more)


def grass_run(picture):
    """The road's whole top, 512 long, out of the painter's strip and ledge and their mirror images."""
    parts = [dried(grass_of(picture, walk, span)) for walk, span in GRASS]
    parts += [mirrored(part) for part in parts]

    return chained(parts, WIDTH, order=[0, 1, 7, 3, 4, 5, 6, 2, 8, 9, 1], overlap=5)


def underside(picture):
    """What hangs under every ledge: the painter's hanging strip and his ledge's own underside in turn."""
    teeth = [*teeth_of(picture, FRINGE, FRINGE_PARTS), *teeth_of(picture, UNDER, UNDER_PARTS)]
    teeth += [mirrored(part) for part in teeth]
    teeth = [crested(part, down=(0, 2, 1, 1, 0, 2, 1)[i % 7]) for i, part in enumerate(teeth)]
    run = relit_teeth(chained(teeth, WIDTH, order=[0, 4, 1, 9, 2, 8, 5, 7, 10, 3, 6, 11]))

    return before(run, np.roll(run, -210, axis=1))


def grown(picture):
    return [(sprig(picture, ROOTS[which], True), x, course, True) for which, x, course in HANGING]


def edges(picture, stones):
    """The sides, corners and ends, each of whole stones under the painter's own ends of grass."""
    first, second, third, fourth = stones
    whole = sum(stones, [])
    mats = {hand: drooped(snug(dried(grass_of(picture, LEDGE_WALK, span))), hand) for hand, span in ENDS.items()}
    square = [second[0], first[1], fourth[3], first[3], third[0], fourth[5], first[4], second[1]]
    # the stones that stand at every step are the plainest, or a stair would show the same crack all the way up
    plain = {
        hand: [quoin(mason(whole, 51 + i, pits=0.2), stone, hand, (14, CELL - 1)) for i, stone in enumerate((first[1], second[1], first[2]))]
        for hand in 'lr'
    }
    low = {hand: quoin(mason(whole, 43), third[0], hand, (14, 6)) for hand in 'lr'}
    both = np.concatenate([mats['l'][:, :CELL // 2], mats['r'][:, CELL // 2:]], axis=1)

    return {
        'sides': {hand: side(mason(whole, 31 + i), square[i:] + square[:i], hand) for i, hand in enumerate('lr')},
        'ends': {hand: end_of(plain[hand][0], mats[hand]) for hand in 'lr'},
        'risers': {hand: [end_of(stone, mats[hand]) for stone in plain[hand][1:]] for hand in 'lr'},
        'feet': {hand: foot_corner(mason(whole, 41), square[2], hand) for hand in 'lr'},
        'tread_ends': {hand: end_of(low[hand], mats[hand])[CELL:CELL + CELL // 2] for hand in 'lr'},
        'lone': end_of(quoin(mason(whole, 47), cut(picture, BLOCK), 'l', (14, 15)), both),
    }


def main():
    picture = sheet('pk-ground-road')
    stones = stones_of(picture, WALL, SLANTED)
    third, fourth = stones[2:]
    short = [third[0], third[3], fourth[0], fourth[2], fourth[3], fourth[5], third[1]]
    big = [cut(picture, CRACKED), cut(picture, BROKEN)] * 2
    laid = lambda seed, **more: mason([*sum(stones, []), cut(picture, BLOCK)], seed, short=short, **more)

    mat = grass_run(picture)
    wall = laid_wall(laid(5, big=big, thin=(52, 74, 61, 46)), WIDTH, courses=10)
    parts = {
        'fill': planted(wall, grown(picture)),
        'mat': mat,
        'top': topped(laid_wall(laid(9), WIDTH, courses=1), mat),
        'ledge': topped(thin_course(laid(13), WIDTH, tall=10), mat),
        'foot': thin_course(laid(15), WIDTH, tall=10, first=1),
        'tread': topped(thin_course(laid(17), WIDTH, tall=7, rows=8), mat[:CELL + 8])[CELL:],
        **edges(picture, stones),
    }

    save_kit('pk-road', parts, underside(picture), GRADE)


if __name__ == '__main__':
    main()
