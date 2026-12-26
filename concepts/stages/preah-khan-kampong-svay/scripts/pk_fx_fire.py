"""The fire a broken fire pot leaves on this road (assets/sprites/fx, a pixel to a world pixel): `pkFlame`, one tongue at a
time out of the painting `pk-fx-flame`, four tall ones and then four low ones, and `pkEmber`, the glow under a tongue, whole
and burnt down. The patch is laid of them in the game (src/render/fx/patch-fire.js), so none hangs past a ledge.

    ~/flux3-env/bin/python concepts/stages/preah-khan-kampong-svay/scripts/pk_fx_fire.py
"""
import numpy as np
from PIL import Image

from pk_strip import strip
from pk_fx_lib import inks, light_of, painted, picture

FLAME = inks('d83400', 'f3900e', 'f8e4ab')
# each tongue in the painting, and the spark that leaves the last tall one with it
TALL = [(7, 21, 20, 38), (30, 21, 43, 38), (52, 21, 65, 38), (75, 21, 88, 38)]
LOW = [(7, 3, 20, 16), (31, 3, 44, 16), (52, 3, 65, 16), (75, 3, 88, 16)]
CELL = (15, 18)
EMBER = """
.rroOOyOOorr.
r.oorOOoror.r
..r.o.r.o.r..
"""
BURNT = """
...r.oor.r...
..r.r..r.r.r.
.....r...r...
"""
COALS = inks('8c2a10', 'd8540f', 'f3900e', 'fbd27a')


def tongue(box):
    """The painted tongue on its three inks, set down in the middle of a cell."""
    light = light_of(painted('pk-fx-flame', box))
    shown = np.array(Image.fromarray((light > 0.17).astype(np.uint8)))
    cell = Image.new('RGBA', CELL)
    flame = picture(FLAME[np.digitize(light, [0.45, 0.78])], shown * 255)
    columns = np.nonzero(shown.any(0))[0]
    middle = (columns[0] + columns[-1] + 1) // 2
    cell.paste(flame, (CELL[0] // 2 - middle, CELL[1] - flame.height))

    return cell


def coals(rows):
    marks = np.array([['.roOy'.index(mark) for mark in row] for row in rows.split()])

    return picture(COALS[np.maximum(marks - 1, 0)], (marks > 0) * 255)


if __name__ == '__main__':
    strip('pkFlame', [tongue(box) for box in TALL + LOW])
    strip('pkEmber', [coals(EMBER), coals(BURNT)])
