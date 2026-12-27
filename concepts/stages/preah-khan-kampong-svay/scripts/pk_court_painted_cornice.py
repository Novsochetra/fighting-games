"""The carved cornice of `court-scene` that lies along the whole wall of the Garuda Court; `pk_court_painted_wall` lays it on."""
import numpy as np

from pk_court_painted_cut import in_kind, of_the_scene, screen
from pk_wall_painted_cut import lay_on, solid

# its rows on the painting, which are the screen's, and how far it is moved to the left with the wall
ROWS, MOVED = (42, 63), -4
# its upper stones from joint to joint, and the kind of each; the carved band under them; and past which column each ends
STONES = ((0, 36, 'sand'), (36, 82, 'umber'), (82, 119, 'sand'), (119, 180, 'brown'), (180, 219, 'sand'), (219, 253, 'umber'))
UPPER, BAND, ENDS = 9, 'sand', (253, 249)
# the band lies in the shade of the stones over it: so many half tones
SHADED = 1


def cornice():
    top, foot = ROWS
    art = of_the_scene((0, top, ENDS[0], foot))
    art[UPPER:, ENDS[1]:] = 0
    rows, columns = np.mgrid[:foot - top, :ENDS[0]]
    out = in_kind(art, solid(art) & (rows >= UPPER), BAND, SHADED, 9)
    for left, past, kind in STONES:
        out = in_kind(out, (rows < UPPER) & (columns >= left) & (columns < past), kind, most=10)

    return lay_on(screen(), out, MOVED, top)
