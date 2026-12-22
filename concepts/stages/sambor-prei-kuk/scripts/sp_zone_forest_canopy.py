"""The Dry Forest's canopy, laid for its own road by hand: crowns of every width and depth, deep over the caves
and thin where a shaft comes down, over the dead tree and round the lookout's lamp; the boughs, two of
which the landing's rope and the lookout's come up to, each going from one crown into the next; and a bare branch or a hanging twig in the gaps.

    backdrops/sambor-prei-kuk/fo-canopy.png   its x is the zone's offset + 300, from the road before it on

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_forest_canopy.py
"""
import numpy as np

from sp_zone_forest_boughs import knot, limb, twig
from sp_zone_forest_ink import canvas, chances, saved
from sp_zone_forest_leaves import crown, hanging

LEFT = 300
WIDTH = 1780
HEIGHT = 84

# (its middle by the zone's offset, half its width, its depth[, how much brighter]), the furthest back first
CROWNS = [
    (-268, 66, 40), (-190, 30, 58), (-132, 38, 20), (-58, 58, 44), (10, 26, 60), (46, 42, 34),
    (108, 30, 54), (150, 44, 26, 0.6), (214, 30, 40), (246, 38, 62), (312, 40, 24, 0.6), (372, 36, 52),
    (424, 26, 24), (498, 22, 10), (566, 26, 22), (612, 34, 44), (676, 40, 20, 0.8), (764, 62, 54),
    (806, 26, 38), (860, 28, 18, 0.6), (930, 54, 58), (990, 24, 32), (1024, 28, 56), (1080, 44, 24, 0.6),
    (1146, 34, 50), (1192, 26, 22), (1262, 36, 14), (1340, 30, 20), (1420, 40, 12),
]
# each bough's knees as (offset, row, half its thickness); the decks' ropes come up to the second and the fifth
BOUGHS = [
    [(132, 41, 3.4), (146, 30, 2.6), (152, 14, 2.0)],
    [(90, 22, 6.0), (116, 32, 5.6), (131, 43, 6.2), (163, 42, 3.8), (177, 47, 4.6), (212, 44, 3.2), (252, 39, 2.4)],
    [(248, 50, 2.6), (281, 43, 3.4), (301, 46, 4.8), (324, 41, 4.0), (345, 43, 6.0), (360, 34, 5.0), (386, 24, 5.6)],
    [(325, 41, 2.8), (316, 28, 2.2), (322, 12, 1.8)],
    [(1016, 28, 6.0), (1036, 42, 5.8), (1068, 43, 4.0), (1082, 48, 5.0), (1110, 42, 3.4), (1150, 36, 2.6)],
    [(1082, 45, 3.0), (1096, 32, 2.4), (1099, 14, 1.8)],
    [(596, 20, 4.2), (622, 27, 3.8), (634, 24, 4.2), (676, 27, 2.8), (700, 21, 3.0), (748, 23, 2.0)],
]
# where a limb broke off, and the side twigs: from the bough to their end
KNOTS = [(129, 43), (178, 47), (344, 42), (300, 46), (1081, 47), (634, 24)]
TWIGS = [
    ((206, 45), (218, 62)), ((284, 44), (274, 60)), ((172, 45), (164, 58)),
    ((1112, 44), (1124, 58)), ((640, 26), (632, 40)), ((700, 24), (712, 34)),
]
# thin twigs hanging in the gaps: (offset, how long, how far it leans a row)
HANGING = [(-112, 46, 0.1), (76, 58, -0.1), (432, 40, 0.1), (552, 52, 0.12), (842, 44, -0.1), (1212, 38, 0.1), (1300, 30, 0)]


def canopy():
    array = canvas(WIDTH, HEIGHT)
    for number, (x, length, lean) in enumerate(HANGING):
        hanging(array, (x + LEFT, 0), length, chances(900 + number), lean=lean)

    for number, points in enumerate(BOUGHS):
        limb(array, [(x + LEFT, y, half) for x, y, half in points], number)

    for x, y in KNOTS:
        knot(array, x + LEFT, y)

    for number, ((x0, y0), (x1, y1)) in enumerate(TWIGS):
        twig(array, (x0 + LEFT, y0), (x1 + LEFT, y1), chances(700 + number))

    for number, (at, half, depth, *bright) in enumerate(CROWNS):
        crown(array, (at + LEFT, half, depth), number * 1.7, chances(300 + number), bright=(bright or [0])[0])

    return array


if __name__ == '__main__':
    out = canopy()
    saved(out, 'fo-canopy.png')
    print(len(np.unique(out[out[..., 3] > 0][:, :3], axis=0)), 'colours')
