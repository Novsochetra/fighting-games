"""The roof of the tunnel at noon (`road/painted-tunnel-roof`): the timber end of the deck in `road-temple` on the head of its post,
two old planks over the hole, and past it the dike's own sandstone slabs on a beam of the same deck.

    ~/flux3-env/bin/python pk_road_painted_roof.py
"""
import numpy as np

from pk_road_painted_boards import SCENE_AT, TIMBER, timber
from pk_road_painted_stones import SCENE, slab, toned
from pk_wall_painted_cut import LUMA, cut, flip, lay_on, longer
from pk_wall_painted_save import save

ROOF, HIGH, WIDE = (252, 150, 364, 174), 64, 112
# the deck's end in the scene: its plank with the beam under it, and the head of the post, each its own box; the column and the
# rows of theirs that are there twice, as the roof is so much wider and thicker
END, HEAD, END_TWICE, HEAD_TWICE = (143, 113, 174, 128), (158, 120, 174, 134), (7, 10), (5, 8)
# the row of the end where its upper plank is over; and of the scene, where nothing of the deck is as light as the field
UPPER, LIT_TO, FIELD = 7, 119, 140
PLANKS = (32, 64)
# the beam under the slabs, which goes on turned over behind the dike, and its first row
BEAM, BEAM_AT = (207, 120, 250, 128), (64, 8)
# the slab, turned over: its name, first column, wider
SLABS = (('long', 64, 0),)
# a post in the sheet, and where the two stand: the first column, the first row, and as high as from there to the ground
POSTS = (((255, 117, 261, 142), 17), ((264, 117, 269, 142), 25))
UNDER, LONG = 24, 40


def of_the_deck(box):
    """Its timber, without the field beside a worn corner: under the lit edge of the planks only that is so light."""
    x0, y0, x1, y1 = box
    rows = np.arange(y0, y1)[:, None]

    return toned(cut(SCENE, box, lambda art: (art @ LUMA < FIELD) | (rows < LIT_TO)), TIMBER, SCENE_AT)


def end():
    """The plank and its beam lie before the open field, so what is beside the post's head there is none of theirs."""
    column, row = END_TWICE
    plank, head = of_the_deck(END), of_the_deck(HEAD)
    plank[UPPER:, :2] = 0
    plank = plank[np.r_[:row + 1, row:len(plank)]][:, np.r_[:column + 1, column:plank.shape[1]]]
    first, past = HEAD_TWICE
    head = head[np.r_[:past, first:len(head)]]
    on = np.zeros((UNDER, PLANKS[0], 4))
    lay_on(on, plank, 0, 0)

    return lay_on(on, head, PLANKS[0] - head.shape[1], UNDER - len(head))


def roof():
    on = np.zeros((HIGH, WIDE, 4))
    for box, column in POSTS:
        lay_on(on, longer(timber(box), LONG), column, UNDER)
    lay_on(on, end(), 0, 0)
    first, past = PLANKS
    lay_on(on, timber(ROOF)[:, first:past], first, 0)
    column, row = BEAM_AT
    beam = of_the_deck(BEAM)
    lay_on(on, np.concatenate([beam, flip(beam)], 1), column, row)
    for number, column, wider in SLABS:
        lay_on(on, flip(slab(number, wider)), column, 0)

    return on


if __name__ == '__main__':
    save('painted-tunnel-roof', roof(), 60, 'road')
