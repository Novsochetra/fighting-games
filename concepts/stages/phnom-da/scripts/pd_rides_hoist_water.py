"""The flood in the hoist's shaft once it has left the cave's dark lake: silt washed out of the hill, in the light of a
lamp; and what the terraces' green tank, which stands clear of all that, sends over the broken wall up there."""
import numpy as np

from pd_fx_tools import SPILL, picture as painted
from pd_rides_stage_water import torn_fall
from pd_water import whole
from pd_water_looks import LOOKS

FRAMES = range(4)
# how much of the day's colours is left down here
LAMPLIT = np.array((0.78, 0.72, 0.66))
# what goes over the broken wall: [first column, how wide, how far down], the hoist's own way left free
SHEETS = ((40, 8, 58), (126, 13, 92), (352, 5, 66), (388, 24, 112), (458, 7, 50), (486, 15, 86), (556, 6, 72))
OVER_WALL = 120
SILT = [(74, 63, 46), (94, 80, 57), (115, 100, 71), (136, 121, 88), (153, 142, 109), (167, 162, 134), (181, 180, 155)]
ON_SILT = [(188, 168, 116), (216, 196, 142), (232, 221, 184), (245, 239, 216)]
# the tank's own water as it falls, dark to bright, for each step of the other falls' cream
TANK = [(96, 114, 96), (134, 152, 131), (170, 185, 164), (208, 217, 197), (240, 242, 228)]


def dimmed(colour):
    return tuple(int(part) for part in np.array(colour) * LAMPLIT)


def shaft_look():
    return {
        **LOOKS['terraces'],
        'ramp': [dimmed(colour) for colour in SILT],
        'light': [dimmed(colour) for colour in ON_SILT],
        'foam': (218, 216, 201),
        'glint': [((240, 196, 124), 5), ((255, 176, 92), 3)],
        'far': dimmed((173, 173, 148)), 'steep': 1.1, 'threads': 15, 'sheen': 0.1,
    }


def of_the_tank(fall):
    out = fall.copy()
    for cream, green in zip(SPILL, TANK, strict=True):
        out[(fall[..., :3] == cream).all(-1), :3] = green

    return out


def sheets(frame):
    """Thin falls down the wall's face, each torn to spray on its way."""
    out = np.zeros((OVER_WALL, 600, 4))
    for left, wide, tall in SHEETS:
        fall = torn_fall((wide, OVER_WALL - 2), tall, frame, 600 + left)
        spot = out[2:, left : left + wide]
        spot[fall[..., 3] > 0] = fall[fall[..., 3] > 0]
        # it bends over the edge it leaves
        out[1, left : left + wide] = np.where(out[2, left : left + wide, 3:] > 0, (*SPILL[4], 255), 0)

    return painted(of_the_tank(out)).convert('RGBA')


def pictures():
    look = shaft_look()
    out = {f'ride/hoist-silt-{frame}': painted(whole(look, frame)) for frame in FRAMES}
    out.update({f'ride/hoist-weir-{frame}': sheets(frame) for frame in FRAMES})

    return out
