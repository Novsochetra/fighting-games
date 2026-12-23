"""The Pole Vaulter's arms and legs drawn round their bones, for what his pictures hide: the leg behind the other,
the step with his foot under him, and his arms once the pole is out of his hands."""
import numpy as np

from bm_raider_inks import CLEAR
from bm_raider_layers import moved, stacked
from bm_raider_limbs import limb
from bm_raider_vaulter_bits import OPEN, SOLE
from bm_raider_vaulter_heads import KEY
from bm_raider_vaulter_stage import STAGE

NEAR = dict(cloth=('cloth', 'cloth', 'cloth_shade'), flesh=('skin', 'skin', 'skin_mid'))
FAR = dict(cloth=('cloth_shade', 'cloth_shade', 'cloth_dark'), flesh=('skin_mid', 'skin_shade', 'skin_shade'))


def between(one, other, part):
    return tuple(np.add(one, np.subtract(other, one) * part))


def turned_about(middle, degrees, *points):
    """Places turned to the left round a middle."""
    turn = np.radians(degrees)
    away = [np.subtract(point, middle) for point in points]

    return [
        (middle[0] + x * np.cos(turn) - y * np.sin(turn), middle[1] + x * np.sin(turn) + y * np.cos(turn)) for x, y in away
    ]


def in_shade(layer, where=None):
    """A bare limb behind the near one: brown, not the painter's red, with one row of light down its upper left edge."""
    ink = STAGE.inks.at
    skin = np.isin(layer, [ink[name] for name in ('skin', 'skin_mid', 'skin_shade')])
    if where is not None:
        skin &= where

    solid = np.where(skin, 1, 0)
    lit = skin & ((moved(solid, 1, 0) != 1) | (moved(solid, 0, -1) != 1))

    return np.where(lit, ink['skin_mid'], np.where(skin, ink['skin_shade'], layer))


def toned(layer, near):
    return layer if near else in_shade(layer)


def shin(knee, ankle, toe=None, near=True):
    """From the roll under the knee down: a calf, a thin ankle, and a foot with its heel. Without a `toe` it stands
    flat."""
    tones = (NEAR if near else FAR)['flesh']
    calf = limb(STAGE, (between(knee, ankle, 0.3), between(knee, ankle, 0.55), ankle), (2.3, 2.7, 1.6), tones)
    if not toe:
        return stacked((calf, False), (toned(STAGE.painted(SOLE, round(ankle[0]) - 2, 3, KEY), near), False))

    heel, ball = between(ankle, toe, -0.25), between(ankle, toe, 0.7)

    return stacked((calf, False), (limb(STAGE, (heel, ankle, ball, toe), (1.5, 2, 1.7, 1.2), tones), False))


def leg(hip, knee, ankle, toe=None, near=True):
    """A leg in rolled breeches, the roll just under the knee."""
    cloth = (NEAR if near else FAR)['cloth']
    roll = between(knee, ankle, 0.3)
    thigh = limb(STAGE, (hip, between(hip, knee, 0.5), knee, roll), (4.4, 4.2, 3.3, 3), cloth)
    cuff = limb(STAGE, (roll, between(knee, ankle, 0.36)), (2.9, 2.7), (cloth[2],) * 3)

    return stacked((shin(knee, ankle, toe, near), False), cuff, (thigh, False))


def lit_edge(layer, old, new):
    """One row of light down the upper left edge of what is of an ink."""
    ink = STAGE.inks.at
    solid = np.where(layer != CLEAR, 1, 0)
    edge = (moved(solid, 1, 0) != 1) | (moved(solid, 0, -1) != 1)

    return np.where(edge & (layer == ink[old]), ink[new], layer)


def bare_arm(shoulder, elbow, hand, near=True):
    """An arm with its bound wrist, up to where its hand goes."""
    tones = NEAR if near else FAR
    whole = limb(STAGE, (shoulder, between(shoulder, elbow, 0.5), elbow, hand), (2.9, 2.7, 2.1, 1.7), tones['flesh'])
    wrap = limb(STAGE, (between(elbow, hand, 0.45), between(elbow, hand, 0.85)), (1.9, 1.8), ('white', 'white', 'wrap_shade'))

    return stacked(whole, (wrap, False))


def arm(shoulder, elbow, hand, near=True):
    """An arm with an open hand, fingers the way it points."""
    return stacked(bare_arm(shoulder, elbow, hand, near), open_hand(elbow, hand, near))


def open_hand(elbow, hand, near):
    across, up = np.subtract(hand, elbow)
    small = STAGE.drawing(OPEN['up' if up > abs(across) * 0.8 else 'ahead'], KEY)
    small = small[:, ::-1] if across < 0 else small
    left, top = round(hand[0] + across * 0.2) - 2, round(hand[1] + up * 0.2) + 2

    return toned(STAGE.placed(small, left, top), near)


def creased(layer, name, *strokes):
    """Folds drawn on breeches: lines a step darker, only where there is cloth."""
    cloth = np.isin(layer, [STAGE.inks.at[ink] for ink in ('cloth', 'cloth_shade')])
    out = layer.copy()
    for stroke in strokes:
        out[STAGE.stroke(*stroke) & cloth] = STAGE.inks.at[name]

    return out


def under_him(near, along=0, up=0):
    """The middle of a step: all his weight on one bent leg, its foot under his hips, the other folded past it.
    `near` is whether the leg he stands on is the one on our side."""
    standing = leg((-4, 23), (3, 13), (-6, 3.5), near=near)
    folded = leg((-4, 23), (5, 15), (-7, 12), (-12, 9), near=not near)
    hips = limb(STAGE, ((-6, 25), (0, 25)), (3.4, 3.8), NEAR['cloth'])
    first, last = (folded, standing) if near else (standing, folded)
    folds = (((-7, 22), (-3, 18)), ((-1, 23), (3, 19)), ((-1, 14), (2, 12)), ((1, 17), (4, 15)))
    last = creased(stacked(last, (hips, False)), 'cloth_shade', *folds)

    return moved(stacked(first, last), along, up)
