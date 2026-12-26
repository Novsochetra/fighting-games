"""What stands nearer than the road in the Four Pools: the dark roof of leaves at the screen's top
(np_zone_pools_roof.py), and reeds, ferns and roots in the shade of its lower corners, one group a screen.

A piece is set by the camera it is meant for: at `camera` its left edge is `screen` px across the view.
"""
from np_art import MISSION, graded, painting, pieces
from np_jade_ink import inked
from np_layers_temple_kit import canvas, flipped, put
from np_settle import settled
from np_zone_pools_roof import roof

FRONT = 1.25
PAD = 420
DIM = (0.58, 0.54, 0.4)
# the things in their painting, from the left
WATERSIDE = ('reeds', 'leaves', 'fern', 'roots', 'post')
# (camera, screen, piece, turned, the row its foot stands on)
GROUPS = [(-200, -20, 'roots', False, 222), (-200, 34, 'fern', False, 226), (-200, 4, 'leaves', True, 224),
          (60, 352, 'reeds', False, 224), (60, 322, 'fern', False, 226), (60, 290, 'leaves', True, 226),
          (250, -10, 'post', False, 224), (250, 24, 'fern', True, 225),
          (560, 324, 'reeds', True, 226), (560, 366, 'fern', False, 224), (560, 402, 'leaves', False, 226)]


def column(camera, screen, parallax):
    return round(screen + camera * parallax) + PAD


def growth():
    found = pieces(painting(MISSION / 'chatgpt/reeds-front.png', width=362, colours=24), gap=2, smallest=60, rows=True)

    return {name: settled(inked(graded(piece, multiply=DIM, saturation=0.7)), 0.025) for name, piece in zip(WATERSIDE, found)}


def front():
    out, plants = canvas(1700), growth()
    for camera, screen, name, turned, foot in GROUPS:
        piece = flipped(plants[name]) if turned else plants[name]
        put(out, piece, column(camera, screen, FRONT), foot)

    return out


def layers():
    return {'pool-canopy': roof(), 'pool-front': front()}
