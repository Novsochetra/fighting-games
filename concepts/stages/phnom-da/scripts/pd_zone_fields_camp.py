"""What people left in the fields: a dip net on its lever, the thatch of a watch hut, a krama on a
pole, the broken rack of the cart in the breach."""
import numpy as np

from pd_dress_water_bamboo import BAMBOO
from pd_kit_fields import CLAY
from pd_zone_fields_cart import cart_side
from pd_zone_fields_cloth import krama_pole, ringed_same, tarp
from pd_zone_fields_sluice import ROPE
from pd_zone_fields_hut import watch_roof
from pd_zone_fields_tools import bezier, blank, bodied, line, picture
from pd_zone_fields_warm import lit_from_the_break
from pd_zone_fields_wicker import basket

CANE = [BAMBOO[letter] for letter in 'hhmmsd']
MESH = ((214, 210, 188), (150, 150, 134))


def cane(size, start, end, widths, bend=None):
    middle = bend or ((start[0] + end[0]) / 2, (start[1] + end[1]) / 2)

    return bodied(size, bezier(start, middle, end), widths, CANE, lambda step, _: 1.4 * (step % 17 < 1.2))


def over(under, top):
    return np.where(top[..., 3:] > 0, top, under)


def net_belly(out, left, right, sag, sway):
    """The net between its two corners: a thin mesh, thicker where it hangs in folds, seen through."""
    width = right[0] - left[0]
    for column in range(width + 1):
        share = column / width
        top = left[1] + (right[1] - left[1]) * share + np.sin(share * np.pi) * 5
        foot = left[1] + np.sin(share * np.pi) ** 0.8 * sag
        for row in range(round(top), round(foot) + 1):
            x = left[0] + column + round(sway * np.sin(share * np.pi))
            along, down = (column + row) % 4, (column - row) % 4
            if row >= round(foot) - 1 or row == round(top):
                out[row, x] = (*MESH[0], 255)
            elif along == 0 or down == 0:
                out[row, x] = (*MESH[(column // 9 + row // 13) % 2], 200)

    return out


def dip_net(sway=0):
    """A lever net, lifted: its long arm over two crossed legs, a basket of clay roped to its short end, the
    square net hanging under four bent ribs."""
    size = (132, 100)
    out = blank(*size)
    out = net_belly(out, (58, 52), (124, 50), 17, sway)
    for start, end, bend in (((91, 22), (58, 52), (66, 24)), ((91, 22), (124, 50), (116, 23)), ((91, 22), (80, 57), (80, 28)), ((91, 22), (104, 56), (103, 28))):
        out = over(out, ringed_same(cane(size, start, end, (2.4, 1.6), bend)))
    out = over(out, ringed_same(cane(size, (22, 98), (40, 34), (3.4, 2.6))))
    out = over(out, ringed_same(cane(size, (48, 98), (31, 35), (3.4, 2.6))))
    out = over(out, ringed_same(cane(size, (4, 58), (96, 8), (4.6, 2.6), (50, 40))))
    line(out, (91, 11), (91, 22), ROPE[0])
    # its weight: a basket of the dike's own clay, clods over the rim
    for x, y, reach in ((6, 66, 4), (11, 65, 5), (14, 67, 3)):
        clod = bodied(size, bezier((x - 1, y), (x, y), (x + 1, y)), (reach * 1.6, reach * 1.6), [CLAY[tone].astype(int) for tone in (4, 3, 2, 1)])
        out = over(out, clod)
    creel = basket(16, 15, waist=0.34, seed=12, pale=-0.4)
    out[67:82, 2:18] = np.where(creel[..., 3:] > 0, creel, out[67:82, 2:18])
    line(out, (8, 60), (3, 68), ROPE[1])
    line(out, (8, 60), (15, 68), ROPE[1])
    line(out, (8, 58), (8, 64), ROPE[0])
    for x in (34, 36, 38):
        line(out, (x, 38), (x + 2, 44), ROPE[x // 2 % 2])

    return picture(out)


def camp_pieces():
    return {
        **{f'fields-tarp-{beat}': tarp(beat) for beat in range(4)},
        **{f'fields-net-{i}': dip_net(sway) for i, sway in enumerate((0, 1, 2, 1))},
        **{f'fields-krama-{beat}': krama_pole(beat) for beat in range(4)},
        **lit_from_the_break(),
        'fields-roof': watch_roof(),
        'fields-rack': cart_side(),
    }
