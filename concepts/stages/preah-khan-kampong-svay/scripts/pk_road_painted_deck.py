"""The long timber deck on the bridge (`road/painted-trestle-96`): the beam of three planks that `road-bridge` has there, in the grey
timber of the gate, on the posts of the trestle in `road-temple-parts`, which the short one before the gate stands on.

    ~/flux3-env/bin/python pk_road_painted_deck.py
"""
import numpy as np

from pk_road_painted_boards import TIMBER, timber
from pk_road_painted_own import own
from pk_road_painted_stones import toned
from pk_wall_painted_cut import flip, lay_on, longer
from pk_wall_painted_save import save

# the beam in the scene, the columns of it that go, from joint to joint, and its tones by the light of the painted ones
BEAM, GONE, BEAM_AT = (98, 90, 224, 98), (68, 88), (30, 50, 66, 82, 98, 112, 140, 190)
# the posts of the trestle in its sheet, two pairs of them; and where each stands: its column, the pair, and whether it is turned over
TRESTLE, UNDER, POSTS = (252, 108, 306, 142), 8, ((2, 18), (37, 53))
HIGH, POSTS_AT = 41, ((4, 0, False), (45, 1, False), (87, 0, True))


def beam():
    x0, y0, x1, y1 = BEAM
    art = np.delete(own('road-bridge')[y0:y1, x0:x1], slice(*GONE), 1)

    return toned(np.dstack([art, np.full(art.shape[:2], 255.0)]), TIMBER, BEAM_AT)


def deck():
    plank, trestle = beam(), timber(TRESTLE)
    on = np.zeros((HIGH, plank.shape[1], 4))
    for column, pair, turned in POSTS_AT:
        posts = longer(trestle[UNDER - 1:, slice(*POSTS[pair])], HIGH - UNDER + 1)
        lay_on(on, flip(posts) if turned else posts, column, UNDER - 1)

    return lay_on(on, plank, 0, 0)


if __name__ == '__main__':
    save('painted-trestle-96', deck(), 24, 'road')
