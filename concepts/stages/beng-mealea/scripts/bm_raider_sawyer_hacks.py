"""The Sawyer once his hack has landed: the blow runs out of him, chest and apron after it, then he sits back and
drags the blade home along the floor."""
import numpy as np

from bm_raider_inks import CLEAR
from bm_raider_joints import Halves
from bm_raider_layers import moved, stacked, swapped
from bm_raider_saw import saw
from bm_raider_sawyer_bodies import fleshed, hacking
from bm_raider_sawyer_hats import slung
from bm_raider_sawyer_heads import CLENCHED
from bm_raider_sawyer_joints import SHADED, far_fist, fist, on_saw
from bm_raider_sawyer_parts import SKIN, STAGE, head
from bm_raider_sawyer_shine import highlit
from bm_raider_sawyer_turned import SHINE, shining, turned

# in the picture's own pixels: the hat painted on his back, which is drawn anew so that it is one hat from frame to
# frame, and his two arms
HAT = ((628, 210), (628, 170), (645, 132), (666, 119), (690, 119), (712, 125), (738, 141), (728, 143), (700, 144), (676, 152), (658, 175), (642, 210))
ARMS = (
    (
        (668, 196), (674, 172), (690, 164), (704, 160), (722, 166), (734, 180), (737, 214), (752, 240), (764, 262),
        (772, 280), (792, 298), (792, 332), (750, 326), (748, 300), (722, 268), (706, 236), (690, 214), (674, 210),
    ),
    ((776, 200), (796, 194), (798, 238), (810, 262), (814, 296), (832, 310), (832, 345), (792, 335), (784, 300), (768, 270), (760, 240)),
)
NEAR = Halves(
    STAGE, 'sawyer', 'hacked', ((704, 184), (732, 240), (774, 308)),
    (
        (
            (668, 196), (674, 172), (690, 164), (704, 160), (722, 166), (734, 180), (737, 214),
            (746, 236), (740, 252), (716, 256), (706, 236), (690, 214), (674, 210),
        ),
        ((712, 246), (724, 228), (742, 228), (756, 244), (764, 262), (772, 280), (792, 298), (790, 330), (750, 326), (748, 300), (722, 268)),
    ),
)
# on the frame: the chest he bends over the blade, with the arms painted on it and down to the belt alone, the hands that
# hang before his legs and the front thigh they hide, and his apron
CHEST = ((-24, 60), (-24, 21), (2, 21), (10, 12), (32, 8), (32, 60))
TRUNK = ((-24, 45), (-24, 21), (5, 21), (12, 29), (32, 29), (32, 45))
HANDS = ((6, 26), (9, 21), (12, 19), (12, 15), (18, 12), (25, 12), (25, 26))
THIGH = ((2, 23), (8, 23), (14, 18), (15, 14), (8, 14))
LIT = ((8, 22), (10, 21), (13, 17), (12, 15), (9, 17))
APRON = ((-3, 9), (-3, 22), (0, 23), (12, 23), (12, 9))


def braced():
    """His legs in the lunge, whole under the apron, without the hands."""
    low = STAGE.without(STAGE.cut(hacking()[0], STAGE.box(-24, -2, 24, 24)), STAGE.area(*HANDS))
    ink = STAGE.inks.at
    thigh = np.where(STAGE.area(*LIT), ink['breech_light'], np.where(STAGE.area(*THIGH), ink['breech'], CLEAR))

    return np.where(low != CLEAR, low, thigh)


def swept_apron(layer, by):
    """The apron blown ahead from the belt by the blow, over his front knee; his thigh shows where it hung."""
    ink = STAGE.inks.at
    apron = STAGE.area(*APRON) & np.isin(layer, [ink[name] for name in ('hide', 'hide_shade', 'skin')])
    bare = np.where(apron, np.where(STAGE.spots()[1] > 13, ink['breech'], CLEAR), layer)

    return stacked(bare, (STAGE.leaning(STAGE.cut(layer, apron), 23, 10, by), False))


def followed():
    """The frame after the blow: head and shoulders still going, the blade flat out on the floor."""
    along, down = 8, 2
    low = swept_apron(braced(), 12)
    body = shining('hacked', -8, (HAT,))
    high = STAGE.cut(body, STAGE.area(*CHEST))
    hands = STAGE.cut(body, STAGE.box(10, 9, 23, 18), SKIN)
    place = (along, -down)

    return stacked(
        slung('bent', -7 + along, 46 - down), low, (moved(high, *place), False), saw(STAGE, (16.5 + along, 14.5 - down), -12, 8, 4),
        moved(hands, *place), head(14 + along, -11 - down, CLENCHED, 'up'),
    )


def dragged():
    """His hips go back over his hind foot, his elbows bend, and the blade comes along the floor after them."""
    low = STAGE.leaning(braced(), 3, 24, -4)
    chest = STAGE.cut(turned('hacked', 6, (HAT, *ARMS)), STAGE.area(*TRUNK))
    hold, degrees = (15, 21), -22
    far = on_saw(hold, degrees, 6)
    # the painted hands hang past the stick, and are drawn anew on it
    over = STAGE.area((-4, 60), (-4, 24), (hold[0] - 6, hold[1] - 1), (hold[0] + 14, hold[1] - 7), (32, 60))
    near_arm, far_arm = (
        STAGE.cut(highlit(fleshed(NEAR.reaching(shoulder, hand)), *NEAR.spots(shoulder, hand, False, *SHINE['hacked'])), over) for shoulder, hand in (((4, 35), hold), ((12, 33), far))
    )

    return stacked(
        slung('bent', -12, 44), low, swapped(far_arm, STAGE.inks, SHADED), (moved(chest, -1, -2), False), saw(STAGE, hold, degrees, 13, 5), far_fist(far),
        near_arm, fist(hold), head(11, -10, kind='down'),
    )
