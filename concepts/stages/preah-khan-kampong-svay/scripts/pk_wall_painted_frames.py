"""The small stone frames of the sluice and of the passage's end, in the dusk: a few flat tones of one sandstone, whose patches are
those of the painting, and the light the painting has on the lintel's upper edge."""
import numpy as np

from pk_wall_painted_cut import LUMA, solid
from pk_wall_painted_tones import calmed

# the joint, then dark to light
IN_THE_DUSK = ((34, 25, 21), (64, 44, 31), (84, 58, 40), (100, 70, 47), (124, 88, 57), (166, 118, 74))
# where the next tone begins, in shares of the frame's own stone, and how large a patch of one tone is at the least
SHARES, LEAST, ROUNDS = (12, 45, 85), 3, 3
# its lintel's first rows keep every pixel
EDGE_ROWS = 2


def framed(raw, line):
    """`line`: what is no lighter than this is the painted joint round it."""
    on, light = solid(raw), raw[..., :3] @ LUMA
    stone = on & (light > line)
    tone = np.searchsorted((line, *np.percentile(light[stone], SHARES)), light)
    patches = np.where(stone, np.maximum(calmed(tone, rounds=ROUNDS, least=LEAST), 1), 0)
    first = np.flatnonzero(stone.any(1))[0]
    edge = slice(first, first + EDGE_ROWS)
    patches[edge] = np.where(stone[edge], tone[edge] + 1, 0)

    return np.dstack([np.array(IN_THE_DUSK, float)[patches] * on[..., None], on * 255.0])
