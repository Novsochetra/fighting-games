"""The raiders' load: three courses of worn blocks, no two alike, on the cross pieces of a sledge and tied down to them, the curl of
its runner free at the right, and on top the other half of the gate's leaf crown."""
import numpy as np

import pk_wall_left_plan as plan
from pk_wall_left_tones import carved, evened, of_the_sheet, sandstone, unlined
from pk_wall_left_wall import COLUMN
from pk_wall_painted_cut import FIRST, LEFT_SCENE, LEFT_THINGS, THINGS, WORKS, cut, keyed, lay, sheet, solid, solid_rows, there_and_back
from pk_wall_painted_edges import quiet
from pk_wall_painted_fitted import fitted
from pk_wall_painted_goods import OVER_THE_BEAM, ROPE, ROPE_LIGHTS, ROPE_TOP
from pk_wall_painted_lay import jointed, picked
from pk_wall_painted_pieces import COPINGS, coping
from pk_wall_painted_stones import moved
from pk_wall_painted_tones import JOINTS, toned
from pk_wall_painted_worn import worn

# the blocks by the sheets they are painted on; the rest of the load is copings of the wall, as high and as worn
BLOCKS = {
    'roped': (LEFT_THINGS, (9, 110, 50, 134)), 'plain': (LEFT_THINGS, (156, 110, 183, 134)), 'chipped': (THINGS, (196, 81, 226, 104)),
}
# across one of them a flat rope is painted: its rows go
FLAT_ROPE = {'roped': (10, 17)}
RUNNER, CROWN = (176, 8, 247, 17), (101, 9, 132, 45)
# the pale moss on one of them reads as a written letter once its colours are few: it takes the stone's own tones
MOSS = {'chipped': {(196, 176, 124): (164, 124, 82), (166, 146, 100): (164, 124, 82), (134, 117, 80): (120, 86, 58)}}
# the painted columns of the sledge: a longer way to its second tie and a shorter one to its third, so none is under a joint. Its
# rows: the rail, the dark under it and the runner once more each, or nobody sees that it is a sledge
SLEDGE_COLUMNS = np.r_[0:15, 13:10:-1, 12:15, 13:10:-1, 12:15, 18:42, 45:51, 57:71]
SLEDGE_ROWS = np.r_[0:6, 5:7, 6:9, 8]
# the row its rail begins at: the blocks lie on the cross pieces over that, dark between them, two rows of it
RAIL, DARK = 4, 2
# the raiders' wood as it is under their scaffold, and its worn edge, in the evening light
WOOD, WOOD_LIGHTS = ((38, 27, 22), (66, 48, 37), (92, 68, 49), (118, 91, 66), (164, 124, 80), (212, 158, 94)), (40, 58, 76, 92, 150)
# where a rope ends it goes round the sledge: the scaffold's own lashing
LASHING = (247, 183, 254, 188)
# what lies behind the curl is a stone of the great wall: so much of its light is left on it there
BEHIND_LIGHT = 0.5


def without_moss(name, piece):
    for moss, stone in MOSS.get(name, {}).items():
        piece[(piece[..., :3].round() == moss).all(-1), :3] = stone

    return piece


def block(name, wider):
    if name.lstrip('-') in COPINGS:
        return evened(worn(coping(name, wider=wider), ('TL', 'BL', 'TR', 'BR')))
    piece = keyed(*BLOCKS[name])
    if name in FLAT_ROPE:
        first, past = FLAT_ROPE[name]
        piece = np.concatenate([piece[:first], piece[past:]])

    return fitted(without_moss(name, evened(sandstone(unlined(piece)))), wider)


def courses():
    """The blocks, the lower ones in the shade of the others, and all that is between two of them dark."""
    on = sheet()
    for name, offset, row, wider, light in plan.LOAD:
        piece = block(name, wider)
        piece[..., :3] *= light
        lay(on, piece, offset - COLUMN, row)
    on = jointed(on)
    under = plan.SLEDGE[1] + RAIL
    on[under - DARK:under, [plan.LOAD[0][1] + 1 - COLUMN - FIRST, plan.LOAD_PAST - 1 - COLUMN - FIRST]] = (*JOINTS[0], 255)
    between = solid_rows(solid(on)) & ~solid(on)
    between[:plan.LOAD[-1][2] + 1] = False
    on[between] = (*JOINTS[0], 255)

    return on


def tied(on):
    """A rope goes over the upper edge and down to the sledge, once round it, with its shadow at its left."""
    ropes, over, lashing = sheet(), cut(WORKS, OVER_THE_BEAM), toned(cut(LEFT_SCENE, LASHING), ROPE, ROPE_LIGHTS, 0)
    for offset, row in plan.ROPES:
        down = over[ROPE_TOP:][there_and_back(len(over) - ROPE_TOP, plan.ROPES_PAST - row - ROPE_TOP)]
        lay(ropes, toned(np.concatenate([over[:ROPE_TOP], down]), ROPE, ROPE_LIGHTS, 0), offset - COLUMN, row)
        lay(ropes, lashing, offset - COLUMN - 2, plan.ROPES_PAST)
    shade = moved(solid(ropes), (0, -1)) & ~solid(ropes) & solid(on)
    on[shade, :3] *= 0.6
    on[solid(ropes)] = ropes[solid(ropes)]

    return on


def painted_sledge():
    offset, row = plan.SLEDGE
    sledge = toned(of_the_sheet(RUNNER), WOOD, WOOD_LIGHTS, 0)[SLEDGE_ROWS][:, SLEDGE_COLUMNS]
    on = tied(lay(courses(), sledge, offset - COLUMN, row))
    offset, row = plan.LOAD_CROWN

    return lay(on, carved(of_the_sheet(CROWN)), offset - COLUMN, row)


def painted_behind():
    """One quiet stone in the load's own shadow down to the ground, so that the curl stands free."""
    on = sheet()
    for number, offset, row, *longer in plan.BEHIND:
        lay(on, quiet(picked(number, *longer)), offset - COLUMN, row)
    on[..., :3] *= BEHIND_LIGHT

    return on
