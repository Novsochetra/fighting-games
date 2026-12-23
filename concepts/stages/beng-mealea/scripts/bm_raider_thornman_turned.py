"""The Thorn Bearer's pictures turned in the air, hurdle, hood and open hands rubbed out while still big: the painter's
hands are half as big again as the fists he is drawn with."""
import numpy as np

from bm_raider_kept import turned_pose
from bm_raider_layers import moved, stacked, swapped
from bm_raider_thornman_arms import PAINTED, open_hand, stitched
from bm_raider_thornman_cloth import STAGE, checked, lit_from_above, quilted, trousered, uncaned
from bm_raider_thornman_feet import kicked

# in the pictures' own pixels: the point a pose turns round, and what is rubbed out
TURNED = dict(
    hit=((1172, 800), (
        ((1126, 520), (1440, 520), (1440, 962), (1282, 962), (1196, 716), (1190, 690), (1176, 662), (1148, 632), (1126, 606)),
        ((1030, 584), (1118, 584), (1138, 640), (1128, 654), (1096, 652), (1080, 662), (1030, 666)),
    )),
    thrown=((250, 760), (
        ((98, 616), (202, 616), (208, 662), (196, 690), (170, 688), (150, 692), (98, 686)),
        ((30, 655), (92, 655), (94, 684), (96, 700), (93, 714), (84, 724), (66, 726), (30, 726)),
        ((244, 585), (310, 585), (310, 650), (276, 650), (268, 636), (256, 627), (244, 626)),
    )),
    lying=((776, 900), (
        ((528, 842), (624, 842), (624, 862), (606, 882), (596, 948), (528, 952)),
        ((722, 930), (733, 934), (744, 940), (757, 942), (762, 950), (766, 960), (764, 975), (735, 990), (706, 980), (692, 966), (692, 952), (700, 940)),
    )),
)


def turned(name, degrees, *hidden):
    middle, rub = TURNED[name]

    return uncaned(STAGE.stood(turned_pose('thornman', name, degrees, middle, (*rub, *hidden))))


# the red of his krama where it is creased, its checks with it
CREASED = dict(red='red_shade', cream='skin', skin='red_shade')
# where his hind leg, the near one, lies over the far one as he is knocked back, and the point his picture turns round
SEAM = ((-7, 5), (-6, 9), (-3, 13), (-2, 19))
WAIST = (0, 25)


def spots_turned(degrees, middle, *corners):
    """Places on the frame, turned as a picture is that turns round `middle`."""
    turn = np.radians(degrees)
    away = [np.subtract(corner, middle) for corner in corners]

    return [
        (round(middle[0] + x * np.cos(turn) - y * np.sin(turn)), round(middle[1] + x * np.sin(turn) + y * np.cos(turn)))
        for x, y in away
    ]


def parted(layer, degrees):
    """His near leg set off from the far one: a crease between them, and the light on the near one alone."""
    x, y = (spot - middle for spot, middle in zip(STAGE.spots(), WAIST))
    turn = np.radians(degrees)
    along, up = x * np.cos(turn) + y * np.sin(turn), y * np.cos(turn) - x * np.sin(turn)
    seam = np.interp(up + WAIST[1], [row for _, row in SEAM], [column for column, _ in SEAM])

    leg = np.isin(layer, [STAGE.inks.at[name] for name in ('breech', 'breech_light', 'line')])
    crease = STAGE.stroke(*spots_turned(degrees, WAIST, *SEAM)) & leg

    return lit_from_above(np.where(crease, STAGE.inks.at['line'], layer), along < seam)


# the points two of them turn round, on the frame
MIDDLES = dict(thrown=(0, 23), lying=(0, 11))
# where the sleeves of those end, near and far, and the way each empty hand points, before they are turned
WRISTS = dict(thrown=(((-26, 32), 160), ((2, 44), 50)), lying=(((-13, 3), 0),))


def hands_of(name, degrees):
    """His empty hands on a turned picture."""
    return [open_hand(*spots_turned(degrees, MIDDLES[name], wrist), way + degrees) for wrist, way in WRISTS[name]]


