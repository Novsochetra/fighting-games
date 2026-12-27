"""The rampart over the tunnel: the far wall in the dusk, the beam on it, the stones that stand before it, and the door."""
import numpy as np

import pk_wall_painted_plan as plan
from pk_wall_painted_beam import in_the_beam, under_the_rim
from pk_wall_painted_courses import FAR, JAMB, PIER, ROOF
from pk_wall_painted_cut import FIRST, LUMA, WORKS, beside, cut, lay, longer, solid, solid_rows, under
from pk_wall_painted_edges import quiet
from pk_wall_painted_lay import hung, jointed, laid
from pk_wall_painted_pieces import cracked, door
from pk_wall_painted_walls import green, walk
from pk_wall_painted_worn import facing_the_light

# how much of its own colour a stone of the far wall keeps, and the tone its light goes over into: far from every light, a
# green-brown, and beside the lamp or the beam. Then what every one of them has, and the two darks of a joint
IN_THE_COOL, IN_THE_WARM = (0.38, (0.24, 0.26, 0.19)), (0.66, (0.16, 0.11, 0.06))
LIFT, SHADE = np.array((6, 6, 4)), ((25, 22, 18), (34, 29, 23))
# how far the lamp and the beam warm a stone, and how much: the stones round the lamp have all of its light
LAMP_REACH, BEAM_REACH, BEAM_WARMS, LAMP_WARMS = (46, 32), 46, 0.5, 1.6
# the beam's middle on its first row, and how far it leans on every row down
BEAM_AT, BEAM_LEANS = (126, 252), 0.6
IN_THE_BEAM = 0.35
# the end of the left walk: rows and columns of the sheet
BY_THE_HOLE = (slice(112, 124), slice(230 - FIRST, 250 - FIRST))
# a prop of wall-scene-c down to where grass grows round it, the dark round it, and the part that goes on
PROP, POLE_FROM, AGAIN = (205, 150, 213, 186), 165, slice(14, 24)
# the beam on its head: a length of the hoist's own, with both its painted ends
HEAD = ((249, 44, 254, 49), (260, 44, 273, 49), (322, 44, 327, 49))
IN_THE_DUSK = 0.75
FLOOR = 192


def warmth(column, row):
    """How much of the fire's and the beam's light a stone has whose middle is there, 0 to 1."""
    lamp = 1 - np.hypot((column - plan.FLAME_AT[0]) / LAMP_REACH[0], (row - plan.FLAME_AT[1]) / LAMP_REACH[1])
    first, middle = BEAM_AT
    beam = 1 - abs(column - middle + (row - first) * BEAM_LEANS) / BEAM_REACH

    return min(max(lamp * LAMP_WARMS, beam * BEAM_WARMS, 0), 1)


def far_wall(stones=FAR, warm_at=warmth):
    """Small stones with thin joints and no light edges, each in one light of its own. `warm_at`: how much of a fire's or a
    beam's light a stone has whose middle is at that column and row, 0 to 1."""
    on, warm = laid(stones, warm_at)
    art, warm = quiet(on)[..., :3], warm[..., None]
    (cool_own, cool), (warm_own, glow) = IN_THE_COOL, IN_THE_WARM
    middle = (art @ LUMA)[..., None]
    dusk = (art * cool_own + middle * np.array(cool)) * (1 - warm) + (art * warm_own + middle * np.array(glow)) * warm
    dusk = (dusk + LIFT) * solid(on)[..., None]

    return jointed(np.dstack([dusk, on[..., 3]]), SHADE)


def pier():
    on = hung([stone for stone in PIER if stone[0]])
    for _none, column, row in (stone for stone in PIER if not stone[0]):
        lay(on, cracked(), column, row)

    return on


def rampart():
    front = hung(ROOF)
    stands = pier()
    front[solid(stands)] = stands[solid(stands)]
    for line in plan.WALKS:
        walk(front, *line)
    facing_the_light(front, BY_THE_HOLE)
    column, row, high = plan.DOOR
    front = jointed(lay(front, door(high), column, row))
    jamb = jointed(hung(JAMB))
    jamb[:, plan.BEHIND_THE_DOOR - FIRST:] = 0

    dusk = far_wall()
    wall = np.where(under_the_rim(dusk)[..., None], in_the_beam(dusk, IN_THE_BEAM), dusk)
    wall[:, plan.PIER_HIDES - FIRST:] = 0
    for piece in (jamb, front):
        wall[solid(piece)] = piece[solid(piece)]

    for middle, row in plan.PROPS:
        prop(wall, middle, row)

    return green(green(wall, 'rampart'), 'tunnel', IN_THE_DUSK)


def pole(high):
    """One painted pole, its middle longer or shorter."""
    whole = cut(WORKS, PROP)
    whole[..., 3] = solid_rows(whole[..., :3].sum(-1) > POLE_FROM) * 255.0
    wanted = high - len(whole)
    if wanted < 0:
        return under(whole[:AGAIN.start], whole[AGAIN.start - wanted:])

    return under(whole[:AGAIN.stop], longer(whole[AGAIN], wanted), whole[AGAIN.stop:])


def prop(on, middle, row):
    head = beside(*[cut(WORKS, box) for box in HEAD])
    below = pole(FLOOR - row - len(head))
    lay(on, below, middle - below.shape[1] // 2, row + len(head))
    lay(on, head, middle - head.shape[1] // 2, row)
