"""What the bank is laid of: the plates of `pk_baray_painted_plates.py`, and between them three old stones of the road's bridge
(`road-bridge` and its parts), no two of one size, each half sunk where it fell: other plates lie over its foot."""
import numpy as np

from pk_baray_painted_plates import broad, plate
from pk_road_painted_masonry import picked
from pk_wall_painted_cut import solid

# as in the lists of the road's walls: a stone's name, its kind, and how much wider and higher than painted
STONES = {'fallen': ('s50', 'rust'), 'long-stone': ('s49', 'umber'), 'flat-stone': ('b45', 'umber')}
# it was cut for a wall: so many pixels are worn off the right end of each of its rows, or in the mud it ends in one upright line
WORN = {'flat-stone': (0, 2, 2, 1, 0, 0, 0, 1, 1, 2, 3, 3, 0)}


def stone(name):
    art = picked(*STONES[name]).copy()
    for row, worn in enumerate(WORN.get(name, ())):
        art[row, np.flatnonzero(solid(art)[row])[-1] + 1 - worn:] = 0

    return art


def thing(name):
    return broad() if name == 'broad' else stone(name) if name in STONES else plate(name)
