"""The Pole Vaulter's pictures turned in the air: rubbed clean of pole and head while still big, turned,
then shrunk, so a turned body is as crisp as an upright one."""
import numpy as np

from bm_raider_kept import turned_pose
from bm_raider_layers import rounded, stacked, swapped
from bm_raider_vaulter_coil import coil
from bm_raider_vaulter_feet import loose_leg
from bm_raider_vaulter_limbs import arm, in_shade, leg, turned_about
from bm_raider_vaulter_parts import STAGE, TURNS

# in the pictures' own pixels: the point a pose turns round, and the pole and head rubbed out
TURNED = dict(
    hit=((1240, 790), (
        ((1306, 480), (1345, 480), (1345, 657), (1306, 657)),
        ((1306, 764), (1345, 764), (1345, 965), (1306, 965)),
        ((1095, 570), (1240, 570), (1240, 640), (1212, 652), (1168, 656), (1150, 712), (1095, 712)),
        ((1130, 665), (1166, 658), (1174, 664), (1165, 690), (1165, 715), (1173, 738), (1184, 754), (1130, 754)),
    )),
    hang=((1245, 215), (
        ((1380, 25), (1430, 25), (1402, 134), (1352, 134)),
        ((1318, 226), (1375, 226), (1285, 450), (1240, 450)),
        ((1215, 35), (1356, 35), (1356, 108), (1330, 130), (1298, 122), (1270, 106), (1215, 106)),
    )),
    over=((290, 600), (
        ((50, 656), (140, 656), (120, 1000), (40, 1000)),
        ((125, 490), (258, 490), (258, 552), (236, 574), (194, 576), (176, 552), (125, 566)),
    )),
    lying=((1250, 890), (
        ((990, 928), (1500, 928), (1500, 965), (990, 965)),
        ((1015, 805), (1130, 805), (1130, 856), (1104, 876), (1112, 920), (1015, 920)),
    )),
)


# what more goes of the two he is thrown in: his arms, which hold a pole there
ARMS = dict(
    hit=(((1252, 664), (1345, 650), (1345, 770), (1285, 765), (1258, 752)),),
    hang=(((1284, 120), (1395, 120), (1395, 226), (1318, 226), (1296, 200), (1284, 180)),),
)
# on the frame, before they are turned: the point they turn round, his vest where an arm lay on it, his
# shoulders, near and far, the coil on his back and where the painter's rope lies under it, and the far leg he draws up
# behind the near one: hip, knee, ankle, toe
BODIES = dict(
    hit=dict(
        middle=(5, 24.5), vest=((-8, 28), (-8, 44), (4, 45), (9, 41), (10, 28)), shoulders=((-3, 39), (5, 40)),
        coil=((-3.5, 30), (-7.5, 32.5), (-8.7, 38), (-7, 42.5), (-2.5, 45.5)),
    ),
    hang=dict(
        middle=(1, 33.5), vest=((-7, 35), (-7, 48), (6, 49), (9, 43), (9, 35)), shoulders=((2, 44), (7, 43)),
        leg=((0, 30), (9, 29), (-5, 20), (-10, 14)),
        rope=((-10, 37), (-10, 52), (10, 52), (10, 43), (5.5, 43), (5.5, 47), (-3.5, 47), (-3.5, 37)),
        coil=((-5, 37), (-7, 39.5), (-7.3, 43), (-5.7, 46.8), (-1.5, 48.7)),
    ),
    lying=dict(middle=(0.5, 10), vest=((-22, 3), (-22, 14), (-3, 15), (-2, 3)), shoulders=((-18, 11), (-15, 13))),
)
# the arm painted at his side as he lies hides his hip as well as his vest
HIP = ((-2, 6), (-2, 10), (7, 10), (7, 6))
UNDER = ((-2, 3), (-2, 5), (8, 5), (8, 3))
# the painter's rope, once it is shrunk
ROPE = ('straw', 'cloth', 'cloth_shade', 'cloth_dark', 'skin_dark', 'skin_mid')
BREECHES = dict(skin='cloth', skin_mid='cloth_shade', skin_shade='cloth_dark', white='cloth_shade', wrap_shade='cloth_shade')
VEST = dict(skin='blue', skin_mid='blue', skin_shade='blue_dark', white='blue', wrap_shade='blue_dark')


