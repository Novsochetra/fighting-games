"""The Sawyer half way up off his back: sat up on one hand and one knee, the other foot set, his far hand on the saw
whose end is still on the floor."""
import numpy as np

from bm_raider_inks import CLEAR
from bm_raider_layers import stacked
from bm_raider_limbs import limb
from bm_raider_saw import saw
from bm_raider_sawyer_hats import slung
from bm_raider_sawyer_heads import CLENCHED
from bm_raider_sawyer_joints import far_fist, gripping, leg, on_saw, reaching
from bm_raider_sawyer_parts import STAGE, head, scarf

# his spine as he leans back, from the hips to the shoulders, and how far it is to his back and to his front along it
HIPS, SHOULDERS = np.array([-2.0, 9.0]), np.array([-11.5, 22.0])
BACK, FRONT = ((0, 6), (7, 6), (15, 5.4), (18, 3)), ((0, 6), (5, 7.6), (11, 7.2), (16, 5.5), (18, 3.5))
SANDAL = '''
.oo..
mooa.
moao.
aooo.
aomoo
.aaoo
'''
KEY = dict(o='skin', m='skin_mid', a='hide_shade')


def leaned_back():
    """His trunk told along his spine: the bib of the apron in front, the vest behind it, the belt round his hips."""
    x, y = STAGE.spots()
    way = (SHOULDERS - HIPS) / np.hypot(*(SHOULDERS - HIPS))
    up = (x - HIPS[0]) * way[0] + (y - HIPS[1]) * way[1]
    out = (x - HIPS[0]) * way[1] - (y - HIPS[1]) * way[0]
    back, front = (np.interp(up, *zip(*side)) for side in (BACK, FRONT))
    whole = (up >= -1) & (up <= 18) & (out >= -back) & (out <= front)

    ink = STAGE.inks.at
    bib, edge = out > 0.5, np.abs(out) <= 0.5
    fold = (np.abs(out - 2 - up * 0.25) < 0.6) & (up < 11)
    vest = np.select([out < -back + 2, up > 13], [ink['skin_dark'], ink['skin_shade']], ink['rust'])
    cloth = np.where(fold | (up < 4.5) | (out < 1.8), ink['hide_shade'], ink['hide'])
    tone = np.where(bib, cloth, np.where(edge, ink['line'], vest))
    belt = np.select([(up >= 1.2) & (up < 3.2), up < 4.2], [ink['hide_shade'], ink['line']], tone)

    return np.where(whole, belt, CLEAR)


def kneeling_leg():
    """The near one, folded under him: its knee on the floor ahead, his weight on the heel."""
    tones = ('breech_light', 'breech_light', 'breech')
    shin = limb(STAGE, ((9, 4), (-5, 3)), (3, 2.2), ('breech', 'breech', 'line'))
    thigh = limb(STAGE, ((-3, 8), (3, 8.5), (10.5, 5)), (5.6, 5, 4), tones)

    ink = STAGE.inks.at
    for fold in (((-6, 12), (-2, 9)), ((-7, 8), (-3, 6)), ((0, 13), (2, 11)), ((4, 5), (8, 4))):
        thigh[STAGE.stroke(*fold) & (thigh != CLEAR)] = ink['breech']

    return stacked(STAGE.painted(SANDAL, -11, 5, KEY), shin, thigh)


def skirt():
    """His apron fallen over that thigh, its hem on the knee."""
    ink = STAGE.inks.at
    whole = STAGE.area((1, 14), (5, 14), (10, 11), (12, 7), (8, 5), (4, 5))
    out = np.where(whole, ink['hide'], CLEAR)
    out[STAGE.stroke((4, 12), (7, 7)) & whole] = ink['hide_shade']
    out[STAGE.area((1, 14), (3, 13), (6, 5), (4, 5)) & whole] = ink['hide_shade']
    out[STAGE.stroke((12, 7), (8, 5), (4, 5)) & whole] = ink['skin']

    return out


def sat_up():
    """Three ticks between his back and his feet."""
    hold, degrees = (13, 11), -12
    far = on_saw(hold, degrees, 1)

    return stacked(
        slung('leaning', -25, 30), leg((3, 14), (15, 2.5), True), reaching((-7, 22), far, far=True), leaned_back(), kneeling_leg(), skirt(),
        saw(STAGE, hold, degrees, 6, 5), far_fist(far), scarf(-7, -20), head(-7, -19, CLENCHED, 'down'),
        gripping((-12, 20.5), (-16.5, 3)),
    )
