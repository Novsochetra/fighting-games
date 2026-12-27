"""The one oil lamp in the tunnel, and the light it throws on the air round it."""
import numpy as np

import pk_wall_painted_plan as plan
from pk_wall_painted_cut import LUMA, SCENE, THINGS, keyed, lay, painting, sheet, solid, under
from pk_wall_painted_pieces import THINGS_BOXES, trimmed
from pk_wall_painted_tones import toned

# the rope with its ring and the bowl are brown and copper and in the dusk, only the flame is bright: amber in its middle, or
# it would be brighter than the beam. Dark to light, and the light each next tone begins at
ROPE = ((48, 28, 19), (82, 48, 28), (118, 74, 40), (146, 98, 54))
BOWL = ((36, 20, 16), (66, 35, 24), (100, 56, 34), (196, 126, 68))
FLAME = ((132, 52, 20), (196, 84, 24), (230, 126, 32), (244, 164, 48), (250, 194, 80))
BROWNS, BOWL_LIGHTS, FLAMES = (54, 88, 128), (44, 68, 106), (105, 150, 185, 228)
# the flame's rows and columns in the cut lamp, and the rows of its tip
FLAME_BOX, TIP = (slice(15, 26), slice(7, 16)), (16, 21)
# rows of its rope that come twice, so that it goes up to the stone it hangs from
ROPE_AGAIN = slice(1, 3)

# the lamp of the lit scene: the middle of its flame, how far its light is seen, and what is lamp there and no light
LIT_AT, REACHES, LAMP_ITSELF = (301, 163), (30, 19), 5
# where the painted dark is that the light lies on, and in how many flat steps it falls off
DARK_BOX, STEPS = (slice(144, 182), slice(277, 281)), 6
FAINTEST = 5


def lamp(aside=0):
    """`aside`: the tip of its flame a pixel to that side."""
    raw = trimmed(keyed(THINGS, THINGS_BOXES['lamp']))
    piece = np.concatenate([toned(raw[:FLAME_BOX[0].start], ROPE, BROWNS), toned(raw[FLAME_BOX[0].start:], BOWL, BOWL_LIGHTS)])
    piece[FLAME_BOX] = toned(raw[FLAME_BOX], FLAME, FLAMES)
    piece[slice(*TIP)] = np.roll(piece[slice(*TIP)], aside, 1)

    return lay(sheet(), under(piece[ROPE_AGAIN], piece), *plan.LAMP)


def halo():
    """The light of the scene's own lamp: how it falls off from its flame, read ring by ring, so that the joints of the wall it
    was painted on are not in it, and laid in flat steps, without a dither."""
    art = painting(SCENE)
    dark = np.median(art[DARK_BOX].reshape(-1, 3), 0)
    (x, y), (wide, high) = LIT_AT, REACHES
    rows, columns = np.mgrid[-high:high + 1, -wide:wide + 1]
    far = np.hypot(columns / wide, rows / high)
    adds = np.maximum(art[y - high:y + high + 1, x - wide:x + wide + 1] - dark, 0)
    adds[(np.abs(columns) < LAMP_ITSELF) & (np.abs(rows) < LAMP_ITSELF)] = np.nan

    step = np.minimum((far * STEPS).astype(int), STEPS)
    out = np.zeros((*far.shape, 4))
    # the innermost ring is the lamp itself: it has the next one's light
    for i in range(STEPS):
        out[step == i] = (*np.nanpercentile(adds[step == max(i, 1)].reshape(-1, 3), 75, axis=0), 255)
    out[(out[..., :3] @ LUMA < FAINTEST) | ~solid(out)] = 0

    return out
