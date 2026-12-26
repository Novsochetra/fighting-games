"""What the Conduit's small flames light: the hollow of each candle niche (np_zone_conduit_niches.py), and the edge
of the raiders' shelf and what stands on it beside their clay lamp:

    fx/conduit-warm-niche-0..2, fx/conduit-warm-lamp-0..2   added to the picture
"""
import numpy as np

from np_water_tools import picture, wavy
from np_zone_conduit_niches import glow

# the lamp's light on the shelf: its picture, the flame in it, how far it goes across and up and down, and what it
# adds in each step: more red than its flame has, as it lies on green stone; round, or it is a block of paler air
POOL, FLAME, REACH = (40, 32), (20, 15), (16, 13)
STEPS = np.array([(0, 0, 0), (24, 5, 0), (50, 15, 0), (84, 33, 4)])


def pool(frame):
    rows, columns = np.mgrid[0:POOL[1], 0:POOL[0]]
    far = np.hypot((columns - FLAME[0]) / REACH[0], (rows - FLAME[1]) / REACH[1])
    grain = wavy((POOL[1], POOL[0]), 3, 2, 44)
    level = (1 + (0, 0.06, -0.05)[frame] - far) * 3.9 + grain * 0.35
    colour = STEPS[np.clip(np.floor(level), 0, 3).astype(int)]

    return picture(np.dstack([colour, np.where(colour.any(-1), 255, 0)]))


def build():
    return {
        **{f'conduit-warm-niche-{frame}': glow(frame) for frame in range(3)},
        **{f'conduit-warm-lamp-{frame}': pool(frame) for frame in range(3)},
    }
