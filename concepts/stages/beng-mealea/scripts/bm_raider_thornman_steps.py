"""The Thorn Bearer's plod. His legs are drawn round their bones, so each foot stands where the floor carries it: the
one with his weight on it goes back by the same five or six pixels every frame."""
import numpy as np

from bm_raider_inks import CLEAR
from bm_raider_layers import stacked
from bm_raider_limbs import limb
from bm_raider_thornman_cloth import STAGE
from bm_raider_thornman_feet import foot, kicked

NEAR = ('breech_light', 'breech', 'breech')
FAR = ('breech', 'breech', 'line')
# more from above than from the left: it lies along the top of a thigh, whichever way the leg goes
ABOVE = (-0.5, 0.86)
# each step of one side: the leg he stands on and the one that swings, hip, knee and ankle, and how its foot is
STEPS = (
    dict(stands=((4, 21), (10, 13), (7, 5), 'flat'), swings=((-3, 21), (-9, 13), (-15, 5), 'push')),
    dict(stands=((3, 21), (8, 13), (2, 5), 'flat'), swings=((-2, 21), (-6, 13), (-16, 9), 'hang')),
    dict(stands=((2, 21), (4, 13), (-4, 5), 'flat'), swings=((-1, 21), (3, 13), (-9, 10), 'hang')),
    dict(stands=((-3, 21), (-4, 13), (-10, 5), 'flat'), swings=((3, 21), (11, 16), (5, 8), 'swing')),
)


def folded(cloth, knee):
    """Two folds run in from the back of the knee, dark where the cloth is, and one over the thigh a step darker than
    its light."""
    ink = STAGE.inks.at
    x, y = (round(place) for place in knee)
    for fold in (((x - 5, y - 2), (x - 1, y)), ((x - 3, y - 5), (x + 1, y - 3))):
        cloth[STAGE.stroke(*fold) & (cloth != CLEAR)] = ink['line']

    for fold in (((x - 2, y + 4), (x + 1, y + 2)), ((x - 4, y + 7), (x - 2, y + 6))):
        cloth[STAGE.stroke(*fold) & (cloth == ink['breech_light'])] = ink['breech']

    return cloth


def leg(hip, knee, ankle, kind, near, tones=None):
    """A leg in loose breeches, gathered over the ankle; the near one has a plane of light along its thigh and its
    shin. `kind` is how its foot is drawn, or how many degrees a flat one is turned; `tones` its cloth, if not its
    side's own."""
    long = np.hypot(*np.subtract(ankle, knee))
    calf, cuff = (tuple(np.add(knee, np.subtract(ankle, knee) * part)) for part in (0.4, 1 - 3.3 / long))
    shine = -0.08 if near else 0.3
    cloth = folded(limb(STAGE, (hip, knee, calf, cuff), (4.9, 4.6, 4.3, 3.1), tones or (NEAR if near else FAR), 0, shine, ABOVE), knee)

    sole = foot(kind, ankle, near) if isinstance(kind, str) else kicked(ankle, kind, near)

    return stacked(cloth, sole) if kind == 'swing' else stacked(sole, cloth)


def legs(step, near):
    """His legs in one of the four steps; `near` is whether he stands on the leg on our side."""
    table = STEPS[step]
    stands, swings = leg(*table['stands'], near), leg(*table['swings'], not near)

    return stacked(swings, stands) if near else stacked(stands, swings)
