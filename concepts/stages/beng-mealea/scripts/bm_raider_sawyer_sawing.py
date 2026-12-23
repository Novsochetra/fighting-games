"""The Sawyer at his work: down on one knee, the blade set, and a stroke that slides the saw along one line."""
import numpy as np

from bm_raider_inks import CLEAR
from bm_raider_layers import moved, stacked
from bm_raider_saw import saw
from bm_raider_sawyer_bodies import kneeling
from bm_raider_sawyer_joints import far_fist, gripping, on_saw, reaching
from bm_raider_sawyer_parts import STAGE, hat, head, scarf
from bm_raider_sawyer_turned import turned

# how far ahead of his feet the code cuts the span, at the floor line
CUT = 30
# his far fist, so far along the stick from the near one
APART = 7
# his hammer hung by its head from the back of his belt, as the painter had only its end stick out behind him there
HAMMER = '''
.sSSs.
sSSaae
sSaaae
.saae.
..ah..
..ah..
..ah..
.ah...
.ah...
.hh...
'''
HAMMER_KEY = dict(S='steel', s='steel_shade', e='steel_shade', a='hide', h='hide_shade')


def held(hold, degrees):
    """The saw in both his fists, its stick ending in the near one: the blade, and the far fist on it."""
    far = on_saw(hold, degrees, APART)

    return far, saw(STAGE, hold, degrees, APART + 5, 1)


def knelt(nod, hold, degrees, kind):
    """On one knee, the blade over the cut: going in, or lifted out."""
    legs_, chest = kneeling()
    far, blade = held(hold, degrees)

    return stacked(
        hat(2, nod - 8), legs_, reaching((3, 30 + nod), far, far=True), moved(chest, -1, nod), blade, far_fist(far),
        scarf(0, nod - 9), gripping((-6, 31 + nod), hold), head(0, nod - 8, kind=kind),
    )


def sawing(lean, dip, hand, kind, lag=0, nod=0, blown='back'):
    """The stroke: his near fist goes along the line to one cut in the floor and the blade with it, what is under the
    floor out of sight. His shoulders `lean` over it and `dip`, his head by `nod` more."""
    legs_, chest = kneeling()
    long, tilt = np.hypot(CUT - hand[0], hand[1]), -np.degrees(np.arctan2(hand[1], CUT - hand[0]))
    hold = on_saw(hand, tilt, 4)
    blade = saw(STAGE, hold, tilt, 9, 8, end=False)
    blade[STAGE.spots()[1] < 0] = CLEAR
    far = on_saw(hand, tilt, 7)
    face = (1 + lean, -8 - dip - nod)

    return stacked(
        hat(3 + lean, -8 - dip + lag), legs_, reaching((min(5 + lean, 3 + 2 * lean), 30 - dip), far, far=True),
        moved(STAGE.leaning(chest, 20, 34, lean), 0, -dip), blade, far_fist(far), scarf(1 + lean, -9 - dip, blown),
        gripping((-5 + lean, 31 - dip), hand), head(*face, kind=kind),
    )


def risen(degrees, kind):
    """Half down, on bent legs, the saw held out over the floor."""
    legs_ = STAGE.without(STAGE.cut(turned('hit', 0), STAGE.box(-20, -2, 20, 20)), STAGE.box(-20, 17, -11, 22))
    chest = moved(kneeling()[1], 0, 1)
    hold = (3, 28)
    far, blade = held(hold, degrees)

    return stacked(
        hat(3, -7), legs_, reaching((4, 32), far, far=True), chest, STAGE.painted(HAMMER, -13, 26, HAMMER_KEY), blade,
        far_fist(far), scarf(1, -8), gripping((-5, 32), hold), head(1, -7, kind=kind),
    )
