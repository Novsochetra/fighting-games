"""The Thorn Bearer's frames: he moves behind his hurdle, and it moves a beat after him."""
from bm_raider_hurdle import point_of
from bm_raider_inks import CLEAR
from bm_raider_layers import moved, stacked
from bm_raider_thornman_arms import sleeve
from bm_raider_thornman_bodies import dressed
from bm_raider_thornman_cloth import krama
from bm_raider_thornman_heads import AHEAD, KEY
from bm_raider_thornman_heads_back import BACK
from bm_raider_thornman_kilt import kilt, wearing
from bm_raider_thornman_parts import AHEAD_OF_HIM, HOLD, STAGE, carried, club, grip, rocking
from bm_raider_thornman_steps import leg
from bm_raider_thornman_turned import armless, tumbled

# where the ankles of his feet are on guard, and in everything he does without leaving it
HIND, GUARD = -22, 11
# half the width of his near sleeve at the shoulder, at the elbow and at the wrist as it folds
FOLDED = 5, 4, 2.7


def braced(down, nod, swing, along=0, rock=0, late=(0, 0, 0)):
    """Set behind the hurdle, its foot on the floor: it rocks as he leans on it, and what hangs on him comes `late`."""
    return stacked(*dressed('stance', down, nod, swing, AHEAD, late=late), rocking(along, rock), grip(along))


def drawn(down, nod, swing, along=0, tilt=0, face=AHEAD, shy=0, back=0, bow=0, front=((7, 13), (5, 5), 'flat')):
    """The hurdle pulled in to his chest, his weight `back` on the hind foot, the front one drawn in after it."""
    man, hood = dressed('drawn', down, nod, swing, face, shy, back, bow, front)

    x, y = point_of(tilt, HOLD)
    wrist = AHEAD_OF_HIM + along + x - 1, y - 2
    # his elbow folds in on his ribs as he sits back
    arm = sleeve((-1 - back - bow, 37 - down), (1 - back, 31 - down), wrist, FOLDED)
    painted = STAGE.cut(man, STAGE.box(7 - back - bow, 24 - down, 20, 44 - down), ('cream', 'cream_shade', 'skin_light'))
    man = STAGE.without(man, painted != CLEAR)

    return stacked(man, hood, carried(along, 0, tilt), arm, grip(along, -2, tilt), hood)


def shoved(along, lift, tilt, swing, face, shy, down=0, drive=0, pushes=False):
    """At full arm's length, his shoulders `drive` pixels further into it, and as he `pushes` his hind leg one line from
    the hip to its toes: no thorn goes further than the blow does. His head hangs back between his shoulders, `shy`
    pixels from where the painter has it, so the canes never hide his face."""
    man = stacked(*dressed('shove', down, 1, swing, face, shy, bow=-drive, tail='out', pushes=pushes))

    return stacked(man, carried(along, lift, tilt), grip(along, lift - 2, tilt))


def rocked(along, tilt, foot=0, up=0, face=BACK, at=(-23, 57), over=0):
    """Thrown back over his hind foot, which stays where he stood on guard, his front one on its heel, the hurdle
    tipping on to him. `up` is how many degrees his chest has come forward again, and `over` how far his hips."""
    front = leg((over - 6, 20), (over + 2, 14), (over + 1, 6), 20, False)
    hind = leg((over - 10, 20), (over - 13, 13), (HIND, 5), 'flat', True)
    chest = armless(tumbled('hit', -up), -up)
    chest = STAGE.without(chest, STAGE.box(-30, -4, 20, 24), krama(chest))
    chest = moved(stacked((chest, False), STAGE.painted(face, *at, KEY)), along, 0)
    waist = over - 5
    man = stacked(wearing(stacked(front, hind), chest, kilt('apart', waist, 25)), club('under', waist - 1, -4))
    x, y = point_of(tilt, HOLD)
    fist = AHEAD_OF_HIM + foot + x, y
    arm = sleeve((along - 13, 42), (fist[0] - 7, fist[1] - 11), (fist[0] - 0.5, fist[1] + 0.5))

    return stacked(man, carried(foot, 0, tilt), arm, grip(foot, 0, tilt))
