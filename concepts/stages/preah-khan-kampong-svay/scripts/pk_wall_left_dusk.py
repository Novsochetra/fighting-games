"""The evening shade of the Outer Wall's left end. Every kind of stone keeps its own hue in it, as on the painted middle: it
only has less light."""
import numpy as np

from pk_wall_painted_cut import solid
from pk_wall_painted_lay import SIDES
from pk_wall_painted_stones import moved
from pk_wall_painted_tones import JOINTS, RAMPS

# so much of its painted light is left on a stone where no sun comes, and what the evening sky adds
SHADE, SKY = 0.7, np.array((5, 4, 3))
DUSK = {kind: tuple(tuple(int(tone) for tone in np.array(colour) * SHADE + SKY) for colour in ramp) for kind, ramp in RAMPS.items()}
DUSK_JOINTS = ((30, 24, 23), (43, 33, 29))


def filled(stones):
    """All that is no stone is joint, deepest away from them."""
    out = stones.copy()
    beside = np.any([moved(solid(stones), step) for step in SIDES], 0)
    for mask, colour in ((~beside, DUSK_JOINTS[0]), (beside, DUSK_JOINTS[1])):
        out[mask & ~solid(stones)] = (*colour, 255)

    return out


def dusky(on, light):
    """`light`, for every pixel: how much of its painted colour a stone keeps, 0 in the shade and 1 in the sun."""
    out = on.copy()
    for kind, ramp in RAMPS.items():
        for painted, dusk in zip(np.array(ramp, float), np.array(DUSK[kind], float)):
            found = (np.abs(on[..., :3] - painted).max(-1) < 1) & solid(on)
            out[found, :3] = dusk + (painted - dusk) * light[found][:, None]
    for painted, dusk in zip(JOINTS, DUSK_JOINTS):
        out[(np.abs(on[..., :3] - painted).max(-1) < 1) & solid(on), :3] = dusk

    return out
