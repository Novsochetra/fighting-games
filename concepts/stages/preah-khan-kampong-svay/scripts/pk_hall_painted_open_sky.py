"""The open sky under the storm of the Fallen Galleries, row by row out of `gal-scene`."""
import numpy as np

from pk_wall_painted_cut import painting

SCENE, FAR = 'gal-scene', 'gal-far'
# so many rows higher than painted; the last columns of `gal-far` are a dark line
UP, WIDE = {SCENE: 17, FAR: 23}, {SCENE: 384, FAR: 381}
# the plate, and which of its columns is the painting's first: at camera 283 that is the screen's first
PLATE, FIRST = (640, 216), 163
# the open sky row by row: columns of `gal-scene` without a tree from its first row to that one, and in the split to the last
OPEN_ROWS, CLEAR, IN_THE_SPLIT = (84, 99, 108), (306, 314), (240, 250)
STRIP, DULL, DULLED = (0.95, 0.95, 1.0), (140, 98, 72), 0.14


def open_sky(rows):
    """The open sky under the storm of `gal-scene`, one colour a row, as painted; past its last row that goes on."""
    first, change, past = OPEN_ROWS
    art = painting(SCENE)
    own = [*np.median(art[first:change, slice(*CLEAR)], 1), *np.median(art[change:past, slice(*IN_THE_SPLIT)], 1)]

    return np.array(own)[np.clip(rows - first, 0, len(own) - 1)]


def strip():
    own = open_sky(np.arange(PLATE[1]) + UP[SCENE]) * STRIP

    return own + (np.array(DULL) - own) * DULLED
