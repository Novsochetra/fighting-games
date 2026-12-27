"""What he walks on at the left end: the landing over its sluice and the stair, copings over a face of few long stones, then the
yard's slabs in their earth, and the ledge over the yard."""
import numpy as np

import pk_wall_left_plan as plan
from pk_wall_left_dusk import dusky, filled
from pk_wall_left_sluice import sluice
from pk_wall_left_wall import COLUMN, moved_over, on_screen
from pk_wall_painted_chinks import chinked
from pk_wall_painted_cut import FIRST, HIGH, SCENE, cut, flip, lay, sheet, solid
from pk_wall_painted_edges import edged
from pk_wall_painted_lay import hung, jointed, picked
from pk_wall_painted_pieces import coping, overgrown
from pk_wall_painted_stones import grown
from pk_wall_painted_tones import toned
from pk_wall_painted_walls import EARTH, EARTH_ENDS, EARTH_LIGHTS, EDGE_ROWS, walk

# the lower corner of a step stands free. Its upper one is as square as the floor under it: so many rows are looked at, and they
# go on from so near
FREE, CORNER_ROWS, NEAR = ('BR',), 6, 4
# the face stands nearer than the long wall: so much of its painted colour is left on it, and on the road's stones in the earth
FACE_LIGHT, ROAD_LIGHT = 0.7, 0.8


def steps():
    on = sheet()
    for offset, row, stones in plan.STAIR:
        walk(on, offset - COLUMN, row, stones, FREE)

    return on


def squared(on, first, past, top):
    """Where a coping's corner is round the floor is not: there its own last pixels go on."""
    part = on[top:top + CORNER_ROWS, first - COLUMN - FIRST:past - COLUMN - FIRST]
    for _ in range(NEAR):
        for way in (1, -1):
            beside = np.roll(part, way, 1)
            beside[:, 0 if way > 0 else -1] = 0
            found = ~solid(part) & solid(beside)
            part[found] = beside[found]


def stones(aside=0):
    """All of the face. Those that reach into the old wall of the landing lie past the sheet's first column, unless all are laid
    so many columns `aside`."""
    on = chinked(hung(on_screen(plan.FACE, aside)), on_screen(plan.FACE_CHINKS, aside))

    return dusky(on, np.full(on.shape[:2], FACE_LIGHT))


def face():
    """The stones under the walks, dark between them down to the last row. Nothing of it stands over a walk."""
    on = filled(stones())
    kept, walks = sheet(), steps()
    masses = [mass for mass in plan.MASSES if mass[0] < plan.YARD[0]]
    for first, past, top, foot in masses:
        squared(walks, first, past, top)
        part = (slice(top, foot), slice(first - COLUMN - FIRST, past - COLUMN - FIRST))
        kept[part] = on[part]
    for piece in (sluice(), walks):
        kept[solid(piece)] = piece[solid(piece)]

    return kept


def earth():
    """The earth of the painted ground goes on from where that begins, turned over."""
    x0, y0, x1, y1 = plan.EARTH_BOX
    whole = flip(cut(SCENE, (x0, y0, x1, y1)))
    piece = toned(whole, EARTH, EARTH_LIGHTS, 3, 4)
    piece[:EDGE_ROWS] = toned(whole[:EDGE_ROWS], EARTH, EARTH_LIGHTS, 0)
    on = lay(sheet(), piece, plan.EARTH_PAST - COLUMN - piece.shape[1], plan.YARD[1])
    on[EARTH_ENDS:HIGH] = on[EARTH_ENDS - 1:2 * EARTH_ENDS - 1 - HIGH:-1]

    return on


def road():
    """What stands in the earth, with the dark round it, and the yard's slabs before it."""
    on = sheet()
    for number, offset, row in plan.ROAD:
        lay(on, edged(picked(number)), offset - COLUMN, row)
    on = dusky(on, np.full(on.shape[:2], ROAD_LIGHT))
    beside = grown(solid(on), 1) & ~solid(on)
    on[beside] = (*EARTH[0], 255)
    offset, row, stones = plan.YARD
    walk(on, offset - COLUMN, row, stones, FREE)

    return on


def painted_west():
    on = earth()
    for piece in (road(), face()):
        on[solid(piece)] = piece[solid(piece)]

    return overgrown(jointed(on), (), moved_over(plan.YARD_GREEN))


def painted_ledge():
    offset, row, stones = plan.LEDGE
    on = sheet()
    for name, at, top in plan.LEDGE_STANDS_ON:
        lay(on, coping(name), at - COLUMN, top)
    on[..., :3] *= plan.LEDGE_LIGHT
    walk(on, offset - COLUMN, row, stones, ('TL', 'BL', 'TR', 'BR'))

    return on
