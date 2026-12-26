"""The lotus that lies flat on the two full pools: single pads and a flower out of ChatGPT's
`rework/g-lake-plants`, seen from the side at the pools' own pixels, in the garden's old olive."""
import numpy as np
from PIL import Image

from np_art import graded
from np_fit import folded
from np_gallop_plants import BUD, OPEN, clumps

OWN = 10
# old leaves: less red than the painter's, and as dark as the moss of the kerbs
OLIVE = {'multiply': (0.98, 1.09, 0.78), 'saturation': 0.8, 'lift': -44}
# petals with a deep heart, pale only at their tips
CREAM = {'multiply': (1.34, 1.3, 1.16), 'saturation': 0.74, 'lift': -76}
# what each is cut of: the clump, its box there, what of it is another leaf's, and where it is in flower
CUTS = {
    'pl-lotus-flat': (OPEN, (0, 17, 42, 31), ((0, 0, 11, 8), (33, 0, 42, 8)), (11, 0, 30, 9)),
    'pl-pads-flat': (BUD, (0, 8, 19, 15), (), None),
}


def lying(which, box, others, flower):
    """A clump's own pixels in `box`, its leaves in olive and its petals in cream."""
    values = np.asarray(clumps(OWN)[which].crop(box)).copy()
    for left, top, right, foot in others:
        values[top:foot, left:right] = 0

    piece = Image.fromarray(values)
    out = graded(piece, **OLIVE)
    if flower:
        out.paste(graded(piece.crop(flower), **CREAM), flower[:2])

    return folded(out, 14)


def floating():
    return {name: lying(*cut) for name, cut in CUTS.items()}