def tumbled(name, degrees, *hidden):
    """A picture turned, dressed: checks, breeches, the seams of his sleeves and the crease between his legs turn with
    it. More of it may be `hidden`, in the picture's own pixels."""
    layer = trousered(checked(turned(name, degrees, *hidden), 0, degrees), 5 if not degrees else -9)
    if name == 'hit':
        return parted(layer, degrees)

    return stitched(layer, *(spots_turned(degrees, MIDDLES[name], *seam) for seam in PAINTED[name]))


# the arm he holds the hurdle with, his two feet and their ankles, far and near, before the picture is turned
SLEEVE = ((-21, 51), (5, 51), (6, 40), (4, 34), (-8, 31), (-21, 33))
FEET = ((-18, -4), (-18, 7), (17, 7), (17, -4))
ANKLES = ((6, 5), (-12, 5))


def armless(layer, degrees):
    """Knocked back without his near arm, his vest whole where it lay."""
    arm = STAGE.area(*spots_turned(degrees, WAIST, *SLEEVE))
    cloth = np.isin(layer, [STAGE.inks.at[name] for name in ('cream', 'skin_light', 'cream_shade', 'line')])

    return quilted(layer, arm & cloth)


def thrown_back(degrees):
    """Knocked off his feet, on drawn feet, his near arm left out."""
    layer = armless(tumbled('hit', degrees), degrees)
    feet = STAGE.area(*spots_turned(degrees, WAIST, *FEET))
    far, near = spots_turned(degrees, WAIST, *ANKLES)

    return stacked(kicked(far, degrees, False), kicked(near, degrees, True), STAGE.without(layer, feet))


# on his back, before he is turned: what is past the hem of his krama, which falls round his belly and his thighs and
# breaks in two folds, and where those run in
PAST_HEM = ((0, 40), (1, 20), (5, 19), (8, 16), (9, 13), (6, 11), (9, 8), (8, 4), (5, 2), (3, -6), (60, -6), (60, 40))
FOLDS = (((7, 11), (3, 12), (0, 12)), ((8, 3), (4, 5)))


def legless(layer, degrees=0):
    """On his back, down to the hem of his krama."""
    layer = STAGE.without(layer, STAGE.area(*spots_turned(degrees, (0, 11), *PAST_HEM)))
    for fold in FOLDS:
        layer = swapped(layer, STAGE.inks, CREASED, STAGE.stroke(*spots_turned(degrees, (0, 11), *fold)))

    return layer


# his far arm as he is thrown, down to the wrist, and the shoulder it turns round
FAR_ARM = (
    (196, 668), (214, 640), (236, 626), (244, 626), (256, 627), (268, 636), (276, 650), (282, 662), (262, 684), (240, 700), (214, 690),
)
FAR_SHOULDER = (218, 672)


def far_arm(degrees, shoulder):
    """That arm alone, turned to the left and hung from `shoulder`."""
    layer = STAGE.stood(turned_pose('thornman', 'thrown', degrees, FAR_SHOULDER, (), (FAR_ARM,)))
    layer = stitched(layer, *(spots_turned(degrees, (-5, 38), *seam) for seam in PAINTED['thrown'][3:]))
    wrist, way = WRISTS['thrown'][1]
    hand = open_hand(*spots_turned(degrees, (-5, 38), wrist), way + degrees)

    return moved(stacked(layer, hand), shoulder[0] + 5, shoulder[1] - 38)


def flat(degrees=0):
    """On his back without his near arm, his vest and his hip whole where it lay on them."""
    layer = tumbled('lying', degrees)
    place = lambda *corners: STAGE.area(*spots_turned(degrees, (0, 11), *corners))  # noqa: E731
    arm = place((-31, 12), (-24, 14), (-16, 14), (-10, 10), (-3, 5), (-3, -4), (-31, -4))
    layer = STAGE.without(layer, arm)

    return quilted(layer, arm & place((-25, 1), (-28, 5), (-28, 9), (-24, 13), (-16, 14), (-3, 6), (-3, 1)))
