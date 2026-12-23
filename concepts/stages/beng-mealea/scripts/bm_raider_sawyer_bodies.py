"""The Sawyer's bodies without saw, head and hat, which are drawn again on each: standing, heaving, hacking
and on one knee. His arms are layers of their own, so they reach where the blade has to go."""
import numpy as np

from bm_raider_layers import BESIDE, moved
from bm_raider_sawyer_parts import SKIN, STAGE, pose
from bm_raider_sawyer_shine import highlit

BOTH = (*SKIN, 'skin_dark', 'line')
# where the light lies on the arm painted on his chest as he stands ready
SHINE = (-6, 41), (-2, 35)
# his kneeling chest, which the painter hid behind an arm and the blade
CHEST = '''
....RRRrr.......
...RRRrrrkhhh...
..RRRrrrrkhhhh..
.RRrrrrrrkhhhhh.
.Rrrrrrrdkhhhhh.
Rrrrrrrrdkhhhhh.
rrrrrrrddkhhhha.
rrrrrrrddkhhhha.
rrrrrrdddkhhhaa.
rrrrrrdddkhhhaa.
rrrrrddddkhhaaa.
drrrdddddkhaaaa.
kkkkkkkkkkkkkkkk
naannnaannnaannk
kkkkkkkkkkkkkkkk
bbkkhhhhaahhhhhh
bbkkhhhhaahhhhhh
'''
CHEST_KEY = dict(R='skin_shade', r='rust', d='skin_dark', n='skin_dark', k='line', h='hide', a='hide_shade', b='breech')


def fleshed(layer):
    """Bare skin and the creases inside it, without the shirt's threads a cut arm brings along."""
    skin = np.isin(layer, [STAGE.inks.at[name] for name in SKIN])
    beside = sum((moved(np.where(skin, 1, 0), along, up) == 1).astype(int) for along, up in BESIDE)

    return STAGE.cut(layer, skin | (beside >= 3), BOTH)


def standing():
    """His ready stance: `(legs, chest, near fist, far fist)`."""
    layer = pose('stance')
    gone = [
        STAGE.area((18, 26), (18, 35), (20, 45), (45, 45), (45, 26)), STAGE.box(10, 28, 12, 31),
        STAGE.box(-3, 47, 12, 60), STAGE.box(-6, 48, -3, 60), STAGE.box(-20, 35, -10, 60), STAGE.box(-12, 45, -7, 60),
    ]
    layer = STAGE.without(layer, *gone)
    near, far = STAGE.box(4, 24, 10, 31), STAGE.box(12, 28, 17, 34)
    chest = STAGE.without(STAGE.cut(layer, STAGE.box(-12, 25, 20, 60)), far)

    return (
        STAGE.cut(layer, STAGE.box(-20, -2, 20, 28)), highlit(chest, *SHINE), STAGE.cut(layer, near, SKIN), STAGE.cut(layer, far, SKIN),
    )


def heaving():
    """His legs as he stands wide on them, down from the belt."""
    return STAGE.cut(pose('raised'), STAGE.box(-24, -2, 24, 27))


def hacking():
    """Bent into the blow: `(body, hands)`."""
    layer = STAGE.without(
        pose('hacked'), STAGE.area((21, 11), (23, 15), (45, 10), (45, -3), (30, -3)), STAGE.box(20, -3, 45, 12),
        STAGE.area((11, 35), (13, 33), (18, 33), (24, 40), (24, 50), (12, 50), (9, 44), (7, 47), (7, 42)),
    )

    return layer, STAGE.cut(layer, STAGE.box(12, 13, 23, 20), SKIN)


def kneeling():
    """On one knee in two: `(legs, chest)`, his arms apart."""
    layer = pose('pulled')
    legs = STAGE.without(STAGE.cut(layer, STAGE.box(-24, -2, 24, 21)), STAGE.box(-3, 20, 24, 22), STAGE.box(-9, 20, -4, 22))

    return legs, STAGE.painted(CHEST, -10, 36, CHEST_KEY)


def upright():
    """The same chest over his legs as he stands wide."""
    return STAGE.painted(CHEST, -9, 41, CHEST_KEY)
