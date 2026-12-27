"""The oil lamp under the landing: that of `wall-things` on the wet stone of `gal-landing-parts`, in three frames, the tip of its
flame a pixel aside in two of them."""
import numpy as np

from pk_hall_painted_west_light import wetted
from pk_hall_painted_west_stones import laid, painted
from pk_wall_painted_cut import keyed, lay_on
from pk_wall_painted_tones import toned

SCREEN = (128, 216)
LAMP, LAMP_AT = (175, 167, 191, 184), (66, 171)
# the bowl begins on this row of it and what it stands on on the other; the rows of the flame's tip
BOWL, FOOT, TIP = 6, 11, slice(0, 3)
# dark to light, and the light each next tone begins at
FLAMES = ((196, 84, 24), (230, 126, 32), (244, 164, 48), (250, 194, 80), (252, 220, 132)), (120, 158, 190, 222)
BOWLS = ((36, 20, 16), (66, 35, 24), (100, 56, 34), (156, 88, 44)), (30, 58, 92)
FEET = ((43, 28, 22), (72, 47, 32), (104, 72, 46), (150, 108, 66)), (45, 78, 120)
STONE = ((('p', 248, 119, 'umber', 2), 30, 63, 187),)
WET = ((193, 0.7), (196, 0.55))


def lamps():
    stone = painted(wetted(laid(SCREEN, STONE), WET))
    raw = keyed('wall-things', LAMP)
    lamp = np.concatenate([toned(raw[:BOWL], *FLAMES), toned(raw[BOWL:FOOT], *BOWLS), toned(raw[FOOT:], *FEET)])

    out = []
    for aside in (0, -1, 1):
        one, flame = stone.copy(), lamp.copy()
        flame[TIP] = np.roll(lamp[TIP], aside, 1)
        lay_on(one, flame, *LAMP_AT)
        out.append(one)

    return out
