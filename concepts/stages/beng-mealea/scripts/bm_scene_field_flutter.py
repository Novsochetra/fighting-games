"""The butterflies of the Rubble Field, letter by letter: seen a little from the side, one wing over the other, its dark body
aslant between them. Each frame rides at its own height, so the way it goes is never a line."""
import numpy as np
from PIL import Image

from bm_kit_matter import ramp

INKS = {'gold': ramp('#3b3122', '#c79a3e', '#f3dc7a', '#fdf3bd'), 'orange': ramp('#3a2a20', '#a85a2a', '#e08a3c', '#f7c878')}
# k its body, a the shade of the wing, b the wing, c where the day strikes it
OPEN = ('cb.bb', '.bkb.', 'akaa.')
RAISED = ('.bcc.', '.bbb.', 'ka...', '.k...')
CLOSED = ('..cb.', '..bb.', '.ka..', 'k....')
DOWN = ('.k...', 'bbka.', 'cbaa.', '..a..')
# a beat of its way: (the wings, how far down it rides, how far on)
BEATS = ((OPEN, 5, 2), (RAISED, 3, 2), (DOWN, 1, 3), (OPEN, 0, 4), (CLOSED, 1, 4), (RAISED, 3, 3), (DOWN, 4, 2), (OPEN, 6, 2))
SIZE = (11, 11)


def flutter(ink, beat):
    wings, down, on = beat
    out = np.zeros((SIZE[1], SIZE[0], 4), np.uint8)
    for y, row in enumerate(wings):
        for x, mark in enumerate(row):
            if mark != '.':
                out[y + down, x + on] = (*INKS[ink]['kabc'.index(mark)].astype(int), 255)

    return Image.fromarray(out)


FLUTTER = {f'field-flutter-{ink}-{i}': lambda ink=ink, beat=beat: flutter(ink, beat) for ink in INKS for i, beat in enumerate(BEATS)}
