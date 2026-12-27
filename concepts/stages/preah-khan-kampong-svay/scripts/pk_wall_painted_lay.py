"""Lays whole stones of `wall-face-2` side by side, with the dark joint of that painting between them."""
import numpy as np

from pk_wall_painted_cut import FIRST, HIGH, WIDE, flip, lay, sheet, solid
from pk_wall_painted_edges import edged, lit
from pk_wall_painted_fitted import fitted
from pk_wall_painted_stones import closed_in, moved
from pk_wall_painted_tones import BREAKS, CLOSER, JOINTS, stone

# a joint has a stone so near on both its sides, and where it comes out into the open so much of it is a notch of sky
NEAR, NOTCH = 3, 2
SIDES = ((0, 1), (0, -1), (1, 0), (-1, 0))


def near_both(stones):
    """The air that has a stone near on both its sides: left and right, or over and under."""
    out = np.zeros_like(stones)
    for axis in (0, 1):
        before, after = [
            np.any([np.roll(stones, way * step, axis) for step in range(1, NEAR + 1)], 0) for way in (1, -1)]
        out |= before & after

    return out & ~stones


def around(mask):
    """The box of all that is in a mask. A sheet is far wider than any one wall, and most of it air."""
    rows, columns = np.flatnonzero(mask.any(1)), np.flatnonzero(mask.any(0))

    return (slice(rows[0], rows[-1] + 1), slice(columns[0], columns[-1] + 1)) if len(rows) else (slice(0), slice(0))


def jointed(on, colours=JOINTS):
    """Dark between the stones, deepest in its middle. Where a joint comes out at the wall's edge the sky begins in it."""
    box = around(solid(on))
    stones = np.pad(solid(on)[box], 8)
    joints = near_both(stones)
    joints |= closed_in(stones | joints) & ~stones
    for _ in range(NOTCH):
        air = ~stones & ~joints
        joints &= ~np.any([moved(air, step) for step in SIDES], 0)

    inside, beside = np.zeros(on.shape[:2], bool), np.any([moved(solid(on), step) for step in SIDES], 0)
    inside[box] = joints[8:-8, 8:-8]
    for mask, colour in ((inside, colours[0]), (inside & beside, colours[1])):
        on[mask] = (*colour, 255)

    return on


def picked(number, wider=0, higher=0, marked=False):
    """`-` before a stone's number: turned over. So many columns wider and rows higher, or fewer of them. `marked`: more of its
    painted marks are kept."""
    piece = stone(abs(number), CLOSER if marked else BREAKS)
    piece = flip(piece) if number < 0 else piece

    return fitted(piece, wider, higher) if wider or higher else piece


def laid(stones, light=lambda _column, _row: 1):
    """`stones`: (number, column, row), and what `picked` is told if a stone is not as painted. Gives them laid, and how much light
    falls on each by where its middle is, so that a stone is of one light."""
    on, shares = sheet(), np.ones((HIGH, WIDE))
    for number, column, row, *longer in stones:
        piece = picked(number, *longer)
        high, wide = piece.shape[:2]
        lay(on, piece, column, row)
        inside = shares[row:row + high, column - FIRST:column - FIRST + wide]
        inside[solid(piece)] = light(column + wide / 2, row + high / 2)

    return on, shares


def hung(stones):
    """Stones that stand before the dusk of the tunnel: each has its own light edge."""
    on = sheet()
    for number, column, row, *longer in stones:
        lay(on, edged(picked(number, *longer)), column, row)

    return on


def rimmed(on):
    """The low sun stands to the right: a stone in the open has its light on its upper edge, and a little on its right one."""
    air = ~solid(jointed(on.copy()))
    above, beside = [moved(air, step) for step in ((1, 0), (2, 0), (3, 0))], moved(air, (0, -1))

    return lit(lit(on, above[0] | above[1], 2), (above[2] & ~above[0] & ~above[1]) | beside)


def wall_of(stones, light=lambda _column, _row: 1):
    """A wall in the open."""
    on, shares = laid(stones, light)
    on = jointed(rimmed(on))
    on[..., :3] *= shares[..., None]

    return on
