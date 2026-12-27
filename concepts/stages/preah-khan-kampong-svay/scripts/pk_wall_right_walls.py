"""The gate's own wall at the Outer Wall's right end: its face and the walk on it."""
from pk_wall_painted_chinks import chinked
from pk_wall_painted_cut import FIRST, lay, sheet, solid
from pk_wall_painted_edges import edged
from pk_wall_painted_lay import jointed, picked
from pk_wall_painted_pieces import overgrown
from pk_wall_painted_tones import JOINTS
from pk_wall_painted_walls import breach, walk
from pk_wall_right_courses import GATE, GATE_CHINKS, WORLD, on_screen

# the parapet's last stone, the tread that is left of the next one, and the terrace before the tower: (world column, walk
# row, copings of `pk_wall_painted_pieces.py`, the corners that stand free)
WALKS = [
    (4445, 104, (('cap', 'grey'),), ('TL', 'TR')),
    (4464, 120, (('w', 'sand'),), ()),
    (4478, 112, (('c', 'sand'), ('p', 'grey'), ('k', 'sand'), ('f', 'sand'), ('s', 'sand', -20)), ('TL', 'TR')),
]
# how much of its light the face has: in the shade of its own walk, and beside the door
FACE, BESIDE, DOOR = 0.95, 0.88, (4510, 4668)
# behind these rows and columns is wall: whatever of it is no stone is joint. The way through the gate stays open in it
BEHIND = ((120, 232, 4480, 4657), (130, 232, 4448, 4481))
WAY_IN = (138, 192, 4562, 4623)
# and the joint between the terrace and the first slab of the roof
TO_THE_ROOF = ((114, 126, 4640, 4649),)
# moss in its joints: (name, mirrored, world column, row)
MOSS = [('low', False, 4483, 180)]


def box(row, past, world, past_world):
    return slice(row, past), slice(world - WORLD - FIRST, past_world - WORLD - FIRST)


def closed(on, boxes, colour=JOINTS[1]):
    for one in boxes:
        part = on[box(*one)]
        part[~solid(part)] = (*colour, 255)

    return on


def light(column):
    return BESIDE if DOOR[0] < column + WORLD < DOOR[1] else FACE


def face():
    on = sheet()
    for number, column, row, *longer in on_screen(GATE):
        piece = edged(picked(number, *longer))
        piece[..., :3] *= light(column + piece.shape[1] / 2)
        lay(on, piece, column, row)
    on = closed(jointed(chinked(on, on_screen(GATE_CHINKS))), BEHIND)
    on[box(*WAY_IN)] = 0
    # the breach is drawn over it, and has its own joint to it
    on[solid(breach())] = 0
    for column, row, stones, free in WALKS:
        walk(on, column - WORLD, row, stones, free)
    closed(on, TO_THE_ROOF)

    return overgrown(on, [(name, mirrored, column - WORLD, row) for name, mirrored, column, row in MOSS])
