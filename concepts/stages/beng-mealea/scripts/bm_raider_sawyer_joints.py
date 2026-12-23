"""The Sawyer's painted arm and leg, bent at the elbow and the knee as a pose needs them, and his far fist on the
saw."""
import numpy as np

from bm_raider_joints import Halves
from bm_raider_layers import stacked, swapped
from bm_raider_sawyer_bodies import fleshed
from bm_raider_sawyer_heads import FIST, KEY
from bm_raider_sawyer_parts import STAGE
from bm_raider_sawyer_shine import highlit

ARM = Halves(
    STAGE, 'sawyer', 'pulled', ((175, 703), (130, 722), (170, 777)),
    (
        ((150, 676), (200, 672), (216, 700), (204, 728), (168, 738), (150, 742), (132, 746), (104, 730), (108, 700)),
        ((104, 724), (112, 702), (136, 704), (152, 720), (170, 738), (188, 766), (194, 800), (148, 800), (136, 758)),
    ),
)
# where the light lies on that arm, in the picture's own pixels
SHINE = (170, 690), (140, 740)
LEG = Halves(
    STAGE, 'sawyer', 'thrown', ((700, 785), (764, 822), (800, 890)),
    (
        ((672, 784), (692, 774), (740, 768), (784, 800), (792, 826), (770, 846), (740, 842), (706, 822), (680, 804)),
        ((736, 826), (760, 806), (792, 816), (800, 850), (856, 850), (856, 880), (800, 920), (768, 890), (750, 850)),
    ),
)
SHADED = dict(light='skin_mid', skin='skin_mid', skin_mid='skin_shade', skin_shade='skin_dark')
LEG_SHADED = dict(breech_light='breech', skin='skin_mid', skin_mid='skin_shade', hide='hide_shade')


def reaching(shoulder, hand, over=False, far=False):
    """The arm hung from `shoulder` with its fist at `hand`; the far one is in his shade."""
    arm = fleshed(ARM.reaching(shoulder, hand, over))

    return swapped(arm, STAGE.inks, SHADED) if far else highlit(arm, *ARM.spots(shoulder, hand, over, *SHINE))


def leg(hip, heel, far=False):
    """His leg with its knee up."""
    layer = LEG.reaching(hip, heel, True)

    return swapped(layer, STAGE.inks, LEG_SHADED) if far else layer


def fist(place):
    """Drawn over the stick, where an arm's own fist lies under it."""
    return STAGE.painted(FIST, round(place[0]) - 3, round(place[1]) + 2, KEY)


def far_fist(place):
    return swapped(fist(place), STAGE.inks, SHADED)


def gripping(shoulder, hand):
    """His near arm with a fist of its own on the stick, light against the far one's shade."""
    return stacked(reaching(shoulder, hand), (fist(hand), False))


def on_saw(hold, degrees, along):
    """A place on the saw's stick, `along` it from where it is held."""
    turn = np.radians(degrees)

    return hold[0] + along * np.cos(turn), hold[1] + along * np.sin(turn)
