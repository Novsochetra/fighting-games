"""The stone on the hoist's rope: as it hangs, the empty rope, and the stone where it has fallen, in the edge of the beam."""
import numpy as np

from pk_wall_painted_beam import in_the_beam
from pk_wall_painted_cut import lay, sheet
from pk_wall_painted_pieces import thing
from pk_wall_painted_wood import off_sky
from pk_wall_painted_works import FALLS, HANGS, RING, ROPE, SLING

# the painted stone is 27 by 27 and the game's 24 by 24: these plain columns and rows between its frame and its flower go
LEFT_OUT, ROWS_OUT = (3, 13, 24), (3, 13, 23)
# out of the beam's way it stands in the tunnel's dusk
DUSK = (0.8, 0.78, 0.78)


def stone():
    whole = thing('carved')

    return np.delete(np.delete(whole, LEFT_OUT, 1), ROWS_OUT, 0)


def hanging():
    """The stone in its sling before it falls."""
    on = lay(sheet(), off_sky((273, 41, 283, 57), 26, whole=False), *RING)
    lay(on, off_sky((268, 72, 288, 87), 30, whole=False)[:14], *SLING)

    return lay(on, stone(), *HANGS)


def hook():
    """The painting's ring, rope and knot, when the stone is gone."""
    on = lay(sheet(), off_sky((273, 41, 283, 57), 26, whole=False), *RING)
    lay(on, off_sky((276, 57, 280, 72), 30), *ROPE)

    return lay(on, off_sky((268, 72, 288, 87), 30, whole=False)[:7], SLING[0], ROPE[1] + 15)


def fallen():
    """The beam crosses its upper left corner and goes on before it; the rest of its front is in the dusk."""
    piece = stone()
    piece[..., :3] *= DUSK

    return in_the_beam(lay(sheet(), piece, *FALLS))
