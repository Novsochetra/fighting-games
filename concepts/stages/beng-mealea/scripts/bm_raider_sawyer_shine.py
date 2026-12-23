"""The light on the Sawyer's near arm: two patches, one on the shoulder and one at the top of the forearm, in the same
place on it however it bends. The painter's own shrink to loose yellow pixels that shimmer as it moves."""
import numpy as np

from bm_raider_sawyer_parts import STAGE

# from the middle of a patch: its pixels, ahead and up
SHOULDER = ((0, 1), (1, 1), (0, 0), (1, 0), (0, -1))
FOREARM = ((-1, 1), (0, 1), (0, 0), (1, 0), (1, -1))


def highlit(layer, shoulder, forearm):
    """A layer with his near arm on it, told by where the middle of either patch is."""
    ink = STAGE.inks.at
    out = np.where(layer == ink['light'], ink['skin'], layer)
    for (x, y), shape in ((shoulder, SHOULDER), (forearm, FOREARM)):
        for along, up in shape:
            spot = STAGE.feet[1] - 1 - int(np.floor(y)) - up, STAGE.feet[0] + int(np.floor(x)) + along
            if out[spot] in (ink['skin'], ink['skin_mid']):
                out[spot] = ink['light']

    return out
