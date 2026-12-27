"""The old landing the ride begins at (`baray/old-landing`), world 1728 to 1840: the road's dike goes on over one last arch, through which
the lake is seen. It is laid like the bridge before it, of whole stones of `road-bridge` and its parts, two big piers with their feet
in the mud, a lintel on its springers, and sandstone slabs to walk on. Its end has given way: under the last slab one stone has slipped
back and the next stands out; the one that fell lies in the bank before it (`pk_baray_painted_bank_ends.py`). At its beginning it is
bound to the dike's own end (`pk_road_painted_end.py`) by one whole stone that lies over both.

    ~/flux3-env/bin/python pk_baray_painted_stage.py
"""
import numpy as np

from pk_baray_painted_tones import kept
from pk_road_painted_masonry import built, lay_stone, picked
from pk_road_painted_stones import JOINT
from pk_wall_painted_cut import lay_on
from pk_wall_painted_lay import jointed

WIDE, HIGH = 112, 59
# the game lays the picture's middle on the deck's, so what stands out past the deck's end has as much room before its beginning
BESIDE = 20
# the stone that lies over the dike's end and the landing: its name, its kind, its column and its row
BOND = ('b68', 'umber', -19, 35)
# name, kind, column, row, and how much wider and higher than painted: the piers, then the lintel and what it lies on
STONES = (
    ('b50', 'umber', 0, 11), ('s62', 'wine', 26, 11), ('s77', 'rust', 18, 34), ('s56', 'rust', 1, 47),
    ('b42', 'rust', 85, 11, 0, 1), ('b59', 'umber', 91, 31, 1), ('l48', 'brown', 89, 48, 1),
    ('b36', 'sand', 46, 11), ('s44', 'sand', 36, 20), ('s42', 'sand', 27, 26), ('b38', 'sand', 78, 20), ('s46', 'sand', 87, 26),
)
SLABS = (('2', 0, 0), ('1', 28, 0), ('7', 59, 0, 2), ('-3', 79, 0))
# no sky between the stones of the piers and over the arch
CLOSED = ((0, 9, 106, 20), (0, 20, 37, 26), (0, 26, 34, HIGH), (87, 20, 107, 31), (93, 31, 108, 48), (91, 48, 105, HIGH))


def stage():
    laid = built(((0, 0, WIDE + BESIDE, HIGH), STONES, SLABS, CLOSED))

    on = lay_on(np.zeros((HIGH, WIDE + 2 * BESIDE, 4)), laid, BESIDE, 0)
    name, kind, column, row = BOND
    lay_stone(on, picked(name, kind), BESIDE + column, row)
    # it lies in the wall like the others: no lake is seen beside it
    jointed(on[:, :2 * BESIDE], JOINT)

    return on


if __name__ == '__main__':
    kept('old-landing', stage(), 64, rounds=0)
