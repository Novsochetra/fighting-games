"""What the raiders' lantern lights of the vault it hangs in: the inside of the arch and its two piers, the face of the
ring less, each brick by its own colour and never more than some twenty rows from the flame. Light on black, to be
added, each frame another reach of it."""
import numpy as np
from PIL import Image

from pd_zone_terraces_vaults import LANTERN_VAULT, first_terrace
from pd_zone_terraces_wall import GROUND

# where the flame is in the zone, and what is lit round it: its left end, its top row, its size
FLAME = (306, 169)
LIT = dict(left=268, top=136, size=(76, 64))
WARM = np.array((0.98, 0.52, 0.16))
# how far it reaches past the arch's nearest brick in each frame
REACH = (26, 24, 27, 23)


def lamplight(frame, wall):
    """In four flat steps, as every other light on the wall."""
    middle, wide, spring, crown = LANTERN_VAULT
    here = np.s_[LIT['top'] - wall.top:LIT['top'] - wall.top + LIT['size'][1], LIT['left'] - wall.left:LIT['left'] - wall.left + LIT['size'][0]]
    rows, columns, solid = wall.row[here], wall.x[here], wall.solid[here]
    across, up = columns + 0.5 - middle, GROUND - rows - 0.5 - spring
    inside = (across / (wide / 2)) ** 2 + (np.maximum(up, 0) / (crown - spring)) ** 2 < 1
    far = np.hypot(columns - FLAME[0], (rows - FLAME[1]) * 0.9)
    share = np.clip(1 - (far - 20) / REACH[frame], 0, 1) * np.where(inside, 1, 0.42) * solid
    steps = np.ceil(share * 4 - 0.35).clip(0, 4) / 4
    light = (wall.rgb[here] * 0.62 + 34) * WARM * steps[..., None]

    return Image.fromarray(np.dstack([light, np.where(steps > 0, 255, 0)]).round().clip(0, 255).astype(np.uint8))


def lit_vault():
    wall = first_terrace()

    return {f'lamplight-{frame}': lamplight(frame, wall) for frame in range(len(REACH))}
