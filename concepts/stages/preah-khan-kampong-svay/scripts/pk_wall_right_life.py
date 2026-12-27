"""What grows on the walks of the Outer Wall's right end: the dry tufts of `wall-things-2`, in four pictures, as the wind
bends them."""
import numpy as np

from pk_wall_painted_pieces import plant

# which plant, turned over or not
TUFTS = {'painted-tuft': ('tuft', True)}
# how many columns its upper, its middle and its lowest rows go to the left in each picture
BENDS = ((0, 0, 0), (1, 0, 0), (1, 1, 0), (2, 1, 0))
ROOM = 2


def bent(piece, bend):
    out = np.pad(piece, ((0, 0), (ROOM, ROOM), (0, 0)))
    for rows, by in zip(np.array_split(np.arange(len(piece)), len(bend)), bend):
        out[rows] = np.roll(out[rows], -by, 1)

    return out


def tufts():
    """The name and the art of every picture of them."""
    for name, (kind, mirrored) in TUFTS.items():
        for i, bend in enumerate(BENDS):
            yield f'{name}-{i}', bent(plant(kind, mirrored), bend)
