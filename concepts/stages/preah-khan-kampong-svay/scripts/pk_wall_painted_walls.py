"""Lays the walls, the stair, the heap and the floor of the Outer Wall's painted screen."""
import numpy as np

import pk_wall_painted_plan as plan
from pk_wall_painted_beam import in_the_beam
from pk_wall_painted_courses import BREACH, FALLEN, GREAT, STUMP
from pk_wall_painted_cut import FIRST, HIGH, SCENE, cut, flip, lay, sheet, solid
from pk_wall_painted_edges import edged
from pk_wall_painted_lay import hung, jointed, laid, rimmed, wall_of
from pk_wall_painted_pieces import coping, overgrown, thing
from pk_wall_painted_stones import grown
from pk_wall_painted_tones import JOINTS, stone, toned
from pk_wall_painted_worn import worn

# the tops of the broken wall stand in the evening sun, its foot in the shade of the raiders' works
TOP, FOOT, FOOT_LIGHT = 90, 185, 0.8
HEAP_LIGHT, UNDER_LIGHT = 0.82, 0.9
EARTH_ENDS = 214
# the earth in a few flat tones, dark to light: its own light edge is the last two
EARTH = ((55, 32, 23), (72, 35, 22), (103, 56, 31), (133, 77, 41), (170, 101, 50), (240, 160, 74), (255, 198, 92))
EARTH_LIGHTS = (38, 57, 80, 104, 146, 192)
# the light edge itself, a single row, is no speckle
EDGE_ROWS = 2
# so many columns at an open end of a walk are its round corner
CORNERS = 5


def green(on, where, light=1.0):
    return overgrown(on, plan.MOSS.get(where, ()), plan.GREEN[where], light)


def walk(on, column, row, stones, free=()):
    """Copings with a dark joint between two of them, whose corners it fills, so no sky shows in a walked row. `free`: the
    corners of the whole walk that stand in the open."""
    for i, stone in enumerate(stones):
        piece = worn(coping(*stone), [one for one in free if i == (0 if one[1] == 'L' else len(stones) - 1)], column)
        joint = ~solid(piece)
        joint[:, CORNERS:-CORNERS] = False
        joint[:, -CORNERS:] &= stone != stones[-1]
        joint[:, :CORNERS] &= stone != stones[0]
        piece[joint] = (*JOINTS[1], 255)
        lay(on, piece, column, row)
        column += piece.shape[1] + 1
        if stone != stones[-1]:
            on[row:row + len(piece), column - 1 - FIRST] = (*JOINTS[1], 255)

    return on


def great_wall():
    return green(wall_of(GREAT, lambda _column, row: np.interp(row, (TOP, FOOT), (1, FOOT_LIGHT))), 'great')


def stump():
    """It stands on the rampart: its lowest joint closes against that."""
    on, floor = walk(rimmed(laid(STUMP)[0]), *plan.STUMP_WALK), plan.WALKS[0][1]
    first, last = np.flatnonzero(solid(on).any(0))[[0, -1]]
    on[floor:, first:last + 1] = 255
    on = jointed(on)
    on[floor:] = 0

    return on


def breach():
    """The broken face right of the tunnel, up to the gate: over the old stones there, with a joint of its own to them."""
    on = hung(BREACH)
    for line in plan.BREACH_WALKS:
        walk(on, *line)
    on = jointed(on)
    for column, row, *_stones in plan.BREACH_WALKS:
        inside = on[row + CORNERS:plan.BREACH_FOOT, column + CORNERS - FIRST:plan.GATE_FROM - FIRST]
        inside[~solid(inside)] = (*JOINTS[0], 255)
    beside = grown(solid(on), 1) & ~solid(on)
    beside[:, :plan.GATE_FROM - FIRST] = False
    on[beside] = (*JOINTS[1], 255)
    number, column, row = FALLEN
    lay(on, edged(stone(number)), column, row)
    on[..., :3] *= UNDER_LIGHT

    return on


def heap():
    on = walk(sheet(), *plan.LANDING)
    for name, kind, mirrored, column, row in plan.PILE:
        piece = thing(name, kind, mirrored) if kind else edged(stone(name))
        if name in plan.LOW_ENOUGH:
            piece = np.delete(piece, plan.LOW_ENOUGH[name], 0)
        # a block of `wall-things-2` has its dark side painted, a stone of the wall has none
        if not kind:
            on[grown(solid(lay(sheet(), piece, column, row)), 1) & solid(on)] = (*JOINTS[1], 255)
        lay(on, piece, column, row)
    on = jointed(on)
    on[..., :3] *= HEAP_LIGHT

    return in_the_beam(on)


def stair():
    x0, y0, x1, y1 = plan.WALL_UNDER
    under = great_wall()[y0:y1, x0 - FIRST:x1 - FIRST]
    under[..., :3] *= UNDER_LIGHT
    on = lay(sheet(), under, x0, y0)
    steps = sheet()
    for number, column, row in plan.STAIR_STANDS_ON:
        lay(steps, stone(number), column, row)
    for name, kind, column, row, free in plan.STAIR:
        walk(steps, column, row, ((name, kind),), free)
    steps = jointed(steps)
    on[solid(steps)] = steps[solid(steps)]

    return on


def old_road():
    """What stands in the earth, with the dark round it, and the yard's kerb before it."""
    on = sheet()
    for number, column, row in plan.ROAD:
        lay(on, edged(stone(number)), column, row)
    on[..., :3] *= UNDER_LIGHT
    earth = grown(solid(on), 1) & ~solid(on)
    earth[:plan.EARTH_FROM] = False
    on[earth] = (*EARTH[0], 255)
    for line in plan.KERB:
        walk(on, *line)

    return jointed(on)


def ground():
    on = sheet()
    for box, column, row, mirrored in plan.GROUND:
        whole = cut(SCENE, box)
        piece = toned(whole, EARTH, EARTH_LIGHTS, 3, 4)
        piece[:EDGE_ROWS] = toned(whole[:EDGE_ROWS], EARTH, EARTH_LIGHTS, 0)
        lay(on, flip(piece) if mirrored else piece, column, row)
    # the painting ends two rows over the screen's foot, and a shaken camera shows more
    on[EARTH_ENDS:HIGH] = on[EARTH_ENDS - 1:2 * EARTH_ENDS - 1 - HIGH:-1]
    road = old_road()
    on[solid(road)] = road[solid(road)]

    return green(on, 'ground')
