"""The tones of the court right of the split tower. `gal-court` and its sheet are painted more evenly than `gal-tower-2`: with the
steps of the tower half of their marks would go, so here they are finer, and only a pixel all alone is speckle."""
import numpy as np

from pk_hall_painted_roof_stones import KINDS
from pk_hall_painted_stones import DEEP, JOINTS
from pk_wall_painted_cut import LUMA, solid
from pk_wall_painted_tones import calmed

# where one half tone goes into the next, in shares of the stone's middle light, and the half tones from there on
BREAKS = (0.62, 0.8, 0.92, 0.975, 1.025, 1.075, 1.16, 1.32, 1.6)
HALVES = np.array((0, 1, 2, 3, 4, 5, 6, 7, 8, 10))


def in_tones(piece, own, kinds, most=8, lonely=1):
    """`own`: every pixel's stone, 0 in the joints; `kinds`: the kind of each, from the first; `most`: the lightest half tone a
    stone may show, `lonely`: how many neighbours of its tone a pixel needs."""
    out, light = piece.copy(), piece[..., :3] @ LUMA
    joint = solid(piece) & (own == 0)
    out[joint, :3] = np.array(JOINTS, float)[np.searchsorted(DEEP, light[joint])]
    for number, kind in enumerate(kinds, 1):
        inside = own == number
        if inside.any():
            raw = np.searchsorted(BREAKS, light / np.median(light[inside]))
            tone = HALVES[calmed(raw, inside.astype(int), rounds=1, least=lonely)]
            out[inside, :3] = KINDS[kind][np.minimum(tone, most)][inside]

    return out


def nearest(art, ramp):
    """Every pixel's place in a ramp, the tone of it that is as light."""
    lights = np.array(ramp, float) @ LUMA

    return np.searchsorted((lights[1:] + lights[:-1]) / 2, art[..., :3] @ LUMA)
