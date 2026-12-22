"""The great resin tree on the Dry Forest's bank, the one thing of this zone no other has: the forest's people burn a
hollow in the foot of a living tree and come back for the resin it weeps. It is one of the painted trunks of the wood
behind (sp_layers_west_mock.py) at its own size, going straight up into the leaves overhead, its hollow and its old
healed cut drawn on it.

    dress/fo-resin-tree.png   laid `'behind'`; its last 8 rows are under the walk line, so its roots' ends go into the
                              ground at their own places, its trunk's middle on its spot

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_forest_resin.py
"""
import numpy as np
from PIL import Image
from scipy import ndimage

from sp_layers_west_mock import shrunk_by_area, tree
from sp_topples_shape import folded
from sp_zone_forest_ink import GRASS, blade, chances, put, saved

SCALE, ROWS, SUNK = 0.56, 172, 8
# half the width of what is kept each side of the trunk's middle: its roots, no more
REACH = 48
BARK = ['d8c08c', 'a8895c', '7a6a4e', '5a5c4e', '3c4c50', '2a3a42']
CHAR = ['1a1614', '2c211a', '47301f', '7a5430']
RESIN = ['fff0b0', 'ffc24e', 'e08a24', 'a4541a']


def cleaned(values):
    """without the slips of bright wood behind it that were cut with it, and the red leaves at its foot"""
    red, green, blue = (values[..., i].astype(int) for i in range(3))
    solid = values[..., 3] > 0
    edge = solid & ~ndimage.binary_erosion(solid, iterations=3)
    columns = np.arange(values.shape[1])[None, :]
    middle = np.nonzero(solid[values.shape[0] // 2])[0].mean()
    lee = edge & (columns > middle) & (red + green + blue > 400)
    litter = (red - blue > 95) & (green < 0.66 * red)
    values[lee | (litter & edge)] = 0

    return values


def crisp(rgb, solid):
    """its furrows cut again, as it lost them on its way to this size, and its lee side in the wood's teal"""
    near = [ndimage.gaussian_filter(rgb[..., i] * solid, 1.3) / np.maximum(0.2, ndimage.gaussian_filter(solid.astype(float), 1.3)) for i in range(3)]
    rgb = rgb + 0.75 * (rgb - np.dstack(near))
    cool = np.clip((128 - rgb.mean(axis=2)) / 60, 0, 1)[..., None]

    return rgb * (1 - cool) + rgb * (0.82, 1.0, 1.06) * cool


def painted_trunk():
    values = cleaned(np.asarray(shrunk_by_area(tree('six'), SCALE)).copy())
    height = values.shape[0]
    trunk = np.nonzero(values[height * 2 // 3, :, 3])[0]
    middle = int(trunk.mean())

    cut = np.zeros((ROWS, REACH * 2, 4), np.uint8)
    left = values[height - ROWS:, max(0, middle - REACH):middle + REACH]
    cut[:left.shape[0], :left.shape[1]] = left

    # a living tree in its own shade: a step under the bleached wood of the dead one beside it
    rgb = crisp(cut[..., :3].astype(float), cut[..., 3] > 0) * (0.88, 0.88, 0.84)
    cut[..., :3] = np.clip(rgb, 0, 255).astype(np.uint8)

    return np.asarray(folded([Image.fromarray(cut, 'RGBA')], 20)[0]).copy()


def hollow(array, x, y):
    """burnt into it at a man's chest: its lip charred, its back wall seen in the light the resin on its floor gives
    back, the resin run down the bark"""
    for dy in range(-8, 7):
        half = round(4.8 * (1 - (dy / 8.6) ** 2) ** 0.5)
        for dx in range(-half - 1, half + 2):
            edge = half + 1 - abs(dx)
            back = CHAR[2] if (dx * 3 + dy) % 7 < 2 and dy > -4 else CHAR[1]
            inner = CHAR[0] if dx < -1 or dy < -3 else back
            put(array, x + dx, y + dy, (CHAR[3] if dx > 0 else CHAR[2]) if edge < 1 else CHAR[1] if edge < 2 else inner)

    for dx, dy, tone in ((-2, 2, 3), (0, 1, 3), (2, 2, 3), (1, 3, 3), (-1, 3, 3), (3, 0, 3)):
        put(array, x + dx, y + dy, RESIN[tone])

    for dx in range(-3, 4):
        put(array, x + dx, y + 4, RESIN[1] if abs(dx) < 2 else RESIN[2])
        put(array, x + dx, y + 5, RESIN[3])

    put(array, x - 1, y + 4, RESIN[0])
    for dx, long in ((-2, 9), (0, 16), (3, 6)):
        for i in range(long):
            put(array, x + dx + (i > long // 2), y + 6 + i, RESIN[1] if i in (0, long - 2) else RESIN[2 + (i % 3 == 0)])

        put(array, x + dx + 1, y + 6 + long, RESIN[0])


# an old hollow grown over: the rolled bark round it, lit on its left and along the lip under it, o m n; its dark,
# deepest under its brow, 0 to 3; and a last thread of resin gone hard, r
HEALED = [
    '   mnnp   ',
    '  mn00pp  ',
    ' om0000pp ',
    ' om0001pp ',
    'oom0012np ',
    'oom0012npp',
    'oom0123npp',
    ' om1223npp',
    ' oomrrmnp ',
    ' ooooommp ',
    '  mooomp  ',
    '   pprp   ',
    '     r    ',
    '     r    ',
]


def healed(array, x, y):
    inks = {'o': BARK[0], 'm': BARK[1], 'n': BARK[2], 'p': BARK[4], 'r': RESIN[3]} | {str(i): ink for i, ink in enumerate(CHAR)}
    for dy, row in enumerate(HEALED):
        for dx, ink in enumerate(row):
            if ink != ' ':
                put(array, x - 5 + dx, y - 6 + dy, inks[ink])


def rooted(array):
    chance = chances(12)
    foot = ROWS - SUNK
    for x in (17, 21, 23, 68, 72, 73, 79):
        blade(array, x, foot, chance.randint(4, 9), chance)


def resin_tree():
    array = painted_trunk()
    hollow(array, REACH - 2, ROWS - 40)
    healed(array, REACH + 2, 71)
    rooted(array)

    return array


if __name__ == '__main__':
    saved(resin_tree(), 'dress/fo-resin-tree.png')
