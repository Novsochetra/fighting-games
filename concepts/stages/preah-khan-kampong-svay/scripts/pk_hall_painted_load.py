"""What the hoist of the Fallen Galleries lifts, out of `gal-roofs`: the worn block that lies on that sheet by itself, and round it
the ropes of the one that hangs there, down its sides and under its foot. The block is wet at its foot once it lies in the bay,
where the water shows it. `pk_hall_painted_hoist.py` saves them."""
import numpy as np

from pk_hall_painted_light import FRAMES, in_the_water, rocked
from pk_hall_painted_roof_lay import between
from pk_hall_painted_roof_stones import retoned
from pk_sheet import onto, palette_of
from pk_wall_painted_cut import keyed, lay_on, mended, solid
from pk_wall_painted_grade import tone

SHEET = 'gal-roofs'
# the block falls as so many pixels square, the joint round it among them
SIZE = 24

# the ropes on that sheet, from under the hook to under the block; the face of the block between them; the rows of the two side
# ropes that stand there once more, as our block is higher; and the first column and row of it all from the block's own
SLING, FACE, AGAIN, SLING_AT = (308, 28, 332, 64), (313, 42, 327, 60), slice(47, 50), (0, -15)
DUSK_ROPE, ROPE_COLOURS = (0.76, 0.78, 0.74), 12

# the line the water has wetted it to, column by column, and how much darker it is there
WET, WETTER = np.repeat((15, 16, 14, 15, 17, 16, 15), (4, 3, 5, 3, 4, 3, 2)), 1
# the strokes of the heap on the water of `gal-scene`: columns there, and how many of their rows
SHOWN, SHOWN_ROWS = (44, 68, 0), 9


def block():
    """The block of that sheet in the tones of our stones, with the marks of the plain wall's twentieth stone, its upper right
    corner broken off, its worn patch run out: mended by hand, so it is no longer cut here."""
    return mended('crane-lintel')


def wet():
    piece = block()
    rows = np.arange(SIZE)[:, None]

    return retoned(piece, solid(piece) & (rows >= WET), lambda tone: max(tone - WETTER, 0))


def sling():
    """The ropes alone."""
    x0, y0, x1, y1 = SLING
    piece = keyed(SHEET, SLING)
    left, top, past, foot = FACE
    piece[top - y0:foot - y0, left - x0:past - x0] = 0
    piece = np.concatenate([piece[:AGAIN.stop - y0], piece[AGAIN.start - y0:]])
    piece = tone(piece, DUSK_ROPE)

    return onto(piece, palette_of([piece], ROPE_COLOURS))


def held():
    """The block in its ropes, none of it out past them, and how many columns and rows from the block's own it begins."""
    ropes = sling()
    column, row = SLING_AT
    stone = np.zeros_like(ropes)
    lay_on(stone, block(), -column, -row)
    stone[~between(solid(ropes), 1)] = 0

    return lay_on(stone, ropes, 0, 0)


def shown():
    """The block on the water before it, picture after picture."""
    whole = in_the_water((SHOWN,))[:SHOWN_ROWS]

    return [rocked(whole, frame, ((0, 1, 0, -1), 3, 1)) for frame in range(FRAMES)]
