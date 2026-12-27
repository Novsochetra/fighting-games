"""The raiders' second hoist, over the bay: post, arm, brace, stay and ropes of the hoist in `wall-scene-c`, turned over, the post
longer by its own painted rows, and under it the block in its ropes (`pk_hall_painted_load.py`). The full and the empty hoist are
the same picture but for what falls: the block and the ropes that go round it; the knot stays on its rope.

    ~/flux3-env/bin/python pk_hall_painted_hoist.py
"""
import numpy as np

from pk_hall_painted_load import SLING_AT, block, held, shown, wet
from pk_sheet import OUT, picture_of
from pk_wall_painted_cut import flip, lay_on, longer, under
from pk_wall_painted_grade import tone
from pk_wall_painted_pieces import tidied
from pk_wall_painted_save import in_colours, save, written
from pk_wall_painted_wood import guy, off_sky, post, stay

# offsets 206 to 306 of the zone, rows 88 to 176
SIZE = (100, 88)
# an hour later than on the wall: the wood drier and greyer, the ropes no longer gold
DUSK_WOOD, DUSK_ROPE = (0.88, 0.86, 0.84), (0.86, 0.84, 0.84)

# in the painting's own direction, the post at the right: first column and row of each part
POST, BEAM, BRACE, STAY, GUY = (48, 0), (0, 1), (29, 8), (55, 66), (28, 9)
# plain rows of the post that stand there once more, and the row they go in at
AGAIN, AT = slice(38, 45), 57
# the arm's own end, and where it goes on past the leg that is left out
ARM_END, ARM, ARM_ROWS = (249, 253), (270, 327), (41, 49)
# from the arm down to the post's foot: so many painted rows, and so many here
GUY_ROWS, GUY_LONG = 54, 78
# rope has so much more red than blue, wood has not; on the brace it is in its first columns
ROPE_RED, BESIDE_ROPE = 58, 8

# the ring on the arm, and the rope from it down to the end of its knot
RING, ROPE, RING_AT, ROPE_AT = (273, 41, 283, 57), (273, 66, 285, 79), (82, 0), (82, 16)
# where the block of 24 by 24 hangs, as the one that falls does
BLOCK_AT = (75, 42)


def arm():
    first, past = ARM_ROWS
    parts = [off_sky((left, first, right, past), 26, whole=False) for left, right in (ARM_END, ARM)]
    for part in parts:
        part[3:, :, 3] = 255

    return np.concatenate(parts, 1)


def tall_post():
    piece = post()

    return under(piece[:AT], piece[AGAIN], piece[AT:])


def brace():
    """Without the rope that runs down before it in the painting: it hangs elsewhere here."""
    piece = off_sky((295, 49, 316, 70), 40, whole=False)
    rope = piece[..., 0] - piece[..., 2] > ROPE_RED
    rope[:, BESIDE_ROPE:] = False
    piece[rope] = 0

    return tidied(piece)


def frame():
    on = np.zeros((*SIZE[::-1], 4))
    lay_on(on, tone(longer(guy()[:GUY_ROWS], GUY_LONG), DUSK_ROPE), *GUY)
    for piece, place in ((brace(), BRACE), (stay(), STAY), (arm(), BEAM), (tall_post(), POST)):
        lay_on(on, tone(piece, DUSK_WOOD), *place)

    return flip(on)


def ropes(box):
    return tone(off_sky(box, 26, whole=False), DUSK_ROPE)


def empty():
    return lay_on(lay_on(frame(), ropes(RING), *RING_AT), ropes(ROPE), *ROPE_AT)


def loaded():
    """The knot lies over the two ropes that come out of it."""
    (column, row), (aside, over) = BLOCK_AT, SLING_AT
    on = lay_on(empty(), held(), column + aside, row + over)

    return lay_on(on, ropes(ROPE), *ROPE_AT)


if __name__ == '__main__':
    # brought down to one set of colours together: as the stone falls nothing but the stone and its sling may change
    both = in_colours(np.concatenate([loaded(), empty()], 1), 40)
    for name, piece in zip(('hoist-loaded', 'hoist-empty'), np.split(both, 2, 1)):
        written(picture_of(piece), OUT / 'gallery' / f'{name}.png')
    for name, piece in (('crane-lintel', block()), ('crane-lintel-wet', wet())):
        save(name, piece, 40, 'gallery')
    for frame, piece in enumerate(shown()):
        save(f'crane-lintel-shown-{frame}', piece, 20, 'gallery')
