"""The watchman's clay fire bowl under his stage: a low stove of red clay gone grey at the rim, its draught hole
lit from inside, a bed of embers in it and two small tongues of flame that come and go."""
import numpy as np

from pd_dress_water_motion import shadowed
from pd_kit_matter import noise, ramp
from pd_zone_fields_props import EDGE
from pd_zone_fields_tools import blank, picture, ringed

WIDE, TALL, RIM = 21, 23, 11
CLAY = ramp('#3f2a22', '#64402f', '#8a5a40', '#ab7752', '#c99a70')
COALS = ((70, 34, 28), (150, 52, 26), (222, 98, 34), (250, 176, 74))
FLAME = {'r': (222, 98, 34), 'o': (248, 168, 66), 'y': (255, 232, 160)}
# the bowl from its rim down: its half breadth row by row
BOWL = (9, 9, 8, 8, 7, 6, 5, 5, 6, 7)
# the flames over the bed, beat by beat
TONGUES = (
    ('.....r.....', '.....or....', '..r..oo....', '..o.oyo..r.', '.oo.oyo..o.', '.oyooyyooo.', '.oyyoyyoyo.'),
    ('....r......', '....o......', '....oo..r..', '.r..yo..o..', '.o.oyyo.oo.', '.ooooyyoyo.', '.oyyoyyyyo.'),
    ('...........', '..r...r....', '..o..oo....', '..oo.oy....', '.oyo.oyo.r.', '.oyooyyooo.', '.oyyyyyoyo.'),
    ('.....r.....', '.....o..r..', '....oo..o..', '.r..oyo.o..', '.o.ooyo.oo.', '.ooooyyoyo.', '.oyyoyyyyo.'),
)


def bowl(out):
    middle = WIDE // 2
    wear = noise((32, 32), (4, 3), 812)
    for step, half in enumerate(BOWL):
        for side in range(-half, half + 1):
            tone = 2.7 - side / half * 1.3 + wear[step, side + half] * 0.5 + (step == 0) * 1.0 - (step == 2) * 0.9 - (step > 7) * 0.4
            out[RIM + step, middle + side] = (*CLAY[int(np.clip(round(tone), 0, 4))].astype(int), 255)
    out[RIM + 5:RIM + 8, middle - 1:middle + 2, :3] = [[COALS[1]] * 3, [COALS[2]] * 3, [COALS[1]] * 3]

    return out


def embers(out, beat):
    """The coals heaped over the rim, each brighter and duller in its own turn."""
    middle = WIDE // 2
    for side in range(-7, 8):
        high = 1 + (abs(side) < 6) + (abs(side) < 3)
        for step in range(high):
            glow = np.sin(side * 2.1 + step * 1.7 + beat * np.pi / 2) + 1.6 - abs(side) * 0.12
            out[RIM - 1 - step, middle + side] = (*COALS[int(np.clip(round(glow), 0, 3))], 255)

    return out


def flames(out, beat):
    for row, letters in enumerate(TONGUES[beat]):
        for column, letter in enumerate(letters):
            if letter != '.':
                out[RIM - 1 - len(TONGUES[beat]) + row, WIDE // 2 - 5 + column] = (*FLAME[letter], 255)

    return out


def fire_bowl(beat):
    """The line round it is its clay's own dark; none round the fire."""
    out = blank(WIDE, TALL - 2)
    out = ringed(bowl(out), EDGE)[1:, 1:-1]

    return shadowed(picture(flames(embers(out, beat), beat)))


def ember_pieces():
    return {f'fields-embers-{beat}': fire_bowl(beat) for beat in range(len(TONGUES))}
