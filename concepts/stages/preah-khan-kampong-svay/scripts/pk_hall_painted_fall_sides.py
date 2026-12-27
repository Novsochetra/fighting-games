"""The dim uneven edge of the outer wall at the left of the last screen of the fall, as it stands at the left of the landing: great
stones of the plain wall that run out through the screen's left edge, with a small one here and there. Higher up the hall's own
stones run out there, as a strip of other stones down all of it looks laid over them."""
import numpy as np

from pk_hall_painted_fall_lay import JOINT, bare, lay, single
from pk_hall_painted_fall_stones import LIGHT, STONE

# the first and the last row of the hall that has it, and no stone of it is wider
TOP, PAST, WIDE = 459, 684, 24
# from the landing's first row up: (number, columns it shows, kind)
STONES = (
    (-59, 17, 'umber'), (10, 14, 'brown'), (-66, 21, 'umber'), (14, 12, 'rust'), (-37, 16, 'umber'), (27, 20, 'brown'),
    (50, 22, 'umber'),
)
# rows of the joint between two of them; it is nearer than the wall, stands in no light, and the wall is dark beside it
OWN, JOINTED, DIMMER, BESIDE = 25, 2, 0.84, 2
# so much room for the part of a stone that lies outside the picture
OUTSIDE = 80


def jamb():
    """Rows `TOP` to `PAST`, and which of its pixels are its own."""
    out, foot = bare(PAST - TOP, WIDE), PAST - TOP - 1
    for at, (number, shows, kind) in enumerate(STONES):
        piece = single(number, kind, OWN)
        piece[..., STONE] = np.sign(piece[..., STONE]) * (at + 1)
        rows, columns = np.nonzero(piece[..., STONE] > 0)
        high = rows.max() - rows.min() + 1
        layer = bare(high, OUTSIDE + WIDE)
        lay(layer, piece[rows.min():rows.max() + 1], OUTSIDE + shows - (columns.max() - columns.min() + 1), 0)
        first = max(foot - high, 0)
        out[first:foot] = layer[high - (foot - first):, OUTSIDE:]
        foot -= high + JOINTED
        if foot <= 0:
            break

    return dim(out)


def dim(out):
    stone = out[..., STONE] > 0
    out[stone, LIGHT] *= DIMMER
    out[~stone] = (JOINT * DIMMER, 0, 0)
    ends = np.where(stone.any(1), WIDE - stone[:, ::-1].argmax(1), 0)
    ends = np.max([np.roll(ends, step) for step in range(-BESIDE, BESIDE + 1)], 0)

    return out, np.arange(WIDE) < np.minimum(ends + BESIDE, WIDE)[:, None]
