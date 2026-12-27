"""The foot of the heap of cloud behind the Laterite Road. In `road-temple` it is one level line behind the gate; the same cloud is painted
in `road-far-first`, and there its foot is eaten into. Two of those bites are laid here, both where the gate's posts hide them in the
locked screen, so that the approved picture keeps its own pixels (`pk_road_painted_far.py` saves it).
"""
import numpy as np

from pk_road_painted_own import own
from pk_sheet import OUT, picture_of
from pk_wall_painted_cut import LUMA, there_and_back
from pk_wall_painted_save import in_colours, written

OTHER, CREAM = 'road-far-first', 190
# each bite: the columns of its painting, some of its middle left out for the narrower post, its first column in the locked screen, and
# the columns there whose open sky is seen in it
BITES = ((((278, 294),), 210, (168, 184)), (((246, 258), (263, 267)), 283, (333, 341)))
# their rows in that painting, and the first of them here
ROWS, TOP = (62, 66), 60


def bitten(land, before):
    """`before`: the columns that the picture has before the locked screen's first."""
    out, (top, foot) = land.copy(), ROWS
    here = out[TOP:TOP + foot - top, before:]
    for stretches, first, sky in BITES:
        columns = np.concatenate([np.arange(*stretch) for stretch in stretches])
        open_sky = own(OTHER)[top:foot, columns] @ LUMA < CREAM
        air = here[:, there_and_back(sky[1] - sky[0], len(columns)) + sky[0]]
        here[:, first:first + len(columns)][open_sky] = air[open_sky]

    return out


def save_bitten(name, land, colours, before):
    # the bites come last, or every pixel of the approved land would look for its colour among others
    written(picture_of(bitten(in_colours(land, colours), before)), OUT / 'road' / f'{name}.png')
