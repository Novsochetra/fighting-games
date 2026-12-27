"""The timber gate on the dike in its ten states (`sprites/lake/pk-gate`), and the small deck before the statue
(`road/painted-trestle-48`), out of `road-temple-parts` in the grey timber of `road-temple`, whose own two wings are shut in it.

The posts and the beam are one cut, the same in every state. Between them stand the shut wings; the first blow cracks one of their
boards and leaves another hanging, the second tears them apart over a foot that is still shut, and the third is the way through:
boards, each moved whole by whole pixels and none turned, and last the heap.

    ~/flux3-env/bin/python pk_road_painted_gate.py
"""
import numpy as np

from pk_road_painted_boards import LOOSE, SHEET, STRUCK, boards_shut, boards_struck, flying, timber
from pk_road_painted_stones import toned
from pk_sheet import OUT, picture_of
from pk_wall_painted_cut import keyed, lay_on
from pk_wall_painted_save import in_colours, save, written

FRAMES, WIDE, HIGH, LEFT = 10, 150, 72, 12
FRAME, HEAP = (140, 8, 233, 80), (252, 80, 364, 100)
DECK = (252, 108, 306, 142)
# the wings stand behind the posts, the struck ones too, and the heap lies through the gate
SHUT_AT, WINGS_AT, HEAP_AT = 28, 29, 28
# the first blow: how far a board has slid down, by its number, and the loose one that hangs over the gap: its number, column, row
SLID, HANGS = {1: 2, 2: 5, 5: 24}, (3, 66, 23)
# the second: what is left of these stands before the hole that the struck wings have at their foot
LEFT_OF = {4: 30, 5: 26}
# the third blow: how far each of them has jumped, to the right and down
JUMP = ((-2, -2), (3, -6), (8, -9), (7, -3))
# then every board state by state: its number, its first column and its first row
FALL = {
    4: ((0, 34, 26), (1, 44, 14), (2, 55, 24), (3, 63, 10), (4, 70, 25), (5, 80, 14)),
    5: ((0, 37, 34), (1, 49, 21), (2, 63, 34), (3, 74, 15), (4, 86, 32), (5, 101, 19)),
    6: ((1, 54, 34), (3, 83, 24), (5, 116, 29)),
    7: ((3, 90, 35), (5, 126, 42)),
}
# how many rows of the heap are still to come
TO_COME = {5: 14, 6: 9, 7: 4, 8: 1}
ROPE, ROPE_AT = ((58, 38, 26), (104, 66, 36), (158, 106, 54), (204, 150, 82), (236, 194, 124)), (40, 75, 115, 150, 185)
ROPE_ROWS, ROPES = (7, 24), ((0, 20), (73, 93))
COLOURS = 30


def lay_shut(on, slid):
    """The shut boards, so many rows lower each; what would be under the ground is not there."""
    for number, (board, column) in enumerate(boards_shut()):
        lay_on(on, board, SHUT_AT + column, HIGH - len(board) + slid.get(number, 0))


def frame():
    """The ropes are the pixels of their rows that are lighter and yellower than the posts."""
    art, out = keyed(SHEET, FRAME), timber(FRAME)
    straw = toned(art, ROPE, ROPE_AT)
    top, foot = ROPE_ROWS
    for left, past in ROPES:
        part = np.s_[top:foot, left:past]
        rope = art[part][..., 0] - art[part][..., 2] > 96
        out[part][rope] = straw[part][rope]

    return out


def wings(state):
    """What stands between the posts before the way is free."""
    on = np.zeros((HIGH, WIDE, 4))
    if state < 2:
        lay_shut(on, SLID if state else {})
    if state == 1:
        number, column, row = HANGS
        lay_on(on, timber(LOOSE[number]), column, row)
    if state == 2:
        lay_on(on, timber(STRUCK), WINGS_AT, HIGH - 56)
        for number, high in LEFT_OF.items():
            board, column = boards_shut()[number]
            lay_on(on, board, SHUT_AT + column, HIGH - high)
    if state == 3:
        for board, (right, down) in zip(boards_struck(), JUMP):
            lay_on(on, board, WINGS_AT + right, HIGH - 56 + down)

    return on


def state(number):
    on = wings(number)
    lay_on(on, frame(), LEFT, 0)
    if number > 4:
        lay_on(on, timber(HEAP), HEAP_AT, HIGH - 20 + TO_COME.get(number, 0))
    for board, left, row in FALL.get(number, ()):
        lay_on(on, flying(board), left, row)

    return on


def gate():
    return in_colours(np.concatenate([state(number) for number in range(FRAMES)], 1), COLOURS)


def deck():
    return timber(DECK)


if __name__ == '__main__':
    written(picture_of(gate()), OUT.parents[1] / 'sprites' / 'lake' / 'pk-gate.png')
    save('painted-trestle-48', deck(), 24, 'road')
