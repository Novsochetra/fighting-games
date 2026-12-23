"""Air one can see (smoke, dust) out of soft round puffs that run together: how much of the wall they
hide, and which of their sides has the light. Laid on in a few flat steps, never blurred."""
import numpy as np
from PIL import Image

from bm_fx_tools import on_grid
from bm_glow import threshold
from bm_pieces import labelled


def puffed(size, puffs, warp=0.0):
    """Puffs as (across, down, radius, dense), the far ones first: the cover of all together, 0 to 1, and
    how much each pixel faces the light at the upper left, -1 to 1, by the puff that is in front there."""
    width, height = size
    x, y = on_grid(width, height)
    x, y = x + (width - 1) / 2, y + (height - 1) / 2
    air, facing = np.zeros((height, width)), np.zeros((height, width))
    for across, down, radius, dense in puffs:
        left, top = (x - across) / radius, (y - down) / radius
        far = np.hypot(left, top) + warp
        body = np.clip((1.12 - far) * 2.6, 0, 1) * dense
        facing = np.where(body > 0.45 * air, -(0.5 * left + 0.86 * top) - 0.5 * warp, facing)
        air = 1 - (1 - air) * (1 - body)

    return air, facing


def stepped(air, covers, seam=2.4):
    """Which flat step of cover each pixel has, dithered over the seams; no speck stands alone."""
    at = np.clip(air, 0, 1) * (len(covers) - 1)
    part = np.clip((at % 1 - 0.5) * seam + 0.5, 0, 1)
    step = np.minimum(np.floor(at) + (threshold(*air.shape) < part), len(covers) - 1).astype(int)
    labels, _ = labelled(step > 0)
    step[np.bincount(labels.ravel())[labels] < 4] = 0

    return step


def laid(step, colours, covers):
    out = np.dstack([colours, np.asarray(covers)[step]]).round().astype(np.uint8)
    out[step == 0] = 0

    return Image.fromarray(out)
