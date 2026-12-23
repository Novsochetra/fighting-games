"""First pictures of the moat crossing: the work raft, the raiders' dugout and its wreck, what stands on
the two ferry stages and the balk that drifts by. One pixel is one world pixel.

    ~/flux3-env/bin/python bm_crossing.py

Boats go to assets/sprites/boats/, the rest to assets/sprites/lake/; their numbers are in
src/data/boats.js and src/data/beng-mealea-sprites.js.
"""
from bm_art import onto, palette_of, pieces, save, shrunk, snapped, without_black
from bm_inks import OUTLINE, inks
from bm_props_bits import beam
from bm_props_decks import plank_ends
from bm_props_matter import blank, lay, outlined, painted, put
from bm_props_parts import girt, knot, mossed, patched, roped, shaded
from bm_props_shapes import disc, stone
from bm_props_wood import bamboo, board, log, twist, upright

DECK = 46
WIDE = 150
STAGE = (80, 120)
STAGE_DECK = 96


def pulley(out, x, y):
    """A wooden block with a grooved wheel in it, its middle on the rope."""
    put(out, stone(12, 17, 3, base=0.5, wear=0), 'new_timber', x - 6, y - 8)
    put(out, disc(9, 4, base=0.62), 'bronze', x - 4, y - 4)
    out.light[y, x], out.ink[y, x] = 0.1, 'iron'

    return out


def raft():
    out = blank(WIDE, DECK + 15)
    put(out, bamboo(WIDE - 2, 6, 71, base=0.44), 'bamboo', 1, DECK + 8)
    put(out, bamboo(WIDE - 8, 6, 72, base=0.54), 'bamboo', 4, DECK + 4)
    shaded(out, (3, DECK + 5, WIDE - 3, DECK + 8), 0.2)
    lay(out, plank_ends(blank(144, 8), 144, 9), 3, DECK - 1)
    for x in range(12, WIDE - 8, 25):
        roped(out, x, DECK + 4, DECK + 14, thick=3)

    put(out, upright(board, 7, DECK - 4, 5, base=0.58), 'new_timber', 73, 4)
    beam(out, (62, DECK), (74, DECK - 14), 4, 'new_timber', 8, base=0.44)
    beam(out, (91, DECK), (79, DECK - 14), 4, 'new_timber', 9, base=0.44)
    pulley(out, 76, 9)

    for x, wide, tall, ink in ((9, 24, 17, 'stone'), (31, 17, 12, 'odd_stone')):
        put(out, stone(wide, tall, x), ink, x, DECK - tall)
        roped(out, x + wide // 2 - 1, DECK - tall, DECK)

    mossed(out, 5, 0.4)
    knot(out, 20, DECK - 6)
    put(out, upright(bamboo, 4, 24, 12, base=0.6), 'bamboo', 135, DECK - 24)

    return outlined(out, but=('rope',))


def post(out, x):
    """The post the ferry's rope ends on, braced and lashed."""
    foot = STAGE_DECK
    beam(out, (x - 14, foot), (x, foot - 26), 5, 'new_timber', 11, base=0.44)
    beam(out, (x + 13, foot), (x, foot - 26), 5, 'new_timber', 12, base=0.4)
    put(out, upright(board, 9, 68, 6, base=0.58), 'new_timber', x - 4, foot - 68)
    for y in (foot - 44, foot - 30):
        girt(out, y, x - 5, x + 6, thick=3)

    return pulley(out, x, foot - 62)


def gong(out, x):
    """The ferry's gong in its frame of canes."""
    foot = STAGE_DECK
    for side in (x, x + 24):
        put(out, upright(bamboo, 4, 36, side, base=0.58), 'bamboo', side, foot - 36)

    put(out, bamboo(30, 4, 15, base=0.62), 'bamboo', x - 1, foot - 35)
    put(out, twist(8, 2).T, 'rope', x + 13, foot - 32)
    put(out, disc(19, 16, base=0.6), 'bronze', x + 4, foot - 26)

    return put(out, disc(7, 17, base=0.78), 'bronze', x + 10, foot - 20)


def stage_near():
    return outlined(gong(post(blank(*STAGE), 66), 14), but=('rope',))


def stage_far():
    out = post(blank(*STAGE), 13)
    for x, y, wide, tall, ink in ((36, 78, 27, 18, 'stone'), (62, 84, 17, 12, 'odd_stone'), (40, 66, 19, 12, 'stone')):
        put(out, stone(wide, tall, x + y), ink, x, y)

    return outlined(patched(mossed(out, 8, 0.6), 4, 4), but=('rope',))


def balk():
    """An old beam of the causeway's gate house, adrift."""
    out = put(blank(72, 24), log(70, 11, 6, base=0.5), 'old_timber', 1, 6)
    put(out, board(12, 7, 8, base=0.4), 'old_timber', 12, 1)

    return outlined(patched(mossed(out, 3, 0.7, only=('old_timber',)), 6, 4, only=('old_timber',)))


def hull(painting, number, colours=16):
    """One of a sheet's boats, 88 long, its near-black wood lifted to deep blue-green."""
    boat = pieces(snapped(painting), join=2)[number][1]
    lifted = without_black(onto(boat, palette_of([boat], 24)), OUTLINE['moat'], below=80)

    return shrunk(onto(lifted, inks('old_timber', 'new_timber', 'bamboo', 'rope', zone='moat')), width=88)


if __name__ == '__main__':
    BOATS = {'bm-raft': painted(raft(), 'moat'), 'bm-dugout': hull('dugout', 0), 'bm-dugout-wreck': hull('dugout-r2', -1)}
    LAKE = {'bm-stage-near': stage_near(), 'bm-stage-far': stage_far(), 'bm-drift': balk()}
    for name, picture in BOATS.items():
        print(save(picture, f'sprites/boats/{name}.png', 48), picture.size)

    for name, drawing in LAKE.items():
        print(save(painted(drawing, 'moat'), f'sprites/lake/{name}.png', 48))
