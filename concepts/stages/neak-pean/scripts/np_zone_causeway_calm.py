"""The still lake of the Drowned Causeway: its tones, and how the painted morning (`np-sky-edge`) is washed
into them without touching the painter's own clusters."""
import numpy as np

from np_layers_water_kit import LIGHT, TALL, mix, rgb
from np_layers_water_shore import CAUSEWAY_HORIZON as HORIZON

# the lake's tone on these of its rows, at the left and at the right: pale under the shore, jade at the foot
LAKE_ROWS = np.array((0, 30, 75, 124))
# the road's own light. Its sky: straw where the sun comes up, blue green away from it, at the top and over the shore
MORNING = {
    'sky': (((0.68, 0.77, 0.76), (0.58, 0.74, 0.8)), ((1.0, 0.83, 0.6), (0.96, 0.85, 0.7))),
    'lake': np.array([
        ((198, 190, 152), (174, 192, 176)), ((158, 175, 152), (146, 175, 167)), ((120, 150, 138), (110, 147, 144)),
        ((90, 127, 121), (82, 123, 125)),
    ], float),
}
# the ride's, which ends behind the tree on the landing: more gold, and the lake darker and greener
RIDE = {
    'sky': (((0.62, 0.67, 0.62), (0.55, 0.65, 0.64)), ((0.95, 0.81, 0.58), (0.89, 0.81, 0.65))),
    'lake': np.array([
        ((200, 194, 157), (192, 192, 160)), ((142, 163, 139), (138, 163, 142)), ((78, 115, 106), (76, 114, 107)),
        ((50, 89, 88), (49, 88, 88)),
    ], float),
}
# the woods on the shore: so many rows, darker than this, and what the haze before them takes
WOODS, WOODED, HAZE, HAZED = 16, 178, rgb('#ccd0b0'), 0.4
# under the shore lie its mirrored palms, no measure of the water
MIRRORED = 12


def toned(row, side, light=MORNING):
    return np.array([np.interp(row, LAKE_ROWS, light['lake'][:, side, i]) for i in range(3)])


def still_water(row):
    """The lake's plain tone on a row of the screen."""
    return (toned(row - HORIZON, 0) + toned(row - HORIZON, 1)) / 2


def between(left, right, width):
    """One colour going over into another from a row's left end to its right."""
    across = np.linspace(0, 1, width)[:, None]

    return np.array(left) * (1 - across) + np.array(right) * across


def washed(sky, light=MORNING):
    """One multiply over the whole sky that passes softly from corner to corner."""
    top, foot = (between(*ends, sky.shape[1]) for ends in light['sky'])
    down = np.linspace(0, 1, len(sky))[:, None, None]
    out = sky * (top * (1 - down) + foot * down)
    shore = out[-WOODS:]
    wooded = shore @ LIGHT < WOODED
    shore[wooded] = mix(shore[wooded], HAZE, HAZED)

    return out


def deepened(lake, light=MORNING):
    """The painted water going from pale to jade. The painting ends before the lake does: its last rows go
    on from there upside down, which level strokes do not show."""
    whole = np.concatenate([lake, lake[::-1][:TALL - HORIZON - len(lake)]])
    own = whole.mean(axis=1)
    own[:MIRRORED] = own[MIRRORED:MIRRORED + 6].mean(axis=0)

    for row, tone in enumerate(own):
        whole[row] *= between(toned(row, 0, light), toned(row, 1, light), whole.shape[1]) / tone

    return whole
