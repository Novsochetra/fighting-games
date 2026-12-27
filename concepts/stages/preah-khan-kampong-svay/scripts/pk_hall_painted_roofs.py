"""The two flat roofs of the Fallen Galleries and the two weak stretches that hang on them. A roof is one course of worn slabs,
no two alike, whose light edge is one straight line on the row over its walk row, and under it a dark course of low stones in
the slabs' shade. A weak stretch is two slabs with three broad broken blocks still hanging under them, each with a level underside.

    ~/flux3-env/bin/python pk_hall_painted_roofs.py
"""
import numpy as np

from pk_hall_painted_roof_lay import closed, crowned, in_a_row, laid, shaded, without_slits
from pk_hall_painted_roof_stones import JOINT
from pk_wall_painted_cut import lay_on, solid
from pk_wall_painted_save import save
from pk_wall_painted_stones import moved

# a stretch in its frame: 66 by 92, the walk line on row 14, one column of the frame before the span. The three frames are the
# same: on stone the game draws the cracks itself, and one that falls is in chunks at once
FRAME, FRAMES, AT, STRETCH, SPRITES = (66, 92), 3, (1, 13), 49, '../../sprites/lake'
# the dark course under the slabs: its first row, how light it is beside the open, and its lightest tone
UNDER, DIM, DIMMEST = 14, 0.7, 3
# under this row of a stretch are its broken stones
HANGS_FROM = 9
# the broken stones hang in the slabs' shade, but have some light from the split
HUNG, HUNG_MOST = 0.92, 3
# and the line round them is darker than a joint of the wall behind: they hang before it
HUNG_SHADE = 0.72

# (stone, kind), and how many columns wider and rows higher: side by side from the left
ROOFS = {
    'low-roof-west': {
        'size': (86, 23),
        'slabs': (('holed', 'rust'), ('great', 'sand'), ('end', 'sand')),
        'under': (4, ((15, 'brown', 1, -2), (29, 'wine'), (35, 'brown'))),
        # the wine-red stone has two holes one over the other like a pair of eyes: what is beside the low one goes over it
        'filled': (56, 20, 58, 22),
    },
    'low-roof-east': {
        'size': (66, 23),
        'slabs': (('broad', 'sand'), ('chipped', 'brown', -1)),
        'under': (3, ((14, 'brown', 0, -2), (16, 'wine', 0, -2))),
    },
}
# the stone of the roof it hangs on, with the column of its left, so that there is a joint between the two; its own slabs from
# their first column on; the stones under them: (stone, kind, column, row), and how many columns wider and rows higher
STRETCHES = {
    'pk-slab': {
        'beside': ('end', 'sand', -11),
        'slabs': (1, (('ember', 'rust', -1), ('cracked', 'sand'))),
        'hung': (('kerb-l', 'brown', 3, 14), ('stair-small', 'umber', 36, 14, -5), ('kerb-g', 'umber', 9, 24)),
    },
    'pk-slab-b': {
        'beside': ('broad', 'sand', 49),
        'slabs': (0, (('even', 'grey', -1), ('square', 'rust'))),
        'hung': ((67, 'brown', 2, 14, -4, -2), ('-kerb-k', 'umber', 19, 14, -11), ('-16', 'brown', 2, 24, 0, -1)),
    },
}
# he stands on the second row of each, and so much of the roof on either side is laid with it, for the joint
WALK, BESIDE = 1, 12


def in_the_shade(light, most):
    def finish(piece):
        out = shaded(piece, most)
        out[..., :3] *= light

        return out

    return finish


def roof(size, slabs, under, filled=(0, 0, 0, 0)):
    left, stones = under
    on = laid(size, in_a_row(left, UNDER, stones), in_the_shade(DIM, DIMMEST))

    whole = without_slits(closed(laid(size, in_a_row(0, 0, slabs), crowned, on), ((WALK, 0, size[0]),)))
    left, top, past, foot = filled
    whole[top:foot, left:past] = whole[top:foot, 2 * left - past:left]

    return whole


def stretch(beside, slabs, hung):
    size = (STRETCH + 2 * BESIDE, FRAME[1] - AT[1])
    (name, kind, column), (left, stones) = beside, slabs
    row = [(name, kind, column + BESIDE, 0), *in_a_row(left + BESIDE, 0, stones)]
    on = laid(size, [(name, kind, column + BESIDE, *rest) for name, kind, column, *rest in hung], in_the_shade(HUNG, HUNG_MOST))

    whole = closed(laid(size, row, crowned, on), ((WALK, BESIDE, BESIDE + STRETCH - 1),))[:, BESIDE:BESIDE + STRETCH]

    return outlined(whole)


def outlined(piece):
    """The dark of a joint all round what hangs, two rows of it below, so that it hangs before the wall behind it."""
    there = solid(piece)
    ring = np.any([moved(there, step) for step in ((1, 0), (2, 0), (0, 1), (0, -1), (1, 1), (1, -1))], 0) & ~there
    ring[:HANGS_FROM] = False
    piece[ring] = (*(np.array(JOINT[0]) * HUNG_SHADE), 255)

    return piece


def in_frames(piece):
    frame = np.zeros((*FRAME[::-1], 4))
    lay_on(frame, piece, *AT)

    return np.concatenate([frame] * FRAMES, 1)


def pictures():
    return {name: roof(**plan) for name, plan in ROOFS.items()}, {name: stretch(**plan) for name, plan in STRETCHES.items()}


if __name__ == '__main__':
    roofs, stretches = pictures()
    for name, piece in roofs.items():
        save(name, piece, 40, 'gallery')
        print(name, piece.shape[1], 'x', piece.shape[0], 'holes on the walk row:', (~solid(piece)[1]).sum())
    for name, piece in stretches.items():
        save(name, in_frames(piece), 40, SPRITES)
        rows = np.flatnonzero(solid(piece).any(1)) + AT[1]
        print(name, 'rows', rows[0], 'to', rows[-1], 'holes on the walk row:', (~solid(piece)[1, :48]).sum())
