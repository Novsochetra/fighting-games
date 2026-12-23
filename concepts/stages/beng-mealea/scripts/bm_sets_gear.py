"""What goes with the hoist, out of hoist.png at its own pixels: its rope and its guide mast, strips that
tile upward, the box of stones that comes down as it goes up, the head frame over it and the winch."""
import numpy as np

from bm_props_matter import blank, drawn, lay
from bm_sets_cut import columns, cut, lined, matter, rows
from bm_sets_parts import ROPE, STRAND

NAMES = 'new_timber iron'


def rope():
    """Eight turns of the rope it hangs on, one over the other without a seam."""
    return drawn([STRAND[y % 3] for y in range(24)], ROPE)


def mast():
    """From the middle of one joint to the middle of the next but one, a lashing halfway."""
    cane = matter(cut('hoist', (278, 38, 288, 90)), 'bamboo')
    lay(cane, drawn(['rrmrmmdmdd', 'mrmmrmmddk', 'kkkkkkkkkk', 'rmrmmrmmdd', 'mmrmmdmddk'], ROPE), 0, 9)

    return cane


def counterweight():
    return lined(matter(cut('hoist', (180, 52, 230, 94)), 'new_timber stone iron'))


LEG = 10


def leg(box, tall, slope):
    """A slanting leg made longer: its rows, each from its own left edge, laid again along the slope."""
    whole = matter(cut('hoist', box), 'new_timber')
    firsts = (~np.isnan(whole.light)).argmax(axis=1)
    out = blank(LEG + round(abs(slope) * tall) + 1, tall)
    for y in range(tall):
        row = y % whole.height
        x = round(slope * y) if slope > 0 else round(slope * (y - tall + 1))
        grain = whole.light[row, firsts[row]:firsts[row] + LEG]
        out.light[y, x:x + LEG] = np.maximum(0.36, np.nan_to_num(grain, nan=0.36))
        out.light[y, x + 1] = max(0.8, out.light[y, x + 1])
        out.ink[y, x:x + LEG] = 'new_timber'

    return out


HEAD = (100, 122)
# each wheel's box, and its column in the frame: the hoist's rope runs down the first one's right rim
WHEELS = (((61, 122, 79, 147), 32), ((88, 122, 106, 147), 57))


def head_frame():
    """It stands behind the hoist, astride its shaft, its two wheels over the hoist's beam."""
    out = blank(*HEAD)
    long = HEAD[1] - 12 - 13
    lay(out, leg((37, 136, 60, 184), long, -0.13), 4, 13)
    right = leg((110, 136, 134, 184), long, 0.13)
    lay(out, right, HEAD[0] - 1 - right.width, 13)

    beam = matter(cut('hoist', (44, 118, 124, 131)), NAMES)
    # its own hangers come off: the wheels hang a little further along
    beam.light[3:, 22:31], beam.ink[3:, 22:31] = beam.light[3:, 34:43], beam.ink[3:, 34:43]
    beam.light[3:, 49:57], beam.ink[3:, 49:57] = beam.light[3:, 34:42], beam.ink[3:, 34:42]
    lay(out, beam, 10, 0)

    for box, x in WHEELS:
        lay(out, matter(cut('hoist', box), NAMES), x, 4)

    foot = matter(cut('hoist', (34, 187, 53, 199)), 'stone')
    for x in (0, HEAD[0] - 19):
        lay(out, foot, x, HEAD[1] - 12)

    return lined(out)


def winch():
    """The drum drawn in by a third, so a man can work it."""
    whole = matter(cut('hoist', (171, 144, 270, 197)), NAMES + ' rope')
    whole = columns(whole, ((0, 32), (47, 99)))

    return lined(rows(whole, ((0, 28), (34, 53))), but=('rope',))
