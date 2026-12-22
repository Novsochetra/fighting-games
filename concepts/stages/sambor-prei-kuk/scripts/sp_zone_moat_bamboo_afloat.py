"""The moat shell's two bamboos once they are down: the last frame of topples/sp-moat-bamboo.png. Their rope
has let go, so they have drifted into a flat cross, one end of each up out of the water and the other under.

Called by sp_zone_moat_shores.py.
"""
import numpy as np

from sp_zone_moat_lib import rgb

SURFACE = 70
DRY = ['#5e5438', '#8a7442', '#b09450', '#ceb46c', '#e8d498']
WET = ['#2a3a3c', '#46503c', '#6a6844', '#8c8450', '#a89c60']
HOLLOW, RING = '#2c302c', '#d8c88c'
ROPE = ['#4a3c30', '#9c8258', '#dcc896']
FOAM = ['#6a9a8a', '#9ac0a8', '#cfe0c0']
# each by its top edge from end to end, how thick it is, where its joints are and which end is up,
# and where the sun lies on it
FAR = {'top': ((14, 60), (64.4, 71)), 'thick': 5, 'joints': (25, 38), 'sun': ((15, 7), (27, 5)), 'up': 14}
NEAR = {'top': ((20, 54), (71.5, 65)), 'thick': 5, 'joints': (30, 45), 'sun': ((46, 6),), 'up': 54}


def put(values, x, y, tone):
    values[y, x] = (*rgb(tone), 255)


def lay_pole(values, pole):
    (left, right), tops = pole['top']
    for x in range(left, right + 1):
        top = int(round(np.interp(x, (left, right), tops)))
        for row in range(pole['thick']):
            # the bridge is over them: the sun comes in on their top edge in three short runs only
            step = (4 if any(at <= x < at + long for at, long in pole['sun']) else 3, 3, 2, 1, 0)[row]
            step += (x in pole['joints']) - 2 * (x - 1 in pole['joints'])
            ramp = WET if top + row >= SURFACE - 2 else DRY
            put(values, x, top + row, ramp[int(np.clip(step, 0, 4))])

    end = pole['up']
    top = int(round(np.interp(end, (left, right), tops)))
    values[[top, top + pole['thick'] - 1], end] = 0
    for row in range(1, pole['thick'] - 1):
        put(values, end, top + row, HOLLOW if row == 2 else RING)


def lay_rope(values):
    """one slack turn still round both where they cross, its end adrift"""
    for x, y, tone in ((36, 67, 2), (36, 68, 2), (37, 69, 1), (39, 67, 1), (40, 68, 2), (40, 69, 2),
                       (35, 69, 2), (34, 69, 2), (33, 69, 1), (32, 68, 2), (31, 69, 1)):
        put(values, x, y, ROPE[tone])


def lay_foam(values):
    for x, y, long, tone in ((14, 69, 6, 1), (24, 69, 5, 2), (43, 69, 4, 1), (51, 69, 6, 2)):
        for across in range(long):
            put(values, x + across, y, FOAM[tone])


def bamboos_afloat(width, height):
    values = np.zeros((height, width, 4))
    lay_pole(values, FAR)
    lay_pole(values, NEAR)
    lay_rope(values)
    lay_foam(values)

    return values
