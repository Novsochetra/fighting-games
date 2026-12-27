"""The colours of the Outer Wall's right end, beside those of the painted middle: the door's sandstone, and the
tower in the evening shade, with the last sun on its broken edges."""
import numpy as np

from pk_wall_painted_cut import LUMA, solid
from pk_wall_painted_sheets import SUN
from pk_wall_painted_stones import moved, spread
from pk_wall_painted_tones import JOINTS, RAMPS

# stones that stand against the evening, dark to light
SHADED = {
    'rust': ((54, 31, 23), (86, 47, 31), (108, 60, 37), (124, 71, 43), (148, 90, 54), (186, 118, 70)),
    'red': ((48, 27, 23), (75, 38, 29), (92, 46, 34), (106, 54, 39), (130, 70, 48), (168, 102, 66)),
    'wine': ((38, 24, 21), (56, 35, 29), (68, 42, 34), (79, 50, 39), (98, 64, 47), (138, 92, 62)),
    'brown': ((42, 29, 23), (62, 43, 32), (77, 54, 39), (90, 64, 45), (112, 80, 55), (150, 108, 70)),
    'sand': ((54, 39, 29), (84, 61, 43), (106, 78, 53), (122, 92, 62), (146, 112, 74), (186, 142, 90)),
}
# the same in the tower's foot, less red and one tone darker: raiders in red cloth stand before it
FOOT = {
    'rust': ((52, 36, 27), (70, 48, 35), (85, 58, 41), (97, 67, 47), (114, 81, 57), (150, 108, 73)),
    'red': ((50, 34, 27), (68, 45, 35), (82, 53, 40), (94, 61, 46), (112, 76, 56), (148, 102, 72)),
    'wine': ((44, 31, 27), (60, 42, 35), (72, 50, 41), (83, 58, 46), (100, 70, 54), (136, 95, 68)),
}
# what a lit edge of `calm` becomes: on the tower in the last sun, and where that no longer comes
LOW_SUN = ((178, 88, 44), (228, 132, 56), (250, 176, 84))
SKY_LIGHT = ((104, 62, 42), (140, 86, 54), (168, 108, 66))

# so much lighter than the pixel over it is a lit edge
EDGE = 8
SKY_JOINTS = ((46, 35, 29), (54, 41, 33))


def swapped(piece, usual, wanted, rows=slice(None)):
    """Every colour of one list for its fellow in the other, in these rows."""
    out = piece.copy()
    for old, new in zip(usual, wanted):
        found = (np.abs(piece[..., :3] - old).max(-1) < 1) & solid(piece)
        out[rows][found[rows], :3] = new

    return out


def healed(piece, mask):
    """Every pixel of a mask takes the nearest one beside it that is none of it."""
    out, own = piece.copy(), solid(piece)
    names = np.where(mask | ~own, 0, np.arange(1, own.size + 1).reshape(own.shape))
    near = spread(names, sum(own.shape))
    found = mask & (near > 0)
    out[found] = piece.reshape(-1, 4)[near[found] - 1]

    return out


def edges(piece, wanted, rows=slice(None)):
    return swapped(piece, SUN, wanted, rows)


def softer(piece):
    """The joints of what stands against the light sky: no black in it."""
    return swapped(piece, JOINTS, SKY_JOINTS)


def topped(piece):
    """No dark line over a lit edge: against the sky the light goes up to the last pixel."""
    out, own, light = piece.copy(), solid(piece), piece[..., :3] @ LUMA
    under = moved(light, (-1, 0))
    dull = own & ~moved(own, (1, 0)) & moved(own, (-1, 0)) & (under > light + EDGE)
    out[dull] = moved(piece, (-1, 0))[dull]

    return out


def in_shade(on):
    """Stones of the plain wall as those of the tower."""
    out = on
    for kind, tones in RAMPS.items():
        out = swapped(out, tones, SHADED[kind])

    return out
