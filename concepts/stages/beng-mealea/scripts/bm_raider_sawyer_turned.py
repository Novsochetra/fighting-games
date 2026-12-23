"""The Sawyer's pictures and single arms turned while still big, then shrunk, so a turned arm is as crisp
as a painted one."""
import numpy as np

from bm_raider_joints import around
from bm_raider_kept import turned_pose
from bm_raider_layers import moved
from bm_raider_poses import RAIDERS
from bm_raider_sawyer_parts import STAGE
from bm_raider_sawyer_shine import highlit

# in the pictures' own pixels: the point a pose turns round, and what is drawn anew rubbed out: the saw and his head,
# and as he is thrown the hat on his back and the hand that keeps the saw
TURNED = dict(
    hit=((1200, 810), (
        ((1243, 786), (1300, 786), (1440, 812), (1430, 872), (1290, 834), (1243, 816)),
        ((1264, 608), (1362, 608), (1362, 690), (1336, 712), (1304, 706), (1290, 684), (1264, 646)),
    )),
    hacked=((633, 270), (
        ((815, 361), (829, 333), (983, 368), (983, 459), (878, 459)), ((808, 354), (983, 354), (983, 459), (808, 459)),
        ((745, 193), (759, 207), (794, 207), (836, 158), (836, 88), (752, 88), (731, 130), (717, 109), (717, 144)),
    )),
    thrown=((700, 740), (
        ((522, 576), (636, 576), (636, 626), (600, 636), (574, 642), (558, 660), (522, 664)),
        ((516, 668), (552, 655), (562, 655), (577, 695), (591, 725), (610, 755), (610, 768), (575, 772), (516, 740)),
        ((760, 626), (816, 626), (816, 682), (760, 682)),
    )),
    lying=((1250, 830), (
        ((1112, 894), (1384, 894), (1384, 954), (1112, 954)),
        ((1012, 766), (1114, 766), (1110, 800), (1092, 818), (1070, 836), (1046, 850), (1012, 868)),
    )),
)
# where the light lies on the near arm of each
SHINE = dict(hacked=((696, 184), (742, 277)), thrown=((609, 669), (695, 676)), lying=((1150, 836), (1216, 862)))
# an arm alone: whose picture, its shoulder, its corners
ARMS = dict(
    # his empty far arm as he is thrown, its hand open
    thrown_far=('thrown', (650, 650), (
        (642, 634), (660, 626), (672, 616), (704, 600), (708, 584), (724, 570), (742, 568), (762, 580), (762, 598),
        (760, 612), (740, 620), (716, 624), (706, 640), (690, 654), (676, 662), (660, 656),
    )),
    # the same one from the elbow on
    far_fore=('thrown', (690, 638), (
        (680, 624), (704, 600), (708, 584), (724, 570), (742, 568), (762, 580), (762, 598), (760, 612), (740, 620), (716, 624),
        (706, 640), (696, 652), (684, 648),
    )),
    # his apron's skirt as he lies, which hangs from the belt
    skirt=('lying', (1262, 830), ((1262, 780), (1338, 780), (1338, 838), (1278, 838), (1278, 812), (1262, 812))),
)


def turned(name, degrees, more=()):
    """A pose turned, with what is always drawn anew rubbed out of it and `more` with that."""
    middle, rub = TURNED[name]

    return STAGE.stood(turned_pose('sawyer', name, degrees, middle, rub + more))


def spots_of(name, degrees, *pixels):
    """Where on the frame pixels of a picture are once that is turned."""
    middle, _ = TURNED[name]
    foot, floor = RAIDERS['sawyer'][1]['poses'][name]
    root = np.array([middle[0] - foot, floor - middle[1]]) / 7
    for column, row in pixels:
        yield root + around(((column - middle[0]) / 7, (middle[1] - row) / 7), degrees)


def grip_of(degrees):
    """Where the near hand of the thrown picture is once that is turned."""
    return next(spots_of('thrown', degrees, (772, 656)))


def shining(name, degrees, more=()):
    """A turned picture with the light laid anew on its near arm."""
    return highlit(turned(name, degrees, more), *spots_of(name, degrees, *SHINE[name]))


def arm(name, degrees):
    picture, shoulder, corners = ARMS[name]

    return STAGE.stood(turned_pose('sawyer', picture, degrees, shoulder, (), (corners,)))


def hung(name, degrees, place):
    """The same, the point it turns round set down at a place."""
    picture, (x, y), _ = ARMS[name]
    foot, floor = next(sheet['poses'][picture] for sheet in RAIDERS['sawyer'] if picture in sheet['poses'])

    return moved(arm(name, degrees), round(place[0] - (x - foot) / 7), round(place[1] - (floor - y) / 7))


def legless(layer, degrees):
    """A lying body to its belt, its legs still in the air and the skirt of its apron with them."""
    tip = degrees / 60
    legs = ((-4, 5), (-4, 14), (4, 14), (4, 26), (36, 26), (36, 5))

    return STAGE.without(layer, STAGE.area(*((x, round(y + (x - 4) * tip)) for x, y in legs)))
