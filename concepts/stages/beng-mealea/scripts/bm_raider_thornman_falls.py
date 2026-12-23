"""The Thorn Bearer off his feet, with his hurdle in his arms and without it: thrown, struck on the floor, and lying."""
import numpy as np

from bm_raider_hurdle import PIVOT, hurdle, point_of
from bm_raider_inks import CLEAR
from bm_raider_layers import moved, stacked
from bm_raider_limbs import limb
from bm_raider_thornman_arms import PAINTED, open_hand, sleeve, stitched
from bm_raider_thornman_cloth import checked, trousered, uncaned
from bm_raider_thornman_feet import shod
from bm_raider_thornman_gear import MITT
from bm_raider_thornman_heads import KEY
from bm_raider_thornman_heads_back import BACK
from bm_raider_thornman_parts import HOLD, STAGE, pose
from bm_raider_thornman_steps import leg
from bm_raider_thornman_thrown import thrown
from bm_raider_thornman_turned import WAIST, far_arm, flat, hands_of, legless, spots_turned, thrown_back, tumbled

# where his near arm is hung, in the picture of him knocked back, before it is turned
SHOULDER = (-12, 41)
# his far shoulder as he lies on his back, hidden by his chest
FAR_ROOT = (-19, 18)


def crowned(body, face, at, neck=None):
    """A body off its feet with its head on: `at` is the left top pixel of his hood, `neck` where the vest's collar
    runs up into it."""
    collar = limb(STAGE, neck, (3, 4), ('tan', 'tan_shade', 'brown')) if neck else STAGE.empty()

    return stacked(collar, (body, False), STAGE.painted(face, *at, KEY))


def flung(degrees, face, at, neck=None):
    """Thrown, both hands empty and open: `at` is where his head is, his arms where the painter has them."""
    body, club = thrown(degrees)
    man = stacked(crowned(body, face, at, neck), *hands_of('thrown', degrees))

    return man if club is None else stacked(club, man)


def bereft():
    """The hurdle gone from his hands, his arms still up."""
    layer = pose('overhead')
    above = STAGE.box(-40, 52, 60, 90)
    body = stitched(uncaned(STAGE.without(layer, above, STAGE.box(-4, 44, 5, 60))), *PAINTED['overhead'])
    hands = open_hand((-10, 52), 100), open_hand((13, 52), 70)

    return stacked(shod(trousered(checked(body)), -21, 14), *hands, STAGE.painted(BACK, -12, 51, KEY))


def arm_to(shoulder, elbow, fist):
    """His near arm bent to a fist, told by the pixel of the rope it is round."""
    x, y = fist

    return stacked(sleeve(shoulder, elbow, (x - 0.5, y - 0.5)), STAGE.painted(MITT, x - 1, y + 3, KEY))


def held(degrees, face, at, neck, tilt, fist, elbow):
    """Thrown with the hurdle still in his arms: `fist` is where he has it by the rope, his arm bent at `elbow`."""
    along, up = point_of(tilt, HOLD)
    bundle = STAGE.placed(hurdle(STAGE.inks, tilt), fist[0] - along - PIVOT, fist[1] - up + PIVOT - 1)
    man = crowned(thrown_back(degrees), face, at, neck)

    return stacked(man, bundle, arm_to(*spots_turned(degrees, WAIST, SHOULDER), elbow, fist))


def skirts_up(tip):
    """The hem of his krama thrown up as his hips come down under it, its underside in shade."""
    x, y = tip
    whole = STAGE.area((x - 14, y - 7), (x - 5, y - 2), tip, (x + 1, y - 4), (x - 2, y - 11))
    under = STAGE.box(x - 1, y - 9, x + 1, y - 1)
    ink = STAGE.inks.at

    return checked(np.where(whole, np.where(under, ink['red_shade'], ink['red']), CLEAR), 2, 20)


def lying(degrees=0):
    """On his back down to the hem of his krama, his near hand open beside him."""
    return stacked(legless(tumbled('lying', degrees), degrees), *hands_of('lying', degrees))


def landed(degrees, rise, face, at, near, far, arm, hem=None):
    """On his back on the floor, his legs told from hip to foot, and his krama's hem thrown up to a place. His far arm is
    up behind his chest, told by its elbow, its wrist and the way its hand hangs, or has dropped over it, so many degrees
    from where he reaches ahead."""
    collar = ((at[0] + 14, at[1] - 7), (-21, 9 + rise))
    body = crowned(moved(lying(degrees), 0, rise), face, at, collar)
    man = stacked(leg(*far, False), leg(*near, True), body)
    if hem:
        man = stacked(man, skirts_up(hem))

    if isinstance(arm, tuple):
        elbow, wrist, way = arm

        return stacked(sleeve(FAR_ROOT, elbow, wrist), open_hand(wrist, way), man)

    return stacked(man, far_arm(arm, (-13, 17 + rise)))


def legged(layer, rise, face, nod, near, far):
    """Flat on his back, his legs told from hip to foot, his face turned by `nod`."""
    collar = ((-26, 11 + rise), (-22, 11 + rise))
    body = crowned(moved(layer, 0, rise), face, (-41, 17 + rise + nod), collar)

    return moved(stacked(leg(*far, False), leg(*near, True), body), -3, 0)


def buried(degrees, rise, foot, tilt, man, slid=(0, 0)):
    """On his back under it: it lies on him from his hips to his shins, his near arm on its elbow and bent up to the
    rope, or `slid` so far off it. `man` is his face, its nod and his two legs."""
    bundle = STAGE.placed(hurdle(STAGE.inks, tilt), foot[0] - PIVOT, foot[1] + PIVOT - 1)
    along, up = np.add(point_of(tilt, HOLD), slid)
    arm = arm_to((-24, 8.5), (-15.5, 5), (foot[0] + along, foot[1] + up))

    return stacked(legged(legless(flat(degrees), degrees), rise, *man), bundle, arm)


def let_go(rise, foot, tilt, man):
    """Lying under it, his hand fallen beside him."""
    bundle = STAGE.placed(hurdle(STAGE.inks, tilt), foot[0] - PIVOT, foot[1] + PIVOT - 1)

    return stacked(legged(lying(), rise, *man), bundle)
