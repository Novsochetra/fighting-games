"""The old kings' bridge over the dry stream (`road/painted-bridge`): the deck of `road-bridge` as it is painted, and under it every
stone of that bridge whole, laid where the way of the game needs it. The hollow's roof comes down in the game's own steps, and
through both arches, wider than they are painted, one sees the land.

    ~/flux3-env/bin/python pk_road_painted_bridge.py
"""
import numpy as np

from pk_road_painted_hollow import hollow
from pk_road_painted_masonry import laid, walled
from pk_road_painted_own import before_the_land
from pk_road_painted_stones import toned
from pk_wall_painted_cut import lay_on
from pk_wall_painted_save import save

# world columns and rows of the screen: the picture's first and past its last, and where the hollow behind it begins
LEFT, RIGHT, TOP, FOOT, HOLLOW = 592, 900, 120, 206, (608, 136)
# the course under the deck, the hollow's roof and what is over the arches, their three piers, their lintels and springers
STONES = (
    ('s1', 'wine', 592, 129, 0, -3), ('s14', 'umber', 606, 129, 0, -3), ('s15', 'rust', 636, 129, 0, -3), ('s31', 'wine', 660, 129, 0, -3),
    ('s32', 'sand', 676, 129, 1, -2), ('s34', 'umber', 704, 129, 0, -4), ('s35', 'rust', 741, 129, 0, -4),
    ('s16', 'sand', 772, 129, 0, -3), ('s48', 'brown', 806, 129, -2, -4), ('b27', 'wine', 838, 129, -5, -4), ('s33', 'umber', 872, 129, 0, -5),
    ('s36', 'sand', 656, 137, -3, -2), ('s41', 'rust', 689, 137, -1, -3), ('35', 'umber', 704, 152, -2, -1),
    ('s39', 'umber', 731, 138), ('s40', 'wine', 779, 138), ('b59', 'umber', 805, 138), ('42', 'brown', 866, 138, 1),
    ('b42', 'umber', 705, 161), ('s20', 'brown', 705, 181),
    ('s56', 'rust', 788, 157), ('s60', 'umber', 788, 175, -4), ('s67', 'brown', 788, 190, -7), ('46', 'wine', 809, 190),
    ('l46', 'rust', 872, 157), ('l48', 'umber', 872, 171, 3), ('l44', 'brown', 872, 189),
    ('b36', 'sand', 742, 138), ('b62', 'sand', 831, 138),
    ('s44', 'sand', 732, 147), ('s42', 'sand', 723, 153), ('b38', 'sand', 774, 147), ('s46', 'sand', 783, 153),
    ('s52', 'sand', 822, 147), ('s54', 'sand', 813, 153), ('b64', 'sand', 862, 147), ('s55', 'sand', 871, 153),
)
# where no sky is seen between them: under the deck, over the arches, and in each pier
CLOSED = ((592, 128, 894, 138), (704, 137, 743, 147), (777, 137, 832, 147), (866, 137, 893, 147), (704, 147, 730, 206), (788, 147, 821, 206),
          (874, 147, 893, 206))
# the deck in the painting, its tones by the light of the painted ones
DECK = (0, 121, 304, 130)
SLABS = ((40, 29, 25), (86, 59, 40), (128, 91, 57), (152, 112, 70), (172, 131, 84), (205, 164, 110), (243, 217, 160))
SLABS_AT = (28, 52, 76, 91, 106, 140, 206)


def bridge():
    on = walled(laid(np.zeros((FOOT + 20, RIGHT + 60, 4)), STONES), CLOSED)
    lay_on(on, toned(before_the_land('road-bridge', DECK), SLABS, SLABS_AT), LEFT, TOP)
    behind = np.zeros_like(on)
    lay_on(behind, hollow(), *HOLLOW)
    lay_on(behind, on, 0, 0)

    return behind[TOP:FOOT, LEFT:RIGHT]


if __name__ == '__main__':
    save('painted-bridge', bridge(), 60, 'road')