def turned(name, degrees, more=()):
    middle, rub = TURNED[name]
    layer = rounded(STAGE.stood(turned_pose('vaulter', name, degrees, middle, rub + more)), STAGE.inks, TURNS)
    if name != 'hit':
        return layer

    return in_shade(layer, place_turned(BODIES['hit']['middle'], degrees, ((2, -3), (4, 13), (17, 15), (17, -3))))


# his legs in the picture of him over the pole
OVER_LEGS = (((292, 560), (480, 560), (480, 660), (284, 660), (284, 600)),)


def coil_on(name, degrees):
    """The coil on the back of a body, turned with it: as long as the one he stands on guard with, which the painter's is
    not."""
    return coil(*turned_about(BODIES[name]['middle'], degrees, *BODIES[name]['coil']))


def torso_over():
    """His body over the pole, let go below the belt: chest and arms half way back to upright, the coil behind him."""
    brown = STAGE.box(-3, 8, 4, 16)
    dyed = dict(cloth_dark='blue_dark', cloth_shade='blue_dark', skin_dark='blue_dark')
    trunk = swapped(turned('over', -50, OVER_LEGS), STAGE.inks, dyed, brown)

    return stacked(coil((-8, 7), (-10.5, 12), (-9.5, 16.5), (-5, 19)), trunk)


def torso_hung(degrees):
    """His body on the pole without its legs, for them to swing up."""
    return turned('hang', degrees, (((1170, 204), (1312, 204), (1312, 372), (1170, 372)),))


def far_leg(degrees=0, reach=None):
    """The far leg of a tucked body, turned with it; or from its hip out to a knee and an ankle of its own, its toes up so
    many degrees."""
    table = BODIES['hang']
    hip, *tucked = turned_about(table['middle'], degrees, *table['leg'])

    return loose_leg(hip, *reach, near=False) if reach else leg(hip, *tucked, near=False)


def place_turned(middle, degrees, corners):
    return STAGE.area(*((round(x), round(y)) for x, y in turned_about(middle, degrees, *corners)))


def unarmed(name, degrees):
    """A body in the air with his arms off it, his vest whole where they lay; one struck off his feet has no far shin."""
    middle, vest = BODIES[name]['middle'], BODIES[name]['vest']
    layer = swapped(turned(name, degrees, ARMS.get(name, ())), STAGE.inks, VEST, place_turned(middle, degrees, vest))
    if name != 'lying':
        return layer

    layer = swapped(layer, STAGE.inks, dict(line='blue_dark'), place_turned(middle, degrees, vest))
    layer = swapped(layer, STAGE.inks, BREECHES | dict(line='cloth_shade'), place_turned(middle, degrees, HIP))

    return STAGE.without(layer, place_turned(middle, degrees, UNDER))


def uncoiled(degrees):
    """A tucked body in the air without the painter's rope, which is loose specks once it is so small, and without the
    red of his krama that strayed on to a knee."""
    table = BODIES['hang']
    layer = swapped(unarmed('hang', degrees), STAGE.inks, dict(red='skin_shade'))
    rope = np.isin(layer, [STAGE.inks.at[ink] for ink in ROPE]) & place_turned(table['middle'], degrees, table['rope'])

    return STAGE.without(layer, rope)


def near_arm(name, degrees, bones):
    """Where that arm's shoulder, elbow and hand are."""
    x, y = turned_about(BODIES[name]['middle'], degrees, BODIES[name]['shoulders'][0])[0]

    return (x, y), *((x + along, y + up) for along, up in bones)


def flailing(name, degrees, near, far):
    """His two arms flung out: each its elbow and its hand, told from the shoulder: `(near arm, far arm)`."""
    out = []
    for shoulder, bones, is_near in zip(BODIES[name]['shoulders'], (near, far), (True, False)):
        x, y = turned_about(BODIES[name]['middle'], degrees, shoulder)[0]
        out.append(arm((x, y), *((x + along, y + up) for along, up in bones), is_near))

    return out
