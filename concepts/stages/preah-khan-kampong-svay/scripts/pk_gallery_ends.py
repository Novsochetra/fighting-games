"""The ends of the galleries' stones: paving worn round over two whole petals, a beam's end, and the cells of the
kit's atlas they stand in.
"""
import numpy as np

from pk_gallery_paving import BAND, PETALS, carving, shaded_front
from pk_sheet import clear
from pk_sheet_runs import CELL
from pk_sheet_stones import INK, SHADE, SUN, is_dark, mixed


def rounded_end(cell, hand, turns, walked=False):
    """One end of a cell of stone worn round: `turns` says, row by row, how many columns are gone. A line goes round
    it, the stone beside the line lit on the right, dusky on the left. A `walked` first row has no hole: it is inked."""
    out = (cell if hand == 'l' else cell[:, ::-1]).copy()
    colour, share = (SUN, 0.5) if hand == 'r' else (SHADE, 0.45)
    rock = np.zeros(out.shape[:2], bool)
    for y, gone in enumerate(turns):
        beside = max(gone, turns[y - 1] if y else gone, turns[y + 1] if y + 1 < len(turns) else gone)
        out[y, :gone] = 0 if y or not walked else [*INK, 255]
        out[y, gone:max(gone + 1, beside)] = [*INK, 255]
        rock[y, max(gone + 1, beside):max(gone + 1, beside) + 2] = True
    out = mixed(out, rock & ~is_dark(out), colour, share)

    return out if hand == 'l' else out[:, ::-1]


def narrow(petal):
    """A petal a column narrower, so two of them and their line end a band."""
    return np.delete(petal, 1, axis=1)


def band_end(hand):
    """Two whole petals at the end of the band, a column in from the paving's own end."""
    one, two = (carving(PETALS[kind]) for kind in ('whole', 'open'))
    line = np.zeros((BAND, 1, 4))
    line[:] = [*INK, 255]
    parts = [clear(BAND, 1), one, narrow(two)] if hand == 'l' else [narrow(one), narrow(two), line, clear(BAND, 1)]
    out = np.concatenate(parts, axis=1)
    out[-1, slice(0, 2) if hand == 'l' else slice(-2, None)] = 0

    return out


def paving_end(slab, hand):
    """The cell a run of paving ends in: its slab worn round, on two petals."""
    paving = shaded_front(rounded_end(slab, hand, [1, 0, 0, 0, 0, 0, 0, 1], walked=True))

    return np.concatenate([paving, band_end(hand)])


def tread_end(slab, hand):
    return shaded_front(rounded_end(slab, hand, [1, 0, 0, 0, 0, 0, 1, 2], walked=True))


def beam_end(beam_cell, hand):
    return rounded_end(beam_cell, hand, [1, 0, 0, 0, 0, 0, 1, 2])


def halves(left, right):
    """A cell with a left end and a right one: a stone or a pillar one cell wide."""
    return np.concatenate([left[:, :CELL // 2], right[:, CELL // 2:]], axis=1)


def topped_end(cell, lip):
    return np.concatenate([lip, cell])
