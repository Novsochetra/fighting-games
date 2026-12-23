"""The window by the last pier of the Gallery Roofs: nothing is left in it but a spray of leaves."""
import numpy as np

from bm_kit_matter import ramp
from bm_scene_roofs_courses import COLD, SUNLIT

CLEAR_LEAF = ramp('#3f7270', '#6d936f', '#b9aa5c', '#f7d47a')


def lit_window(rgb, solid, left=20, top=8, wide=24, tall=36):
    """A window of this wall with nothing left in it: its left jamb lit along its edge, the evening on the
    stones of the right one, a sill, and past it leaves, each a leaf."""
    y, x = np.mgrid[0:tall, 0:wide]
    area = rgb[top:top + tall, left:left + wide]
    frame = np.where(x == 0, 5, np.where(x < 5, 1 + (x == 1) * 2, np.where(x >= wide - 6, 3, 2)))
    area[:] = COLD[np.where((y % 12 == 11) & (x > 0), 0, frame)]
    area[(x == 4) | (y == 4)] = COLD[0]

    lit = (x >= wide - 6) & (x < wide - 1) & (y > 8 + (wide - x) * 0.7) & (y % 12 != 11)
    area[lit] = SUNLIT[np.where(x < wide - 4, 2, 1)][lit]
    area[(x == wide - 6) & (y > 12)] = SUNLIT[3]

    seen = (x > 4) & (x < wide - 6) & (y > 4) & (y < tall - 4)
    solid[top:top + tall, left:left + wide][seen] = False

    area[(y >= tall - 4)] = COLD[3]
    area[(y == tall - 4)] = SUNLIT[3]
    area[(y == tall - 1)] = COLD[0]
    twig(rgb, solid, (left + 5, top + 6))


# [across, down, turned over]: each leaf of the spray, on its stalk
SPRAY = ((1, 1, 0), (4, 0, 1), (4, 4, 0), (7, 4, 1), (2, 6, 0), (6, 8, 0), (9, 8, 1), (3, 11, 0), (7, 13, 1), (5, 16, 0))
LEAF_SHAPE = ('.12.', '1233', '.013')


def twig(rgb, solid, spot):
    """A spray of leaves that leans in at the window, the sun on some of them."""
    for down in range(17):
        across = 1 + int(round(down * 0.45 - (down / 9) ** 2 * 0.6))
        rgb[spot[1] + down, spot[0] + across] = CLEAR_LEAF[0]
        solid[spot[1] + down, spot[0] + across] = True

    for across, down, over in SPRAY:
        for row, line in enumerate(LEAF_SHAPE):
            for column, tone in enumerate(line[::-1] if over else line):
                if tone != '.' and spot[0] + across + column < spot[0] + 13:
                    rgb[spot[1] + down + row, spot[0] + across + column] = CLEAR_LEAF[int(tone)]
                    solid[spot[1] + down + row, spot[0] + across + column] = True
