"""The streamer on the far landing: a krama's length sewn into a tail, flown from a tall bamboo so that the
raft can find the stage in the mist. Drawn a column at a time, so a wave runs down it from the pole."""
import numpy as np

from bm_inks import KRAMA, LOTUS, OUTLINE, in_light
from bm_props_matter import blank, painted, put
from bm_props_wood import bamboo, upright
from bm_scene_crossing_drowned import drowned
from bm_scene_crossing_parts import clear, lay, picture

FRAMES = 6
POLE, LONG = 106, 47
# it stands in the water off the landing: so many rows of it lie under that
DEEP = 9
SIZE = (LONG + 6, POLE + 3 + DEEP)
CLOTH = in_light(KRAMA, 'moat')
PALE = in_light(LOTUS, 'moat')


def cloth(frame):
    """A krama's red and pale checks, lit where a fold turns up to the sun, its end cut in two tails."""
    rgb, solid = np.zeros((*SIZE[::-1], 3)), np.zeros(SIZE[::-1], bool)
    turn = frame * 2 * np.pi / FRAMES
    for x in range(LONG):
        far = x / LONG
        middle = 9 + far * 5 + np.sin(x * 0.27 - turn) * (0.4 + far * 3.4)
        slope = np.cos(x * 0.27 - turn)
        half = 4.6 - far * 1.4
        for y in range(round(middle - half), round(middle + half) + 1):
            across = (y - middle) / half
            if far > 0.8 and abs(across) < (far - 0.8) * 4:
                continue

            light = 0.56 - slope * 0.22 * (0.4 + far) - across * 0.14
            # a krama's small checks: pale where two pale threads cross, red where two red ones do
            along, down = x // 2 % 2, round((across + 1) * half) // 2 % 2
            ramp = PALE if along and down else CLOTH
            step = int(np.clip(round((light - 0.14 * (not along and not down)) * (len(ramp) - 1)), 1, len(ramp) - 1))
            rgb[y + 1, x + 5], solid[y + 1, x + 5] = ramp[step], True

    return rgb, solid


def edged(rgb, solid):
    """A dark line under it and at its end, none along its lit upper edge."""
    above, left = np.pad(solid, ((1, 0), (0, 0)))[:-1], np.pad(solid, ((0, 0), (1, 0)))[:, :-1]
    edge = ~solid & (above | left)
    rgb[edge] = OUTLINE['moat']

    return picture(rgb, solid | edge)


def streamer(frame):
    pole = put(blank(4, POLE + DEEP), upright(bamboo, 4, POLE + DEEP, 9, base=0.62), 'bamboo')
    out = lay(clear(*SIZE), painted(pole, 'moat'), 1, SIZE[1] - 1)

    return drowned(lay(out, edged(*cloth(frame)), 0, SIZE[1] - 1), SIZE[1] - DEEP, 5)


def streamer_frames():
    return [streamer(frame) for frame in range(FRAMES)]
