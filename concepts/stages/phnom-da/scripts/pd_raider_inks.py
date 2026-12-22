"""The river raiders' colours: sixteen each, and the colours of their pictures each one stands for.

The painter shades a krama from white over pink to red and a gourd from cream to brown, so the
nearest of sixteen colours would put skin in the cloth and gourd on the skin. Every ink therefore
names what it takes from the picture, and a pixel goes to the ink that names the colour nearest it.
"""
import numpy as np

OUTLINE = (10, 8, 12)
# an ink darker than this draws the creases
DARK = 62

SKIN = [
    ((84, 34, 32), [(84, 30, 28), (66, 24, 22)]),
    ((128, 52, 42), [(112, 44, 36), (130, 56, 42), (124, 68, 50), (108, 60, 52)]),
    ((176, 80, 52), [(162, 72, 52), (184, 88, 60), (150, 64, 44), (172, 84, 40)]),
    ((214, 120, 74), [(204, 108, 72), (220, 134, 86), (194, 134, 98), (136, 142, 118)]),
    ((238, 168, 106), [(236, 160, 108), (236, 170, 118)]),
]

DIVER = [
    (OUTLINE, [(4, 4, 4), (18, 8, 8)]),
    *SKIN,
    # krama
    ((206, 62, 52), [(226, 92, 74), (210, 80, 58), (232, 104, 88), (190, 48, 44), (150, 34, 36)]),
    # krama, wraps, blade
    (
        (240, 234, 214),
        [(252, 252, 252), (252, 252, 212), (252, 244, 196), (244, 244, 244), (250, 214, 202), (244, 168, 156)],
    ),
    ((164, 148, 114), [(116, 108, 84), (126, 118, 92), (196, 190, 152), (168, 160, 124)]),
    # gourd and shaft
    ((234, 178, 88), [(232, 172, 88), (238, 184, 100), (240, 206, 130)]),
    ((172, 110, 54), [(190, 126, 60), (178, 114, 56), (124, 78, 36)]),
    # shorts and apron
    ((32, 34, 44), [(28, 34, 40), (22, 22, 26), (38, 40, 50)]),
    ((82, 62, 64), [(92, 68, 68), (84, 60, 60), (68, 52, 52)]),
    # blade
    ((138, 152, 164), [(160, 172, 174), (140, 148, 150), (110, 120, 130), (190, 200, 204)]),
    # pond weed
    ((48, 92, 46), [(52, 92, 48), (44, 78, 40), (24, 50, 26)]),
    ((138, 182, 78), [(102, 156, 66), (160, 204, 104), (190, 220, 140)]),
]

POLER = [
    (OUTLINE, [(4, 2, 8), (18, 6, 12), (10, 8, 20), (34, 10, 16)]),
    ((72, 30, 30), [(66, 28, 28), (86, 34, 32), (52, 18, 22)]),
    # face, hands and legs, his shirt between them
    ((124, 48, 36), [(114, 48, 38), (136, 46, 38), (104, 36, 34), (122, 64, 46)]),
    ((188, 80, 42), [(190, 78, 42), (168, 76, 50), (150, 64, 46)]),
    ((204, 114, 68), [(182, 102, 60), (208, 116, 74), (230, 126, 88)]),
    ((244, 158, 100), [(244, 152, 96), (240, 142, 92), (246, 164, 106)]),
    # straw hat, bamboo, rope
    ((252, 232, 162), [(252, 232, 166), (246, 212, 138), (254, 246, 206)]),
    ((230, 174, 92), [(224, 160, 88), (244, 174, 106), (246, 192, 118), (208, 138, 74)]),
    ((150, 100, 60), [(154, 90, 56), (148, 112, 82), (126, 82, 64), (194, 118, 68)]),
    # krama
    ((210, 64, 58), [(210, 62, 58), (224, 98, 74), (184, 52, 50)]),
    # reed cape
    ((176, 172, 102), [(158, 154, 94), (184, 174, 108)]),
    ((112, 116, 72), [(106, 106, 70), (130, 130, 86)]),
    ((66, 72, 52), [(90, 90, 64), (64, 70, 52), (60, 72, 60), (76, 76, 62)]),
    # breeches, their cuffs, the machete
    ((40, 38, 48), [(38, 36, 42), (28, 24, 30), (52, 46, 50)]),
    ((108, 90, 72), [(82, 70, 64), (66, 60, 56), (104, 80, 68), (156, 116, 86), (142, 110, 84)]),
    ((184, 190, 198), [(156, 156, 158), (212, 210, 206), (182, 188, 200)]),
]

OARSMAN = [
    (OUTLINE, [(4, 2, 10), (12, 6, 22), (22, 6, 16), (24, 14, 28), (40, 10, 20)]),
    ((92, 32, 30), [(94, 22, 20), (118, 34, 38), (78, 30, 32), (134, 40, 30)]),
    ((160, 62, 40), [(152, 52, 36), (170, 58, 38), (182, 74, 46)]),
    ((214, 104, 60), [(202, 84, 50), (212, 102, 58), (228, 120, 68)]),
    ((246, 160, 94), [(240, 140, 80), (246, 156, 90)]),
    # krama
    ((212, 62, 54), [(214, 70, 62), (232, 112, 100), (196, 52, 50)]),
    ((250, 236, 204), [(252, 248, 232), (250, 226, 180), (244, 214, 170)]),
    # wraps in shade, the hide where the light takes it
    ((204, 172, 130), [(206, 158, 114), (232, 184, 130), (180, 134, 96), (190, 176, 150)]),
    # hide apron, the log at his belt, his vest
    ((158, 94, 48), [(156, 74, 38), (172, 98, 56), (152, 108, 80)]),
    ((102, 56, 36), [(114, 50, 28), (96, 42, 32), (104, 60, 50), (130, 84, 64), (130, 60, 34)]),
    ((60, 34, 36), [(56, 20, 24), (62, 26, 34)]),
    # breeches
    ((48, 40, 52), [(38, 24, 34), (50, 32, 46), (60, 42, 50)]),
    ((86, 74, 80), [(80, 64, 68), (70, 52, 58), (94, 80, 76)]),
    # oar
    ((186, 194, 164), [(190, 196, 170), (214, 214, 190), (184, 182, 146)]),
    ((126, 140, 120), [(116, 124, 108), (128, 136, 110), (156, 164, 128), (150, 166, 132)]),
    ((82, 92, 84), [(108, 104, 92), (88, 98, 90)]),
]


class Inks:
    """The table as arrays: `colours` are the inks, `sources` the picture's, `owner` whose each is.
    `red` is the krama's own ink, the pale one after it; a check finer than a pixel comes out all
    white unless its red counts for more (`loud`)."""

    def __init__(self, table, red, loud=1.0):
        self.colours = np.array([colour for colour, _ in table], float)
        self.sources = np.array([source for _, sources in table for source in sources], float)
        self.owner = np.array([ink for ink, (_, sources) in enumerate(table) for _ in sources])
        self.dark = self.colours @ (0.299, 0.587, 0.114) < DARK
        self.loud = np.where(np.arange(len(table)) == red, loud, 1.0)
        self.red = red

    def of(self, rgb):
        """Which ink each colour is drawn with, by what an eye sees as near."""
        weights = np.array([0.55, 0.77, 0.42])
        out = np.empty(rgb.shape[:-1], int)
        for row in range(len(rgb)):
            away = (rgb[row, :, None].astype(float) - self.sources[None]) * weights
            out[row] = self.owner[(away**2).sum(-1).argmin(-1)]

        return out
