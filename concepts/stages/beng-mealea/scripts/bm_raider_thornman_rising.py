"""The Thorn Bearer getting up from under his hurdle: on one knee with it on his shoulder, then pushing it upright as
he comes off that knee."""
from bm_raider_hurdle import point_of
from bm_raider_layers import moved, stacked
from bm_raider_thornman import drawn
from bm_raider_thornman_arms import sleeve
from bm_raider_thornman_cloth import krama
from bm_raider_thornman_heads import CLENCHED, KEY, TAILS
from bm_raider_thornman_kilt import kilt, wearing
from bm_raider_thornman_parts import AHEAD_OF_HIM, HOLD, STAGE, carried, club, grip
from bm_raider_thornman_steps import leg
from bm_raider_thornman_turned import armless, tumbled

# how far the hurdle's foot is ahead of where he sets it down, how far off the floor, and its lean
BORNE = 13, 1, 55


def kneeling():
    """His hind knee and his toes on the floor, the front foot set, the hurdle's weight across his chest."""
    front = leg((-10, 14), (1, 15), (0, 5), 'flat', False)
    hind = leg((-15, 14), (-7, 5), (-20, 6), 'push', True)
    chest = armless(tumbled('hit', -8), -8)
    chest = moved(STAGE.without(chest, STAGE.box(-30, -4, 20, 24), krama(chest)), -11, -13)
    man = stacked(wearing(stacked(front, hind), chest, kilt('sitting', -13, 16)), club('under', -10, -14))

    along, up, tilt = BORNE
    x, y = point_of(tilt, HOLD)
    fist = AHEAD_OF_HIM + along + x, up + y
    arm = sleeve((-23, 29), (-17, 20), (fist[0] - 1, fist[1] - 3))
    hood = stacked(STAGE.painted(TAILS['rest'], -37, 40, KEY), STAGE.painted(CLENCHED, -34, 45, KEY))

    return stacked(man, carried(along, up, tilt), arm, grip(along, up, tilt), hood)


def pushing():
    """Off that knee, his weight going into it."""
    return drawn(4, 5, 'under', 2, 25, CLENCHED, shy=5, back=8, bow=3, front=((-1, 12), (-3, 5), 'flat'))
