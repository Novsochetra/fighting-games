"""The Conduit's runnel over the step out of the painted films and crowns: it wells up out of the open joint
between two blocks of the walk, lies there still and dark, and is white only where it goes over the edge. Its
falls, each with its stone mouth, are np_zone_conduit_falls.py."""
import numpy as np
from PIL import Image

from np_spray import tinted
from np_water_bodies import slim
from np_water_join import placed, run_down, turned
from np_water_pieces import crowns, films

# what light there is falls through the broken vault, cool and green
DIM, QUIET = (0.66, 0.8, 0.8), 0.2
SIZE = (124, 34)
# how much of its light the water has from the pool to the edge, by column; the row of its face, over which there is
# spray only from the column SPRAY on
RUNS, FACE, SPRAY = [(0, 0.46), (30, 0.54), (62, 0.64), (82, 0.88), (90, 1)], 4, 80
STILL = np.array((0.74, 1, 1.02))
# the column of the joint it comes from, how far down that is wet, and what wet stone is darkened by
JOINT, SOAKED, WET = 25, 21, (12, 38, 42, 118)


def lying():
    """The water before it moves: a painted film and the same turned, its thin ends out."""
    still = Image.new('RGBA', SIZE)
    film = films()[0]
    for piece, left in ((turned(film), 1), (film, 28)):
        still.alpha_composite(placed(piece, SIZE, (left, 9 - piece.height)))

    return still


def stilled(water):
    pixels = np.asarray(water).astype(float).copy()
    columns = np.arange(SIZE[0])
    light = np.interp(columns, *zip(*RUNS))[:, None]
    pixels[..., :3] *= light * (STILL + (1 - STILL) * light)
    pixels[:FACE, :SPRAY] = 0

    return Image.fromarray(pixels.round().astype(np.uint8))


def soaked(water):
    """The stone that is wet round the still water, and down the joint it wells up from."""
    shape = np.asarray(water)[..., 3] > 0
    shape[:, SPRAY:] = False
    wet = shape.copy()
    for down, aside in ((1, 0), (1, 2), (2, -1), (3, 3)):
        wet |= np.roll(shape, (down, aside), (0, 1))

    wet[FACE + 1:SOAKED, JOINT:JOINT + 2] = True
    wet[FACE + 4:SOAKED - 7, JOINT + 2] = True
    wet[:FACE] = False
    out = np.zeros((*shape.shape, 4), np.uint8)
    out[wet] = WET

    return Image.fromarray(out)


def runnel(look):
    """Along the block's top, over its end, along the tread and down into the pool."""
    size = SIZE
    water = lying()
    film = films()[2 + look % 2]
    water.alpha_composite(placed(film, size, (62, 1)))
    out = soaked(water)
    out.alpha_composite(stilled(water))
    for left, top, foot, ahead in ((91, 9, 23, 0), (106, 22, 32, 17)):
        out.alpha_composite(run_down(slim(), (9, foot - top), look * 12 + ahead), (left, top))

    for left, foot, beat in ((100, 24, look), (113, 33, look + 2)):
        crown = turned(crowns()[beat % 2]) if beat % 4 > 1 else crowns()[beat % 2]
        out.alpha_composite(placed(crown, size, (left - crown.width // 2, foot - crown.height)))

    return out


def build():
    return {f'conduit-runnel-{look}': tinted(runnel(look), DIM, quiet=QUIET) for look in range(4)}
