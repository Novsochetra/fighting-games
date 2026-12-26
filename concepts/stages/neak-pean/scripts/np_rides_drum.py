"""The well's head on the island: a stone drum that stands on the bed of the lake behind the paving. While
the raft climbs it is cut open, its water a column inside it (`ride/np-well-drum`, ChatGPT's
`rework/d-head`), and its dark mossy inside runs down into the shaft's between the feet of its pillars; once the water has gone over its rim np_zone_island_well.py lets it down behind the
paving's arches.

`np_rides.py drum`."""
import numpy as np
from PIL import Image

from np_rides_edges import aged, ends_under, in_waves
from np_rides_matter import saved
from np_rides_paint import GREY, brown_lined, calmed, whole

# the columns of the island's screen the paving's face is cut from
LEFT, RIGHT = 8, 136
WIDE = RIGHT - LEFT
# from its rim: the lake's line outside it, and as much of it as the screen shows
LAKE_LINE, FOOT = 32, 80
# the painting so wide that its opening is as wide as the water in it, the screen's columns 18 to 126,
# and the part of it on the screen
CUT_WIDE, CUT = 203, (28, 27, 196, 120)
# of that part: the columns between its pillars, the row its curb begins on, how far
# down its moss ends from side to side, and how much of the curb is left at each pillar: (rows, columns)
INNER, CURB, TORN = (19, 126), 79, (9, 6, 11, 4, 8, 12, 5, 7, 3, 9, 6, 10, 12)
FEET = (((-2, 2, 5, 9, 13), (0, 12, 8, 9, 4)), ((-2, 2, 6, 10, 13), (0, 7, 9, 5, 6)))
# the outer edges of the two pillars in the painting, `(first column, last)`, and where each goes in the drum's
# picture: the right pillar's at the opening's left side, so that both keep their light; and their rows
JAMBS, JAMB_ROWS = (((168, 196), 0), ((8, 20), 117)), slice(25, 92)
# the lotus petals that stand on them at the corners of the rim, whole
PETALS, PETAL_ROWS = (((168, 196), 0), ((8, 37), 117)), slice(0, 25)
# its painter's lines are black, which at this size makes balloons of its stones: a dark brown instead, only where
# its stone is, as the dark between the pillars stays dark
BLACK, BROWN = 46, np.array((74, 53, 38))


def run_down(cut):
    """The inside without the curb before it: its own moss once more under itself, down to a torn end."""
    left, right = INNER
    tall = len(cut) - CURB
    moss = np.roll(cut[CURB - tall:CURB, left:right][::-1], 37, 1)
    inside = np.concatenate([cut[:CURB, left:right], moss]).astype(float)
    inside[CURB:, :, :3] *= np.linspace(0.95, 0.85, tall)[:, None, None]
    kept = np.ones(inside.shape[:2], bool)
    kept[CURB:] = ends_under(inside[CURB:, :, :3], TORN, 1, 0.1, in_waves)

    for side, stands in (('left', FEET[0]), ('right', FEET[1])):
        rows = np.arange(len(cut)) - CURB
        wide = np.interp(rows, *stands).round().astype(int)
        columns = np.arange(right - left) if side == 'left' else np.arange(right - left)[::-1]
        foot = (rows[:, None] >= -2) & (columns[None] < wide[:, None])
        inside[foot], kept[foot] = cut[:, left:right][foot], True

    inside[~kept] = 0
    out = cut.copy()
    out[:, left:right] = inside

    return out


def soft_lined(picture, inside=None):
    values = np.asarray(picture).copy()
    dark = (values[..., 3] > 0) & (values[..., :3] @ GREY < BLACK)
    if inside:
        dark[:, slice(*inside)] = False

    share = (values[dark][:, :3] @ GREY / BLACK)[:, None]
    values[dark, :3] = (BROWN * (0.72 + 0.28 * share)).round()

    return Image.fromarray(values)


def drum():
    cut = whole('d-head', CUT_WIDE, 28, keyed=True)
    cut[..., :3] = calmed(cut[..., :3], 18)

    left, top, right, foot = CUT
    lined = brown_lined(Image.fromarray(aged(run_down(cut[top:foot, left:right])).astype(np.uint8)))

    return soft_lined(lined, INNER)


def jambs():
    """The broken courses at both sides of the opening, before its water: the painter's own outer edges of the
    two pillars, stepped inward."""
    left, top, *_ = CUT
    head = whole('d-head', CUT_WIDE, 28, keyed=True)
    head[..., :3] = calmed(head[..., :3], 18)
    out = np.zeros((CUT[3] - top, CUT[2] - left, 4))
    for parts, rows in ((JAMBS, JAMB_ROWS), (PETALS, PETAL_ROWS)):
        for (first, last), column in parts:
            out[rows, column:column + last - first] = head[top:CUT[3], first:last][rows]

    return soft_lined(brown_lined(Image.fromarray(aged(out).astype(np.uint8))))


def build():
    saved(drum(), 'np-well-drum', 48)
    saved(jambs(), 'np-well-jambs', 48)


if __name__ == '__main__':
    build()
