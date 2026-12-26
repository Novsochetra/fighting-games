"""What the raiders of the Four Pools hide behind: the mud they dug out of the holy pools, heaped on the
terrace with a spade and an empty basket (`pool-silt-cover`), and on the emptied bed under one full basket
(`pool-silt-low`). From ../chatgpt/rework/o-silt-b.png, few big clods; painted in chocolate and new cane, here
the mud is the grey-brown of a lake's bed and the cane is old.
"""
import numpy as np

from np_art import MISSION, graded, painting, pieces, trimmed
from np_layers_temple_kit import image, light_of, pixels
from np_settle import settled

PAINTING, COLOURS = str(MISSION / 'chatgpt/rework/o-silt-b.png'), 32
# the width each heap is cut at, as wide as the men behind it need; and the columns of bare mud that go out of
# the second one, where the clods on both sides are as high, as it has no more room before the raiders' bridge
HEAP, LOW, NO_ROOM = 148, 169, (38, 55)
# mud and iron, and cane, which is lighter and yellower than any mud
MUD, MUD_KEEPS = (1.0, 1.12, 1.05), 0.6
CANE, CANE_KEEPS = (0.88, 0.96, 0.84), 0.66
YELLOW, BRIGHT = 62, 112


def dried(piece):
    values = pixels(piece)
    red, _, blue = (values[..., i].astype(int) for i in range(3))
    cane = (red - blue > YELLOW) & (light_of(values.astype(float)) > BRIGHT)
    out = pixels(graded(piece, multiply=MUD, saturation=MUD_KEEPS))
    out[cane] = pixels(graded(piece, multiply=CANE, saturation=CANE_KEEPS))[cane]

    return settled(image(out), 0.03)


def heap(which, width):
    return trimmed(pieces(painting(PAINTING, width=width, colours=COLOURS), rows=True)[which])


def narrowed(piece):
    values = pixels(piece)
    first, last = NO_ROOM

    return image(np.concatenate([values[:, :first], values[:, last:]], axis=1))


def layers():
    return {'dress/pool-silt-cover': dried(heap(0, HEAP)), 'dress/pool-silt-low': dried(narrowed(heap(1, LOW)))}
