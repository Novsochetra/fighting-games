"""The landing he falls onto and the arch under it: `gallery/landing-wall`, the wall behind him there and in the hall (`_behind`),
`landing-front` (`_west_fronts`), and behind that the inside of its arch with the raiders' lamp, `landing-arch` and `drain-lamp`.

    ~/flux3-env/bin/python pk_hall_painted_landing.py
"""
import numpy as np

from pk_hall_painted_behind import behind
from pk_hall_painted_fall_stones import LIGHT, STONE
from pk_hall_painted_keep import kept
from pk_hall_painted_scene import OVER, dark, in_colours, put, taken, tall
from pk_hall_painted_west_fronts import FLOORS, FOOT, PAGE, cut_out, fronts, hollow
from pk_hall_painted_west_lamp import lamps
from pk_hall_painted_west_light import in_the_shade_of, lit_from
from pk_hall_painted_west_stones import AIR, JOINT, TOP

# the jamb hides what is left of it; the hall's wall is behind its floor from the last row on
WALL_AT, WALL_FOOT = 14, 152
# the inside of the arch as the painting has it, whose stones stand there once more over and under it: (box, columns and rows it is
# moved, turned over), and how much of its light it has there
INSIDE, DIM = (((56, 145, 134, 190), -31, 40, False), ((56, 145, 134, 190), -31, -3, False), ((78, 161, 103, 172), -31, -17, True),
               ((103, 161, 116, 172), -27, -15, False)), 0.78
# its corners are painted black: stones of the wall round the arch are laid there first, (box, column, row, colour), so much of
# their light left
CORNERS, CORNER_DIM = (((151, 171, 176, 187), 21, 171, 'umber'), ((143, 140, 171, 154), 20, 157, 'brown'), ((31, 171, 50, 186), 92, 171, 'umber'),
                       ((143, 140, 171, 154), 87, 157, 'brown'), ((173, 145, 190, 154), 47, 187, 'umber'),
                       ((173, 145, 190, 154), 23, 187, 'umber'), ((173, 145, 190, 154), 90, 187, 'brown'),
                       ((59, 140, 75, 150), 71, 146, 'umber')), 0.62
# the lamp lights the stones, not the joints between them; and no more of all this than the ring hides
JOINT_DIM = 0.6
UNDER_THE_RING = slice(25, 103)
# the lowest course lies in the dark under the lamp's light: from this row on it has so much of its light, the joint over it is dark
# from side to side, and so is the one round the stone the lamp stands on
COURSE, LOWEST, OVER_IT, ROUND_THE_STONE = 187, 0.86, np.s_[185:187, :], np.s_[186:200, 62:87]
# the middle of the flame, how light the stones are round it, and the shade of the arch on what is behind it
FLAME, GLOW, SHADE = (74, 175), ((9, 1.9), (15, 1.45), (22, 1.15)), ((1, 0.8), (3, 0.9))


def wall(most=100):
    """`most`: no stone of it is lighter."""
    layer = behind()[OVER:OVER + WALL_FOOT, WALL_AT:].copy()
    layer[..., LIGHT] = np.minimum(layer[..., LIGHT], most)

    return in_colours(layer, TOP)


def inside():
    on = tall()
    dark(on, (UNDER_THE_RING.start, 142, UNDER_THE_RING.stop, FOOT))
    for box, column, row, kind in CORNERS:
        put(on, taken(PAGE, box), column, row, kind, CORNER_DIM)
    for box, across, down, turned in INSIDE:
        put(on, taken(PAGE, box, only=True), box[0] + across, box[1] + down, light=DIM, turned=turned)
    on[:, :UNDER_THE_RING.start] = on[:, UNDER_THE_RING.stop:] = 0
    on[on[..., STONE] < AIR, LIGHT] *= JOINT_DIM
    layer = lit_from(on[OVER:], FLAME, GLOW)
    layer[COURSE:, :, LIGHT] *= LOWEST
    for joint in (OVER_IT, ROUND_THE_STONE):
        layer[joint][..., LIGHT] = np.minimum(layer[joint][..., LIGHT], JOINT * JOINT_DIM)

    return in_colours(in_the_shade_of(layer, ~hollow(), SHADE)[:FOOT], TOP)


def main():
    kept('landing-wall', wall(), 60, camera=WALL_AT)
    kept('landing-arch', inside(), 32, camera=0)
    first, _past, row = FLOORS[0]
    kept('landing-front', cut_out(fronts(), first, FLOORS[1][1], row - 1), 56, camera=first, top=row - 1, anchor='left', behind=False)
    for i, one in enumerate(lamps()):
        kept(f'drain-lamp-{i}', one, 32, lamps(), camera=0, top=0)


if __name__ == '__main__':
    main()
