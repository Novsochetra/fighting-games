"""What he walks on in the lower hall and beside it: the kerbs of the floor, the heap of fallen stones between the bay and the
left roof, and the first stone of the broken stair. Whole stones, close to each other; every walked top is one straight line,
its light edge on the row over its walk row.

    ~/flux3-env/bin/python pk_hall_painted_ground.py
"""
import numpy as np

from pk_hall_painted_east_stones import picked as court_stone
from pk_hall_painted_roof_lay import closed, crowned, in_a_row, laid, shaded, without_slits
from pk_hall_painted_roof_stones import JOINT
from pk_wall_painted_cut import lay_on, solid
from pk_wall_painted_save import save

# (stone, kind), and how many columns wider and rows higher, side by side from the left
KERBS = {
    'low-kerb-west': ((128, 8), (('kerb-b', 'sand', 0, -2), ('kerb-d', 'wine', 0, -2), ('kerb-a', 'sand', 0, -2),
                                 ('kerb-h', 'grey', 0, -2), ('kerb-g', 'brown', 0, -2), ('kerb-c', 'rust', 0, -2))),
    'low-kerb-east': ((112, 8), (('kerb-m', 'brown', 0, -2), ('kerb-f', 'sand', 0, -2), ('kerb-k', 'rust', 0, -2),
                                 ('kerb-i', 'sand', 0, -2))),
}
# its walked stones, then those that carry them: (stone, kind, column, row), and how many columns wider and rows higher; and
# where he stands on it: (walk row, first column, past the last)
HEAP = {
    'size': (74, 66),
    'walked': (('long', 'rust', 16, 0), ('top-mid', 'sand', 48, 0), ('plain', 'sand', 0, 32, -7)),
    'under': (('heap-red', 'brown', 46, 11), ('heap-wine', 'wine', 34, 30),
              ('heap-ember', 'rust', 13, 32), ('heap-foot', 'brown', 0, 45), ('kerb-l', 'brown', 36, 53), ('kerb-j', 'brown', 14, 50)),
    # tilted, before the others, as they came to rest
    'leaning': (('lean-sand', 'sand', 15, 14), ('lean-rust', 'umber', 35, 15), ('-lean-brown', 'sand', 27, 42)),
    'walks': ((1, 18, 66), (33, 2, 18)),
}
STAIR = {
    'size': (40, 44),
    'walked': (('red', 'sand', 3, 0, -1),),
    'under': (('stair-left', 'rust', 4, 15), ('stair-right', 'brown', 14, 15)),
    'walks': ((1, 6, 38),),
}


# the stone under the stair's first is a worn block of the court from the column on where the split tower's screen ends: name,
# kind, columns wider, rows higher, and its first column and row
BLOCK, BLOCK_AT = ('wine-big', 'brown', 3, 3), (18, 16)
# from this row down it goes on into what that screen sees of the stone there
BLOCK_CORNER = 24


def kerb(size, stones):
    return closed(laid(size, in_a_row(0, 0, stones), crowned), ((1, 0, size[0]),))


def pile(size, walked, under, walks, leaning=()):
    """The lower stones first: those that are walked on lie on them."""
    on = laid(size, leaning, shaded, laid(size, under, shaded))

    return closed(without_slits(laid(size, walked, crowned, on), (0, 1)), walks)


def stair():
    out, (column, row) = pile(**STAIR), BLOCK_AT
    out[row:, column:] = 0
    block = shaded(court_stone(*BLOCK))
    lay_on(out[row:, column:], block[:, :out.shape[1] - column], 0, 0)
    joint = np.zeros(out.shape[:2], bool)
    joint[row - 1:row + len(block), column:] = ~solid(out)[row - 1:row + len(block), column:]
    joint[row:BLOCK_CORNER, column] = True
    out[joint] = (*JOINT[0], 255)

    return out


def pictures():
    return {**{name: kerb(*plan) for name, plan in KERBS.items()}, 'low-heap': pile(**HEAP), 'court-first-step': stair()}


if __name__ == '__main__':
    for name, piece in pictures().items():
        save(name, piece, 40, 'gallery')
        print(name, piece.shape[1], 'x', piece.shape[0])
