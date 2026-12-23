"""The light the Sawyer's hack leaves in the air: one crescent that follows the blade's end down, heavy at the blade, and
the chips it strikes from the floor."""
import numpy as np

from bm_raider_inks import CLEAR
from bm_raider_sawyer_parts import STAGE

# what the arc goes round, how far out the blade's end is as it lands, and how much farther it was over his head
MIDDLE, REACH, FARTHER = (13, 27), 53, 9
# from the blade to where the swing began, in degrees, and how wide the crescent is at either end
SWEEP, WIDE = (-21, 150), (7.4, 0.9)
# streaks inside it: how far in from its edge, and the shares of the arc they run over
STREAKS = ((10, 0.04, 0.15), (10, 0.19, 0.3), (14, 0.1, 0.22))
CHIPS = '''
.......ww..
......wwl..
..w...l....
.wwl.....ww
.wl.....wwl
.....w..l..
w...wwl....
ww..wl.....
.l.........
'''
KEY = dict(w='white', l='light')


def crescent():
    """White along the outside where the edge cut the air, steel behind it, and a darker inner side, so it stands out
    against pale stone too."""
    x, y = STAGE.spots()
    away, up = x - MIDDLE[0], y - MIDDLE[1]
    turned = np.degrees(np.arctan2(up, away))
    turned = np.where(turned < SWEEP[0] - 40, turned + 360, turned)
    share = (turned - SWEEP[0]) / (SWEEP[1] - SWEEP[0])
    inward = REACH + FARTHER * np.clip(share, 0, 1) ** 2 - np.hypot(away, up)
    thick = WIDE[1] + (WIDE[0] - WIDE[1]) * np.clip(1 - share, 0, 1) ** 1.1
    here = (share >= 0) & (share <= 1) & (inward >= 0) & (inward < thick)

    ink = STAGE.inks.at
    tone = np.select([inward < np.maximum(1, thick * 0.42), inward < thick - 1.2], [ink['white'], ink['steel']], ink['steel_shade'])
    out = np.where(here, np.where(thick < 2.2, ink['white'], tone), CLEAR)
    for deep, first, last in STREAKS:
        out[(share >= first) & (share <= last) & (inward >= deep) & (inward < deep + 1)] = ink['steel']

    return out


def hacked_air():
    chips = STAGE.painted(CHIPS, 67, 11, KEY)

    return np.where(chips != CLEAR, chips, crescent())
