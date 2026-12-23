"""The Pole Vaulter's bare feet off the floor, and the leg that has one and flies loose: thrown up as he falls, or
stretched ahead of him over the pole."""
import numpy as np

from bm_raider_inks import CLEAR
from bm_raider_layers import stacked
from bm_raider_limbs import limb
from bm_raider_vaulter_limbs import FAR, NEAR, between, creased, in_shade, lit_edge
from bm_raider_vaulter_stage import STAGE

# a foot from the side, its ankle at (0, 0) and its toes ahead: from the back of the heel on, how high its instep is
# and how low its sole
LENGTHS = (-2.4, -1.6, 1.6, 3.4, 5.4, 6.6)
INSTEP, UNDER = (0.4, 1.6, 1.6, 0.2, -0.5, -1), (-1.6, -2.4, -2.1, -1.9, -2.4, -2)


def bare_foot(knee, ankle, degrees, near=True):
    """Its toes point so many degrees up from ahead, and its sole turns away from the knee."""
    x, y = STAGE.spots()
    turn = np.radians(degrees)
    ahead, up = np.array([np.cos(turn), np.sin(turn)]), np.array([-np.sin(turn), np.cos(turn)])
    if np.dot(up, np.subtract(knee, ankle)) < 0:
        up = -up

    along = (x - ankle[0]) * ahead[0] + (y - ankle[1]) * ahead[1]
    over = (x - ankle[0]) * up[0] + (y - ankle[1]) * up[1]
    top, sole = np.interp(along, LENGTHS, INSTEP), np.interp(along, LENGTHS, UNDER)
    whole = (along >= LENGTHS[0]) & (along <= LENGTHS[-1]) & (over <= top) & (over >= sole)

    ink = STAGE.inks.at
    light, shade = ('skin', 'skin_mid') if near else ('skin_mid', 'skin_shade')
    tone = np.where(over < sole + 0.9, ink[shade], ink[light])
    toes = (np.abs(along - 4.5) < 0.5) & (over < sole + 1.9)

    return np.where(whole, np.where(toes, ink['skin_shade' if near else 'skin_dark'], tone), CLEAR)


def loose_leg(hip, knee, ankle, degrees, near=True, folds=((-1, 3), (-5, -1))):
    """A thigh with its folds, a round knee, the breeches' roll under it, a calf that tapers to the ankle and a foot.
    Each of the `folds` runs from so far before the knee, to so far along again. Without a `hip` it is the shin alone."""
    cloth, flesh = (NEAR, FAR)[not near]['cloth'], (NEAR, FAR)[not near]['flesh']
    calf = limb(STAGE, (between(knee, ankle, 0.2), between(knee, ankle, 0.45), ankle), (2.5, 2.5, 1.4), flesh)
    calf = calf if near else in_shade(calf)
    cuff = limb(STAGE, (between(knee, ankle, 0.17), between(knee, ankle, 0.27)), (3.1, 3), (cloth[1], cloth[2], cloth[2]))
    shin = stacked((calf, False), (bare_foot(knee, ankle, degrees, near), False), cuff)
    if not hip:
        return shin

    thigh = limb(STAGE, (hip, between(hip, knee, 0.5), knee), (4.3, 4.1, 3.3), cloth)
    thigh = thigh if near else lit_edge(thigh, 'cloth_shade', 'cloth')
    along = np.subtract(knee, hip) / max(np.hypot(*np.subtract(knee, hip)), 0.01)
    across = np.array([-along[1], along[0]])
    lines = [(np.add(knee, along * back + across * 3), np.add(knee, along * (back - slant) - across)) for back, slant in folds]
    lines = [tuple(tuple(np.round(spot).astype(int)) for spot in line) for line in lines]

    return stacked(shin, creased(thigh, 'cloth_shade' if near else 'cloth_dark', *lines))
