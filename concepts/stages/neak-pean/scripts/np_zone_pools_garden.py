"""The small things of the Four Pools' garden (`dress/pl-*`), each cut from its painting at the size it stands on the road, and the carved stones that lie on the pools' beds.
"""
from PIL import Image

from np_art import BACKDROPS, MISSION, graded, painting, pieces
from np_fit import folded
from np_jade_ink import inked
from np_pools_paint import stonework
from np_small_cut import lifted
from np_small_plants import LOTUS, SWAY
from np_zone_pools_moss import cushion
from np_zone_pools_pads import floating

# picture: its painting, that painting's width, and which of its things it is, counted row by row
THINGS = {'pl-jug': ('tile-pool-dress-r2b', 116, 7), 'pool-squirrel': ('life-small', 124, -1)}
# the great fern stands at the foot of the front's painting, dark against the light
FERN_WIDE = ('pool-front', 192, 3)
# the causeway's olive carp in the brown of the emptied pool's silt
CARP = {'brown': ((0.9, 0.9, 0.9), 0.5)}
STONES = {'pool-drum': 0, 'pool-lotus-stone': 1, 'pool-lintel': 2}


def found(name, width, number):
    return pieces(painting(name, width=width, colours=24), gap=1, smallest=24, rows=True)[number]


def sober(thing):
    return folded(graded(thing, multiply=(1, 1.02, 0.98), saturation=0.8), 16)


def waterplants():
    """The tall lotus in olive with brown rims: its painting's emerald is the hero's own colour."""
    lotus = lifted(SWAY, LOTUS[1], tall=62, colours=16)

    return {'pl-lotus-deep': folded(inked(graded(lotus, multiply=(1.16, 0.92, 0.74), saturation=0.6)), 14)}


def carp(kind, beat):
    """The causeway's carp as it is, but for its colour."""
    multiply, strength = CARP[kind]
    fish = Image.open(BACKDROPS / f'dress/cw-carp-{beat}.png').convert('RGBA')

    return folded(graded(fish, multiply=multiply, saturation=strength), 11)


def fallen(number):
    """One of the eight carved things of `drowned-things`, as the pools' own stone."""
    things = pieces(painting(MISSION / 'chatgpt/drowned-things.png', width=300, colours=24), gap=2, smallest=20)

    return folded(stonework(things[number]), 16)


def layers():
    out = {name: sober(found(*where)) for name, where in THINGS.items()}
    out['pl-fern-wide'] = folded(graded(found(*FERN_WIDE), multiply=(1.12, 0.9, 0.74), saturation=0.65), 16)
    out |= waterplants() | floating() | cushion()
    out |= {f'pool-fish-{kind}-{beat}': carp(kind, beat) for kind in CARP for beat in range(4)}
    out |= {name: fallen(number) for name, number in STONES.items()}

    return {f'dress/{name}': picture for name, picture in out.items()}
