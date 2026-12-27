"""The Boulder Thrower's stone, painted by PixelLab (`pixellab/stone`) after the one he holds: a chipped field stone that turns over in the
air (`pkBoulder`), what it goes to pieces in on the ground (`pkShards`, in the galleries' dust `pkShardsBrown`), and the piece that rolls on
(`pkShard`). The dust that a burst tears off the ground was painted for itself and lies behind the pieces.

    ~/flux3-env/bin/python pk_pixellab_stone.py
"""
import numpy as np

from pk_pixellab_strips import coloured, inks, packed, painted, without_specks
from pk_wall_painted_cut import solid

TURNS, ROLLS, IN_THE_AIR = 8, 8, (2, 2, 30, 30)
FLY, LIE = [f'up-{i}' for i in range(2, 5)] + [f'down-{i}' for i in range(1, 4)], 'down-4'
# those of the stone in his hands, and two between them
STONE = inks('#0f080f', '#211016', '#311818', '#41231f', '#4e2d27', '#5b463c', '#764934', '#7c5a4b', '#92755d', '#a98b70', '#b89a7b', '#cdb08a',
             '#e2c6a0', '#fadcae')
# the road's dry sand, and the ground of the galleries
SAND = inks('#8a5a34', '#ab8150', '#cda76c', '#e6ca95')
HALL = inks('#5f4229', '#72523a', '#936a47', '#be8f59')
SPECK, WIDE, DUSTS = 3, 144, 9


def stone(name, box=None):
    return coloured(without_specks(painted(f'stone/{name}', box), SPECK), STONE)


def stood(name):
    """It is laid by its lowest pixel, so that it neither sinks in the floor nor hangs over it."""
    piece = stone(name)

    return np.roll(piece, len(piece) - 1 - np.flatnonzero(solid(piece).any(1))[-1], 0)


def dust(step, ground):
    """The row it stands on was painted as one ruled line, and is cut off."""
    return coloured(painted(f'stone/dust-{step}', (0, -1, WIDE, 71)), SAND, ground)


def burst(ground):
    """The pieces lie still for two pictures before they crumble; there is no dust yet in the first."""
    pieces = [stood('up-1'), *map(stone, FLY), *[stood(LIE)] * 2, *(stood(f'crumble-{i}') for i in range(2, 5))]
    under = [0 * pieces[0], *(dust(step, ground) for step in range(DUSTS))]
    under += [under[0]] * (len(pieces) - len(under))

    return [np.where(solid(piece)[..., None], piece, low) for piece, low in zip(pieces, under)]


if __name__ == '__main__':
    packed('pkBoulder', [stone(f'turn-{i}', IN_THE_AIR) for i in range(TURNS)])
    packed('pkShard', [stood(f'roll-{i}') for i in range(ROLLS)])
    packed('pkShards', burst(SAND))
    packed('pkShardsBrown', burst(HALL))
