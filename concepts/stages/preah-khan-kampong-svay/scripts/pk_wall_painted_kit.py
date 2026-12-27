"""The stone of the Outer Wall's kit, `pk-wall`, where no picture lies over it: the courses that go on under the road's picture as
he falls past them, and the Dry Baray's landing. Its fill is laid of whole stones of the plain wall, and under them hang more of
those, no two so far down (`fill-pk-wall`, `fringe-pk-wall`). The cells of its coping, its corners and its foot are
those that `build/rework/old/` keeps, their slate in the brown and the red of the painted shade; under the wide ones lies one
dark course of low stones.

    ~/flux3-env/bin/python pk_wall_painted_kit.py
"""
import numpy as np

from pk_sheet import OUT, picture_of
from pk_wall_left_dusk import DUSK, DUSK_JOINTS, dusky
from pk_wall_painted_cut import LUMA, lay_on, solid
from pk_wall_painted_edges import edged
from pk_wall_painted_kit_courses import COURSES, FOOT, FRINGE, GOES_ON
from pk_wall_painted_lay import jointed, picked
from pk_wall_painted_old import old
from pk_wall_painted_save import written
from pk_wall_painted_stones import grown

WIDTH, HEIGHT = 512, 160
# how much of its painted colour a stone keeps: it lies between the wall in the evening light and that in its shade
LIGHT = 0.45
# the cells that keep their stones, and what is slate in them: as dark as this, with so much blue beside its red
CELLS, DARK, BLUE = ('kit-pk-wall', 'kit-pk-wall-low', 'mat-pk-wall', 'mat-pk-wall-low'), 80, 0.52
# what that becomes, dark to light, and the light each next one begins at
SHADE, LIGHTS = (*DUSK_JOINTS, *DUSK['wine'][:4]), (28, 36, 41, 46, 54)
# the first rows of the fringe are hidden in the foot it hangs from, and one joint is under that
ROOT, TALL = 4, 25
# the foot's rows in the wide cells, and the columns between two of its stones; the pale ledge that runs along it in the corners
FOOT_ROWS, JOINT, LEDGE, SHADE_ENDS = slice(32, 48), 2, (slice(74, 79), slice(16, 80)), 60


def closed(on):
    """What no stone lies on is joint, a little lighter along the stones."""
    joint = ~solid(on)
    rim = joint & np.any([np.roll(~joint, step, axis) for step, axis in ((1, 0), (-1, 0), (1, 1), (-1, 1))], 0)
    on[joint] = (*DUSK_JOINTS[0], 255)
    on[rim, :3] = DUSK_JOINTS[1]

    return on


def in_dusk(piece, light):
    return dusky(piece, np.full(piece.shape[:2], light))


def fill():
    """Whatever ends past one edge goes on at the other."""
    on = np.zeros((HEIGHT, WIDTH, 4))
    stones = [(LIGHT, line) for line in COURSES] + [(light, line) for light, *line in GOES_ON]
    for light, (number, column, row, *longer) in stones:
        piece = in_dusk(edged(picked(number, *longer)), light)
        for x in (column, column - WIDTH):
            for y in (row, row - HEIGHT):
                lay_on(on, piece, x, y)

    return closed(on)


def side_by_side(high, stones):
    """In one row that goes round with the fill: (the stone in the dusk, its row)."""
    on, column = np.zeros((high, WIDTH, 4)), 0
    for piece, row in stones:
        lay_on(on, piece, column, row)
        column += piece.shape[1] + JOINT
    if column != WIDTH:
        raise SystemExit(f'the stones are {column} wide')

    return on


def foot(past):
    """Down to this row, past which some of its stones still go."""
    return side_by_side(past, [(in_dusk(picked(number), 0), row) for number, row in FOOT])


def fringe():
    """Each by its lowest row: the rows of it that lie in the foot are not seen."""
    pieces = [(in_dusk(edged(picked(number, *longer)), 0), past) for number, past, *longer in FRINGE]
    on = side_by_side(TALL, [(piece, past - len(piece)) for piece, past in pieces])
    on = jointed(on, DUSK_JOINTS)
    on[ROOT] = (*DUSK_JOINTS[0], 255)
    over = foot(FOOT_ROWS.stop + TALL)[FOOT_ROWS.stop - ROOT:-ROOT]
    on[grown(solid(over), 1)] = (*DUSK_JOINTS[0], 255)
    on[solid(over)] = over[solid(over)]
    on[:ROOT] = 0

    return on[:max(past for _piece, past in pieces)]


def out_of_the_slate(name):
    art = old(f'ends-right/{name}').astype(float)
    light = art[..., :3] @ LUMA
    slate = solid(art) & (light < DARK) & (art[..., 2] > BLUE * art[..., 0])
    art[slate, :3] = np.array(SHADE, float)[np.searchsorted(LIGHTS, light[slate])]
    if name.startswith('mat'):
        art[FOOT_ROWS] = closed(foot(FOOT_ROWS.stop))[FOOT_ROWS]
    else:
        ledge = art[LEDGE]
        ledge[light[LEDGE] > SHADE_ENDS, :3] = SHADE[2]

    return art


def main():
    cells = [(name, out_of_the_slate(name)) for name in CELLS]
    for name, art in (('fill-pk-wall', fill()), ('fringe-pk-wall', fringe()), *cells):
        print(name, art.shape[1], 'x', art.shape[0])
        written(picture_of(art), OUT / f'{name}.png')


if __name__ == '__main__':
    main()
