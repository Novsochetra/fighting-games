"""What is left of two jars of the Lily Moat that stand where a broken pot with its shards beside it (`pk_wall_painted_shards.py`) finds no
room: the neck of the tall one on the stump in the water, lying on what broke off it; and of the round one by the far winch the bowl of its
foot with one side still standing, jagged and high, the other gone down to a stub, and a shard of it on the next course. All are parts of the
painted heaps of `pk_dust_own.py` in the clay of the whole jar, and go into their cells of the sheet of breakables; run this again after
`pk_breakables.py`.

    ~/flux3-env/bin/python pk_moat_painted_shards.py
"""
import numpy as np
from PIL import Image

from pk_dust_own import things
from pk_moat_painted_keep import ASSETS, kept
from pk_own_grid import trimmed
from pk_wall_painted_cut import LUMA, lay_on
from pk_wall_painted_shards import CELL, like_the_whole

SHEET = ASSETS / 'sprites' / 'lake' / 'pk-breakables.png'
# the heaps are painted as at noon. A broad broken face keeps less, or it is the yellow of the jar's one highlight all over
DIMMED, BROAD_FACE, FACE = 0.72, 0.65, 130
# each piece: which heap, its columns and its rows there, and the boxes of it that are another shard's, by rows and columns of the heap
PIECES = {
    'neck': (5, slice(17, 36), slice(0, 19), ()),
    'bowl': (4, slice(6, 27), slice(0, 11), ((slice(7, None), slice(0, 8)), (slice(7, None), slice(25, None)),
                                             (slice(9, None), slice(0, 10)), (slice(9, None), slice(24, None)))),
    'side': (3, slice(11, 28), slice(0, 13), ((slice(0, None), slice(25, None)), (slice(8, None), slice(0, 16)))),
    'shard': (5, slice(34, 41), slice(14, 19), ()),
}
# by the cell it goes into: the cell of the whole jar, and what lies there from back to front, its first column in the cell and how many rows
# up; the shard lies on the course beside the jar's, eight rows higher
LEFT = {29: (42, (('neck', 15, 0),)), 25: (34, (('bowl', 14, 0), ('side', 14, 3), ('shard', 38, 8)))}


def cut(name):
    number, columns, rows, others = PIECES[name]
    heap = things('heap')[number].copy()
    for box in others:
        heap[box] = 0

    return trimmed(heap[rows, columns])


def in_its_clay(name, whole):
    piece = cut(name)
    dimmed = np.where(piece[..., :3] @ LUMA > FACE, BROAD_FACE, DIMMED) if name == 'side' else DIMMED

    return like_the_whole(piece, whole, dimmed)


def placed(sheet):
    wide, high = CELL
    for cell, (whole, pieces) in LEFT.items():
        on = np.zeros((high, wide, 4))
        for name, left, up in pieces:
            piece = in_its_clay(name, sheet[:, whole * wide:(whole + 1) * wide])
            lay_on(on, piece, left, high - up - len(piece))
        sheet[:, cell * wide:(cell + 1) * wide] = on

    return sheet


if __name__ == '__main__':
    kept(SHEET.stem, placed(np.array(Image.open(SHEET).convert('RGBA')).astype(float)), folder=SHEET.parent)
