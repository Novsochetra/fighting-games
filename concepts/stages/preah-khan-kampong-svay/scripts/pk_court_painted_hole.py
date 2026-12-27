"""The place that is empty: the hole in the shape of a Garuda, and the wall round it. Wings, hands and crown with its two teeth of
stone are those of the scene, whole as they are painted; body and legs, and the stones between them, those of the sheet
`court-parts`. What Krut as stone would not cover is stone."""
import numpy as np

from pk_court_painted_cut import SHEET, off_the_sheet, screen
from pk_court_painted_soft import walled
from pk_court_painted_torn import crown
from pk_hall_painted_roof_stones import KEY
from pk_wall_painted_cut import lay_on, painting, solid
from pk_wall_painted_stones import grown, parts

# the stone one's box on the sheet, and where it lies on the screen: his feet stand with their middle on column 184, on the
# pedestal's upper edge
KRUT, KRUT_AT = (8, 8, 82, 95), (149, 61)
# the wall's box on the sheet, a column and a row of its hole, and the kinds of its stones by the numbers `stones_of` has for them
WALL, INSIDE = (94, 8, 208, 94), (50, 40)
KINDS = {0: 'brown', 1: 'umber', 2: 'brown', 4: 'brown', 5: 'umber', 6: 'sand', 7: 'umber', 8: 'brown', 9: 'rust', 10: 'umber',
         11: 'brown', 12: 'rust', 13: 'umber', 14: 'brown', 15: 'umber', 16: 'brown', 17: 'wine', 18: 'brown', 19: 'sand',
         20: 'umber', 21: 'brown', 22: 'umber', 23: 'brown', 24: 'brown', 25: 'rust', 26: 'brown', 27: 'umber', 28: 'sand',
         29: 'brown', 30: 'umber'}
# the evening is behind the wall: so many half tones less light on this side of it
SHADED = -0.5
# the figure's body and legs by columns and rows of that box, and where its first column and row lie on the screen; over the
# waist the hole is that of the scene
BODY, FIGURE, TOP, WAIST = ((30, 48, 72, 54), (20, 54, 80, 86)), 134, 62, 112
# the stones between the legs, and what is no more than so many pixels hangs in the air
BETWEEN, LOOSE = (38, 62, 60, 86), 90


def painted(there, inside):
    """The hole of a painting. `inside`: a column and a row of it."""
    found = parts(there)

    return found == found[inside[1], inside[0]]


def hole():
    """Where the evening is seen, on the screen."""
    x0, y0, x1, y1 = WALL
    art = painting(SHEET)[y0:y1, x0:x1]
    figure = painted(np.minimum(art[..., 0], art[..., 2]) - art[..., 1] > KEY, INSIDE)
    out = crown()
    out[WAIST:] = False
    for left, top, past, foot in BODY:
        out[TOP + top:TOP + foot, left + FIGURE:past + FIGURE] |= figure[top:foot, left:past]

    out &= covered()
    wall = parts(~out)
    names, counts = np.unique(wall[wall > 0], return_counts=True)
    # a stone in the air inside it has nothing to hang on
    for name in names[counts < LOOSE]:
        out |= (wall == name) & covered()

    return out


def covered():
    """Where the stone one is, and one pixel less all round: so no light is left at his edge."""
    there, (column, row) = solid(off_the_sheet(KRUT)), KRUT_AT
    inner, out = ~grown(~np.pad(there, 2), 1)[2:-2, 2:-2], np.zeros(screen().shape[:2], bool)
    out[row:row + there.shape[0], column:column + there.shape[1]] = inner

    return out


def between():
    left, top, past, foot = BETWEEN
    wall = walled(off_the_sheet(WALL), KINDS, SHADED)

    return lay_on(screen(), wall[top:foot, left:past], left + FIGURE, TOP + top)
