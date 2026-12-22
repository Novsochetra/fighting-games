"""The great tree of the landing's road lets the storm's sky through: three holes between its clumps of leaves, no two of
one size, small ones by them, leaves left hanging into each. None is near the grove's middle, where one scene ends and the
next begins."""
import numpy as np
from PIL import Image

from pd_fx_tools import wavy

# middle (column, row) and half its width and height; on the right none lower than the ridge of the house behind it
HOLES = [((112, 38), (19, 11)), ((200, 15), (8, 12)), ((262, 48), (8, 10)), ((93, 63), (7, 5)), ((130, 49), (6, 4)),
         ((250, 32), (6, 5))]
# how light a leaf is that stays: any in the light in the middle of a hole, toward its edge those in the shade too
LIGHT, DEEP = 66, 36
RIM = np.array((50, 74, 78))


def sky_holes(picture):
    pixels = np.array(picture)
    rows, columns = np.mgrid[0:pixels.shape[0], 0:pixels.shape[1]]
    away = np.min([((columns - x) / wide) ** 2 + ((rows - y) / tall) ** 2 for (x, y), (wide, tall) in HOLES], 0)
    away = away + wavy(pixels.shape[:2], 1.8, 1.1, 77) * 0.34
    light = pixels[..., :3].max(-1)
    hole = (away < 1) & (light < np.interp(away, (0.25, 0.8), (LIGHT, DEEP))) & (pixels[..., 3] > 0)

    beside = sum(np.roll(hole, step, axis).astype(int) for axis in (0, 1) for step in (-1, 1))
    hole = (hole & (beside > 1)) | ((beside > 3) & (light < LIGHT))
    lit = np.roll(hole, 1, 0) & ~hole & (light < DEEP)
    pixels[lit, :3] = RIM
    pixels[hole] = 0

    return Image.fromarray(pixels)
