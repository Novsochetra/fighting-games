"""The Sawyer's belt and his apron as he walks: drawn once, so the chisels hang in one place in every step, and the
cloth is one piece whose hem follows the knee that leads and whose one fold travels across it."""
import numpy as np

from bm_raider_inks import CLEAR
from bm_raider_layers import stacked
from bm_raider_limbs import limb
from bm_raider_sawyer_parts import STAGE

# the rows his apron hangs from and the columns of its two upper corners
TOP, CORNERS = 25, (-5, 7)
# for each step: the hem from back to front, where the fold leaves the belt and meets the hem, the hind knee, and the cord
# under it where the painter's is lost
STEPS = dict(
    wide=dict(hem=((-6, 12), (0, 12), (5, 14), (10, 16)), fold=(-1, -2), knee=(-12.5, 13), cord=((-17, 12), (-13, 9))),
    trail=dict(hem=((-6, 12), (0, 12), (5, 14), (8, 16)), fold=(0, 1), knee=(-12, 12.5), cord=((-16, 12), (-12, 9))),
    knee=dict(hem=((-5, 14), (0, 14), (5, 16), (9, 20), (12, 23)), fold=(1, 4), knee=(-4.5, 13)),
    heel=dict(hem=((-6, 14), (0, 13), (5, 14), (9, 17)), fold=(2, 5), knee=(-8, 13)),
)
# his belt and the two chisels in it
BELT = '''
...kkkkkkkkkkkkkkkk
..kkkkkkhWkWhhhhhhk
.......kkSkSkkkkkkk
.........S.S.......
.........W.S.......
.........S.W.......
'''
KEY = dict(k='line', h='hide_shade', S='steel', W='white')


def cloth(step, drift):
    """His apron from the belt to its hem: a lit edge at the back, its front turned from the light, one fold that lies
    `drift` pixels ahead of its place."""
    table = STEPS[step]
    x, y = (np.floor(place).astype(int) for place in STAGE.spots())
    hem = table['hem']
    low = np.floor(np.interp(x, *zip(*hem)) + 0.5)
    whole = STAGE.area((CORNERS[0], TOP), (CORNERS[1], TOP), *reversed(hem)) & (y >= low)

    share = (TOP - y) / np.maximum(TOP - low, 1)
    line = lambda top, foot: np.floor(top + (foot - top) * np.clip(share, 0, 1) + 0.5)  # noqa: E731
    fold = x - line(*table['fold']) - drift
    ink = STAGE.inks.at
    back, front = x == line(CORNERS[0], hem[0][0]), x >= line(CORNERS[1], hem[-1][0] - 2)
    trim = (y == low) & (x > hem[1][0]) & (fold != 0)

    out = np.where(whole, ink['hide'], CLEAR)
    out[whole & (front | ((fold >= 0) & (fold <= 1 + (share > 0.45))))] = ink['hide_shade']
    out[whole & (fold == 0) & (share > 0.3)] = ink['skin_dark']
    out[whole & (back | trim)] = ink['skin']

    return out


def hind_thigh(step, lit):
    """From his hip down to the knee of the leg behind, light on it if it is the one on our side."""
    ink = STAGE.inks.at
    tones = ('breech_light', 'breech_light', 'breech') if lit else ('breech', 'breech', 'line')
    x, y = STEPS[step]['knee']
    leg = limb(STAGE, ((-5, 26), (-5.5, 21), (x, y)), (4, 4.6, 3.6), tones)
    fold = STAGE.stroke((-7, 19), (round(x) + 2, round(y) + 3)) | STAGE.stroke((-6, 16), (round(x) + 2, round(y)))

    return np.where(fold & (leg == ink[tones[0]]), ink[tones[2]], leg)


def girded(layer, step, lit, drift):
    """A step's legs in his apron and his belt, what the painter had of both taken off: `lit` is whether the hip on our
    side is the hind leg's, `drift` how far ahead the cloth's fold lies."""
    hip = (STAGE.spots()[0] < -4) & (STAGE.spots()[1] > 17)
    leg = stacked(STAGE.without(layer, hip), (hind_thigh(step, lit), False))
    if 'cord' in STEPS[step]:
        leg[STAGE.stroke(*STEPS[step]['cord']) & (leg != CLEAR)] = STAGE.inks.at['hide' if lit else 'hide_shade']

    return stacked(leg, cloth(step, drift), (STAGE.painted(BELT, -12, 28, KEY), False))
