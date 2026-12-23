"""The colours of Beng Mealea's three raiders: sixteen each, and what each stands for in the pictures.

The painter shades a krama from white over pink to red and bamboo from cream to brown, so the nearest
of sixteen colours would put skin in the cloth and straw on the skin. Every ink therefore names what
it takes from the picture, and a pixel goes to the ink that names the colour nearest it.
"""
import numpy as np

OUTLINE = (10, 8, 12)
# an ink darker than this draws the creases
DARK = 50
CLEAR = -1

VAULTER = dict(
    line=(OUTLINE, [(5, 1, 5), (20, 6, 22), (31, 10, 24)]),
    skin_dark=((92, 40, 34), [(91, 41, 33), (72, 26, 28)]),
    skin_shade=((160, 82, 54), [(155, 47, 39), (178, 66, 44)]),
    skin_mid=((212, 98, 58), [(207, 92, 52), (225, 103, 74)]),
    skin=((250, 164, 98), [(251, 158, 88), (252, 168, 97), (232, 140, 84)]),
    red=((214, 58, 48), [(210, 52, 54), (218, 55, 70), (226, 84, 72)]),
    white=((252, 238, 212), [(252, 240, 214), (252, 252, 252), (240, 186, 160)]),
    straw=((252, 212, 126), [(252, 204, 112), (251, 219, 150)]),
    cloth=((222, 162, 92), [(232, 164, 93), (220, 166, 92)]),
    cloth_shade=((160, 96, 52), [(159, 93, 50), (168, 109, 74), (205, 136, 56)]),
    cloth_dark=((112, 64, 42), [(116, 70, 44)]),
    wrap_shade=((176, 142, 106), [(180, 138, 98), (182, 156, 138)]),
    blue_dark=((34, 38, 70), [(40, 40, 84), (30, 30, 62)]),
    blue=((56, 74, 130), [(52, 70, 124), (72, 81, 140), (57, 67, 121)]),
    blue_light=((92, 120, 172), [(80, 105, 161), (101, 132, 184), (106, 136, 200)]),
    sheen=((50, 50, 66), [(70, 48, 80), (86, 76, 106), (58, 46, 64)]),
    # in no picture of him: the light his pole leaves in the air
    steel=((176, 184, 190), []),
)

SAWYER = dict(
    line=(OUTLINE, [(6, 1, 7), (11, 3, 20), (22, 7, 24)]),
    skin_dark=((92, 42, 34), [(95, 41, 34), (89, 43, 38)]),
    skin_shade=((168, 74, 46), [(168, 80, 48), (190, 84, 52)]),
    skin_mid=((222, 118, 70), [(218, 109, 72), (222, 124, 76)]),
    skin=((250, 170, 106), [(250, 166, 104), (239, 155, 92)]),
    light=((254, 224, 138), [(253, 215, 154), (250, 214, 118)]),
    straw=((220, 176, 78), [(238, 190, 98), (214, 166, 84), (190, 146, 70)]),
    red=((210, 48, 40), [(208, 48, 42), (226, 80, 70)]),
    white=((244, 234, 222), [(230, 220, 220), (250, 240, 236), (244, 200, 180)]),
    rust=((154, 46, 32), [(155, 45, 33)]),
    hide=((160, 98, 52), [(159, 86, 49), (168, 98, 52), (168, 104, 75), (211, 133, 60)]),
    hide_shade=((116, 66, 42), [(120, 68, 44)]),
    breech=((36, 31, 36), [(38, 15, 29), (34, 13, 27)]),
    breech_light=((80, 68, 66), [(70, 50, 57), (74, 55, 76)]),
    steel=((176, 184, 190), [(185, 175, 196), (169, 155, 168), (197, 184, 203)]),
    steel_shade=((102, 114, 126), [(118, 107, 135), (93, 81, 101), (133, 116, 148)]),
)

THORNMAN = dict(
    line=(OUTLINE, [(5, 2, 6), (7, 3, 19), (21, 6, 14)]),
    brown=((90, 44, 34), [(89, 39, 34), (92, 65, 58)]),
    skin=((214, 100, 62), [(214, 98, 64), (222, 106, 79)]),
    skin_light=((236, 164, 104), [(234, 178, 139), (226, 160, 95)]),
    tan=((212, 146, 62), [(212, 146, 57)]),
    tan_shade=((156, 98, 44), [(154, 96, 43)]),
    cream=((252, 230, 178), [(249, 221, 163), (252, 241, 205)]),
    cream_shade=((170, 112, 82), [(163, 105, 82), (180, 126, 96)]),
    red=((218, 50, 44), [(216, 50, 45)]),
    red_shade=((146, 36, 36), [(153, 37, 39)]),
    breech=((56, 42, 46), [(38, 22, 22), (52, 32, 40), (42, 26, 37)]),
    breech_light=((88, 68, 62), [(74, 56, 56), (107, 73, 67)]),
    cane=((236, 204, 104), [(244, 208, 104)]),
    cane_mid=((160, 138, 54), [(172, 138, 53), (183, 140, 84)]),
    cane_shade=((100, 86, 38), [(98, 82, 37), (104, 87, 36)]),
    cane_dark=((54, 52, 26), [(56, 54, 24), (72, 70, 26), (40, 39, 20)]),
    # in no picture of him: the light his shove leaves in the air
    steel=((176, 184, 190), []),
)


class Inks:
    """A table as arrays: `colours` are the inks, `sources` the picture's, `owner` whose each is, and
    `at` an ink's place by its name. `loud` inks count for more than their share of a cell: a check
    finer than a pixel would come out all white."""

    def __init__(self, table, loud):
        self.at = {name: place for place, name in enumerate(table)}
        self.colours = np.array([colour for colour, _ in table.values()], float)
        self.sources = np.array([source for _, sources in table.values() for source in sources], float)
        self.owner = np.array([ink for ink, (_, sources) in enumerate(table.values()) for _ in sources])
        self.dark = self.colours @ (0.299, 0.587, 0.114) < DARK
        self.loud = np.array([loud.get(name, 1.0) for name in table])

    def of(self, rgb):
        """Which ink each colour is drawn with, by what an eye sees as near."""
        weights = np.array([0.55, 0.77, 0.42])
        out = np.empty(rgb.shape[:-1], int)
        for row in range(len(rgb)):
            away = (rgb[row, :, None].astype(float) - self.sources[None]) * weights
            out[row] = self.owner[(away**2).sum(-1).argmin(-1)]

        return out


INKS = dict(
    vaulter=Inks(VAULTER, dict(red=1.2, white=1.2, skin_mid=1.6, skin_shade=1.3)),
    sawyer=Inks(SAWYER, dict(red=1.2, white=1.3, skin_mid=1.4, skin_shade=1.3)),
    thornman=Inks(THORNMAN, dict(skin=1.3, cream_shade=1.4, tan_shade=1.2)),
)
