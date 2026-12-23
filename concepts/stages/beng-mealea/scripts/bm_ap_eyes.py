"""Where the spots on her lie that the game hangs something on, frame by frame and from the middle of her face: her
irises, for the light that stays in them in the second half of the fight (render/fighters/ap-turned.js), the near
one and how far before it the far one is; and the underside of her chin, where her ribbon of light begins
(sim/bosses/ap-chin.js)."""
import numpy as np

from bm_ap_shots import Shot
from bm_ap_tilt import turned

# painted or drawn with her eyes shut
SHUT = ('back', 'struck')
# read off the heads as they are drawn; 0 is a far eye out of sight
OPEN = {
    'calm': (-3, -3, 11),
    'glance': (-2, -3, 11),
    'front': (-3, -3, 12),
    'wide': (-5, -4, 13),
    'drift': (-2, -1, 10),
    'turned': (-1, -1, 0),
    'dive': (5, -3, 0),
    'steep': (4, -2, 0),
    'side': (3, -2, 0),
    'sweep': (2, -1, 0),
    'swept': (2, -1, 0),
}
CHINS = {
    'calm': (-1, 18),
    'lifted': (-1, 18),
    'front': (1, 16),
    'drift': (-2, 19),
    'turned': (0, 19),
    'dive': (1, 18),
    'steep': (0, 20),
    'side': (0, 19),
    'sweep': (0, 20),
    'swept': (0, 20),
    'back': (11, 11),
    'struck': (11, 11),
}
STARES = {'glance': 'glance', 'wide': 'wide', 'parted': 'wide'}


def eyes_of(shot):
    """None with her eyes shut, and where all of her has gone to light."""
    if not isinstance(shot, Shot) or shot.face not in ('calm', *STARES) or shot.light or shot.head in SHUT:
        return None

    x, y, far = OPEN[STARES.get(shot.face, shot.head)]
    x += shot.at[0]

    return [-x - far if shot.mirrored else x, y + shot.at[1], far]


def chin_of(shot):
    if not isinstance(shot, Shot):
        return list(CHINS['calm'])

    x, y = turned(np.array(CHINS[shot.head], float), shot.tips).round().astype(int)

    x = int(x) + shot.at[0]

    return [-x if shot.mirrored else x, int(y) + shot.at[1]]
