"""The hall he falls through, `wall/fall-shaft`.

684 rows of wall down to the landing of the Fallen Galleries, and 26 empty ones, where the landing's own wall already stands. Its
last rows are laid on one layer with what stands there, `_behind` and `_vault`: whole stones lie across the row between them. The
first rows are those of the Outer Wall's right end, kept as a picture; under them the plain wall goes on (`_fall_upper`)
with one blocked doorway (`_fall_door`), and the last screen is `gal-fall` (`_fall_foot`). One band of light goes down over all
of it (`_fall_light`), at the left of that last screen stands the outer wall's edge (`_fall_sides`). And one picture over it: the
stones that reach up over the kit's broken foot, `wall/fall-across` (`_fall_across`). The dust that goes down with him:
`pk_pixellab_roof_dust.py`.

    ~/flux3-env/bin/python pk_hall_painted_fall.py
"""
import numpy as np

from pk_hall_painted_behind import behind
from pk_hall_painted_dust import opened
from pk_hall_painted_fall_across import over_the_kit
from pk_hall_painted_fall_foot import FIRST, near
from pk_hall_painted_fall_lay import JOINT
from pk_hall_painted_fall_light import coloured, rgb
from pk_hall_painted_fall_sides import TOP as JAMB_TOP
from pk_hall_painted_fall_sides import WIDE, jamb
from pk_hall_painted_fall_stones import STONE
from pk_hall_painted_fall_wall import WALL, WIDTH, wall
from pk_hall_painted_roof_stones import DUSK
from pk_hall_painted_scene import FIRST as LAST_ROWS
from pk_hall_painted_scene import OVER
from pk_hall_painted_vault import vault
from pk_hall_painted_west_stones import AIR
from pk_sheet import OUT as GAME
from pk_sheet import onto, picture_of
from pk_wall_painted_old import old
from pk_wall_painted_save import written

# how many of the first rows are kept as they are
COURSES = 61
HEIGHT = 710
TARGET = GAME / 'wall'
# the colours it was approved in, kept as a picture: found anew they would move for a single other stone. The tones of the few wine
# stones come besides, as they are too few to be found
TONES_OF_IT = 'galleries/fall-shaft-tones'
# the column of the galleries' sky that stands at the screen's left edge as he lands (`shiftX` of its plate)
ASIDE = 150
# a strip of a stone no wider than this is none
SLIVER = 7
# behind the broken lower edge of the wall over it (`strip-seam.js`) old mossy stones showed as thin green slivers: there is its
# joint there, up to the stone in the light at its right
BEHIND_THE_SEAM, SEAM_JOINT = np.s_[43:61, :281], (30, 24, 23)
# and under the lowest stone of that wall at the left, which hangs over the first one here
UNDER_ITS_STONE = np.s_[61:68, :27]


def shaft():
    layer = wall().copy()
    front, there, gone = near()
    layer[FIRST:][there] = front[there]
    over = vault()[:OVER]
    torn_off = there[LAST_ROWS - FIRST:] & (over[..., STONE] == AIR)
    gone[LAST_ROWS - FIRST:] |= torn_off
    layer[LAST_ROWS:] = np.where(over[..., STONE:] != AIR, over, behind()[:OVER])
    edge, own = jamb()
    layer[JAMB_TOP:, :WIDE][own] = edge[own]
    without_slivers(layer[JAMB_TOP:], own)
    out = np.zeros((HEIGHT, WIDTH, 4))
    out[:WALL] = coloured(layer)
    out[FIRST:WALL][gone] = 0

    return out


def storm():
    """The galleries' own storm (`pk_hall_painted_sky.py`), turned over on the hall's last row: the ride has it go on under this
    picture the right way up, on the same columns."""
    sky = opened(GAME / 'gallery' / 'evening-early.png')[:WALL - FIRST, ASIDE:ASIDE + WIDTH]

    return sky[::-1]


def without_slivers(layer, own):
    """A stone of the wall that shows no more than a narrow strip beside the outer wall's edge is taken for its joint."""
    names, ends = layer[:, :2 * WIDE, STONE], own.sum(1)[:, None]
    wall = (names > 0) & (np.arange(2 * WIDE) >= ends)
    for name in np.unique(names[:, :WIDE][wall[:, :WIDE]]):
        rows, columns = np.nonzero(wall & (names == name))
        if columns.max() - ends[rows, 0].min() < SLIVER:
            layer[rows, columns] = (JOINT, 0, 0)


def whole_picture():
    """In its few colours, with the Outer Wall's courses and the storm in those they have."""
    out = shaft()
    whole = onto(out, np.concatenate([old(TONES_OF_IT)[0, :, :3], rgb(DUSK['wine'][2:5])]))
    open_air = whole[FIRST:WALL, :, 3] == 0
    whole[FIRST:WALL][open_air] = storm()[open_air]
    whole[:COURSES] = old('galleries/fall-shaft')[:COURSES]
    whole[BEHIND_THE_SEAM] = whole[UNDER_ITS_STONE] = (*SEAM_JOINT, 255)

    return whole


def across_picture(whole):
    """The stones over the kit's foot, in the colours of the hall they stand in."""
    layer, there, top = over_the_kit()
    out = coloured(layer, top)
    out[~there] = 0

    return onto(out, np.unique(whole[COURSES:FIRST].reshape(-1, 4)[:, :3], axis=0))[there.any(1)]


if __name__ == '__main__':
    hall = whole_picture()
    written(picture_of(hall), TARGET / 'fall-shaft.png')
    written(picture_of(across_picture(hall)), TARGET / 'fall-across.png')
