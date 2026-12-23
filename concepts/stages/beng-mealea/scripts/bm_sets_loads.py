"""What the raiders' dugouts carry: carved stones roped down, or a net in a heap by its basket."""
import numpy as np

from bm_kit_matter import noise
from bm_props_breaks_camp import woven
from bm_props_matter import blank, lay, put
from bm_props_parts import knot, mossed, petals, roped
from bm_props_shapes import stone


def carved_load():
    """A lintel's end and a smaller block leaned on it, moss still on them."""
    out = blank(34, 13)
    put(out, stone(20, 12, 5, base=0.56), 'stone', 0, 1)
    lay(out, petals(16, 5), 2, 7)
    put(out, stone(13, 8, 8, base=0.5), 'odd_stone', 20, 5)
    mossed(out, 5, 0.36, 2)
    for x in (6, 15):
        roped(out, x, 1, 13)

    roped(out, 26, 5, 13)

    return knot(out, 14, 5) and out


def net_heap(wide, tall, seed=3):
    """A net thrown down wet: its folds go round, its meshes cross them, corks along its edge."""
    y, x = np.mgrid[0:tall, 0:wide]
    top = tall - 1 - (tall - 1) * np.sqrt(np.clip(1 - ((x - wide / 2 + 0.5) / (wide / 2)) ** 2, 0, 1))
    top += noise((wide + 4, 4), (5, 2), seed)[0, :wide] * 1.2
    light = 0.62 - (x / wide - 0.4) * 0.5 - (y / tall) * 0.24
    light = np.where((x + y) % 3 == 0, light + 0.2, np.where((x - y) % 3 == 0, light - 0.18, light))
    out = put(blank(wide, tall), np.where(y >= top, np.clip(light, 0.14, 0.95), np.nan), 'rope')
    for at in range(3, wide - 2, 5):
        row = min(tall - 1, round(top[0, at]) + 1)
        out.light[row:row + 2, at:at + 2], out.ink[row:row + 2, at:at + 2] = 0.8, 'lotus'

    return out


def net_load():
    out = blank(28, 12)
    lay(out, net_heap(17, 9), 11, 3)

    return lay(out, woven(14, 11, 3), 0, 1)
