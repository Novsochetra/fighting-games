"""The Thorn Bearer's plod behind his hurdle. Foot, hurdle and weight come down in one frame, the hurdle's top rolls on over
it, then he hauls it back on to his chest and lifts it while his other leg comes past. Its thorns bend a frame late, his
head sinks after his chest, and his elbow gives as the hurdle comes to him."""
import numpy as np

from bm_raider_hurdle import OVER, PIVOT, SIDE, STARTS, Lie, canes, lashed
from bm_raider_layers import moved, stacked
from bm_raider_thorns import stamped, thorn
from bm_raider_thornman_kilt import kilt, wearing
from bm_raider_thornman_parts import AHEAD_OF_HIM, STAGE, club, grip, head, walking_chest
from bm_raider_thornman_steps import legs

# each frame of a step: how high his chest is, his club, how far the hurdle is off the floor, how far its top and its foot
# are ahead of where it stands upright, how many degrees the tips of its thorns hang back, how far his head and then his
# krama's ends are still over his chest, and how far his elbow gives
STEP = (
    dict(up=-2, swing='under', lift=0, top=0, foot=0, whip=9, late=1, tail=1, elbow=0),
    dict(up=-1, swing='rest', lift=0, top=1, foot=0, whip=4, late=-1, tail=1, elbow=0),
    dict(up=0, swing='out', lift=1, top=0, foot=0, whip=-6, late=0, tail=0, elbow=1),
    dict(up=1, swing='rest', lift=2, top=-1, foot=1, whip=-9, late=0, tail=-1, elbow=1),
)
# how far his kilt's hem swings in each frame of his two steps
SWAYS = {True: (-1, -2, 0, 1), False: (1, 1, 0, -2)}
# over its upper rope the hurdle leans by itself, and under its lower one: their dark hides the step in the canes
UPPER, LOWER = 44, 7
# the padding under his elbow
ELBOW = 1, 13, 40


def leaning_by(up, top, foot):
    return top if up >= UPPER else foot if up <= LOWER else 0


def rocked_hurdle(top, foot, whip):
    """The hurdle upright but for a pixel at either end, which is a degree or two, with the tips of its thorns behind."""
    lie = Lie(0)
    whole = lashed(canes(STAGE.inks, lie), STAGE.inks, lie)
    by = np.vectorize(leaning_by)(lie.y[:, 0], top, foot)
    grid = np.array([np.roll(row, step) for row, step in zip(whole, by)])

    for up, across, long in OVER:
        stamped(grid, STAGE.inks, lie.spot(up, across + leaning_by(up, top, foot)), thorn(80 + whip / 3, 34 + whip, long))

    for up, long in SIDE:
        stamped(grid, STAGE.inks, lie.spot(up, STARTS[-1] - 2 + leaning_by(up, top, foot)), thorn(8 + whip / 3, 36 + whip, long))

    return grid


def given(arm, by):
    """His sleeve with the elbow `by` pixels lower, the shoulder and the wrist where they were."""
    first, last, row = ELBOW
    x, y = STAGE.spots()
    under = (x > first) & (x < last) & (y < row)

    return np.where(under, moved(arm, 0, -by), arm)


def step(place, near, sway, frame):
    """One frame of a heavy step. As his near leg swings through, that shoulder hangs back and the club comes ahead."""
    up, lift, top = frame['up'], frame['lift'], frame['top']
    chest, arm = (moved(layer, 0, up) for layer in walking_chest())
    turn = 0 if near else -1
    cloth = kilt('apart' if place in (0, 3) else 'passing', 1, 28 + up, sway)
    hood = head(-3 + top, up + frame['late'], late=frame['tail'])
    man = stacked(wearing(legs(place, near), chest, cloth), club(frame['swing'], -turn, up), hood)
    hurdle = STAGE.placed(rocked_hurdle(top, frame['foot'], frame['whip']), AHEAD_OF_HIM - PIVOT, lift + PIVOT - 1)

    return stacked(man, moved(given(arm, frame['elbow']), turn, 0), hurdle, grip(0, lift))


def walk():
    return [step(place, near, SWAYS[near][place], frame) for near in (True, False) for place, frame in enumerate(STEP)]
