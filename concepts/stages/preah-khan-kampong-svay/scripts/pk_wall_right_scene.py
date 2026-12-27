"""The far wall of the hall as `gate-scene` has it, with the evening's ray on it: the painting's grain goes, its joints are
looked for along their own lines, and every stone and every step of the ray is of one tone or two."""
import numpy as np

from pk_wall_painted_cut import GATE_SCENE, LUMA, painting
from pk_wall_painted_sheets import neighbours
from pk_wall_painted_stones import moved, parts
from pk_wall_painted_tones import calmed

# the wall in the scene
BOX = (262, 121, 368, 181)
# a joint is darker than so much of what is beside it, along so many pixels of its line, and so long at the least
JOINT, ALONG, LONG = 0.92, 3, 5
# how far round it a pixel of a stone looks for its light
ROUND = 3
# the light each next tone begins at: the wall's own, then the steps of the ray
DUSK_LIGHTS, RAY_LIGHTS = (31, 37, 43), (50, 60, 72, 84)
DUSK = ((34, 26, 20), (43, 32, 23), (51, 37, 26), (59, 43, 29))
RAY = ((72, 50, 27), (92, 63, 31), (112, 77, 36), (134, 92, 41))
JOINTS_DUSK, JOINTS_RAY = (25, 20, 16), ((46, 33, 22), (58, 41, 24), (74, 51, 27), (92, 64, 31))


def shifted(light, step):
    return moved(np.pad(light, 4, mode='edge'), step)[4:-4, 4:-4]


def lines(light, axis, share=JOINT, least=LONG):
    """The joints that run one way: level ones for 1, upright ones for 0."""
    def way(steps, across):
        return (0, steps) if (axis == 1) != across else (steps, 0)

    line = np.median([shifted(light, way(step, False)) for step in range(-ALONG, ALONG + 1)], 0)
    sides = [np.maximum(shifted(line, way(2 * side, True)), shifted(line, way(3 * side, True))) for side in (1, -1)]
    found = parts(line < share * np.minimum(*sides))
    long_ones = [name for name in np.unique(found[found > 0]) if np.ptp(np.nonzero(found == name)[axis]) + 1 >= least]

    return np.isin(found, long_ones)


def smooth(light, stone):
    """The middle light of the stone round every pixel, no joint among it."""
    padded, on = np.pad(light, ROUND, mode='edge'), np.pad(stone, ROUND)
    near = np.ma.masked_array(neighbours(padded, ROUND), ~neighbours(on, ROUND))

    return np.ma.median(near, 0).filled(0)[ROUND:-ROUND, ROUND:-ROUND]


def hall_wall():
    x0, y0, x1, y1 = BOX
    light = painting(GATE_SCENE)[y0:y1, x0:x1] @ LUMA
    joint = lines(light, 0) | lines(light, 1)
    tones = np.array(DUSK + RAY, float)
    tone = calmed(np.searchsorted(DUSK_LIGHTS + RAY_LIGHTS, smooth(light, ~joint)), rounds=3, least=4)
    out = tones[tone]
    dark = np.array((JOINTS_DUSK,) * len(DUSK) + JOINTS_RAY, float)[tone]
    out[joint] = dark[joint]

    return np.dstack([out, np.full(light.shape, 255.0)])
