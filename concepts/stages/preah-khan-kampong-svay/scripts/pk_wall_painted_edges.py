"""The light on a stone of the painted screen: its worn upper edge, its right side toward the low sun, the shade under it, all
in the tones of its own kind."""
import numpy as np

from pk_wall_painted_cut import solid
from pk_wall_painted_stones import moved
from pk_wall_painted_tones import RAMPS


def toned_as(piece, mask, change, ramps=RAMPS):
    """The pixels of a mask in another tone of their own kind: `change` gives a tone's new number for its old one."""
    out = piece.copy()
    for ramp in ramps.values():
        for i, colour in enumerate(ramp):
            found = mask & (np.abs(piece[..., :3] - colour).max(-1) < 1)
            out[found, :3] = ramp[min(max(change(i), 0), len(ramp) - 1)]

    return out


def lit(piece, mask, steps=1):
    return toned_as(piece, mask, lambda tone: tone + steps)


def edged(piece):
    """A single stone with its light upper edge and its dark lower one."""
    air = np.pad(~solid(piece), 2, constant_values=True)
    over, second, beneath, right = [moved(air, step)[2:-2, 2:-2] & solid(piece) for step in ((1, 0), (2, 0), (-1, 0), (0, -1))]
    out = toned_as(piece, over, lambda tone: max(tone + 2, 4))
    out = lit(out, second & ~over)

    return lit(lit(out, right & ~over & ~second), beneath & ~over & ~second, -2)


def quiet(piece):
    """A stone in the dusk: no light edge and no dark one."""
    return toned_as(piece, solid(piece), lambda tone: min(max(tone, 1), 3))
