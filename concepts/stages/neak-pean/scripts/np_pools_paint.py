"""The Four Pools' new paintings (chatgpt/rework/o-*.png), each on its own pixels, and the few gentle
corrections that let them stand together: one multiply for a material, haze for what is far.
"""
from functools import lru_cache

from np_art import MISSION, graded, painting, pieces
from np_fit import folded, toward
from np_layers_temple_kit import image, pixels

REWORK = MISSION / 'chatgpt/rework'
# picture pixels to one of the art's
GRID = 4
# the gold-green air between the trees
AIR = (222, 222, 172)
# the middle tone of the garden's old stone and wood
MIDDLE = (134, 120, 92)


@lru_cache(maxsize=None)
def art(name, wide=None, colours=32, keyed=True):
    """The painting on its own pixels, or `wide` across."""
    path = REWORK / f'{name}.png'
    if wide is None:
        from PIL import Image
        wide = Image.open(path).width // GRID

    return painting(str(path), width=wide, colours=colours, keyed=keyed)


@lru_cache(maxsize=None)
def things(name, wide=None, colours=32, gap=2, smallest=40):
    """Its separate things, row by row from the left."""
    return tuple(pieces(art(name, wide, colours), gap=gap, smallest=smallest, rows=True))


def far_off(piece, share, tones, air=AIR):
    """As much of the air before a piece as lies between it and the road, in `tones` colours."""
    return folded(toward(piece, air, share), tones)


def settled(piece, share, tones=40):
    """The painting's hardest lights and darks a step nearer to one another, so that a road of many stones is
    one quiet ground under the raiders."""
    return far_off(piece, share, tones, MIDDLE)


def brickwork(piece):
    """Laterite: brown-red, not the paintings' brick red, which is the raiders' cloth."""
    return graded(piece, multiply=(1.08, 1.18, 1.06), saturation=0.72)


def stonework(piece, warm=False):
    """Kerbs and corners in the round sanctuary's honey, and the bricks among them as the walls'."""
    stone = pixels(graded(piece, multiply=(1.07, 1.02, 0.88) if warm else (1, 1.03, 0.96), saturation=0.84))
    brick = pixels(brickwork(piece))
    red, green, blue = (pixels(piece)[..., i].astype(int) for i in range(3))
    laterite = (red - green > (green - blue) * 2.2) & (red - green > red * 0.3)
    stone[laterite] = brick[laterite]

    return image(stone)
