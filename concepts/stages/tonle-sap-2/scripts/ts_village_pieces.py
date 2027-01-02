"""The Stilt Village's pieces, cut from their paintings and put through Pixelize on one sheet, so they share one set of colours.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python ts_village_pieces.py
"""
import numpy as np
from PIL import Image

from ts_art import MISSION
from ts_cut import cut, more_light_in
from ts_one_sheet import pixelized

OUT = MISSION / 'art/village'
# with more, pixels of almost the same tone stand alone and the wood looks sandy
COLOURS = 36
PLANT_COLOURS = 16
NEAR = {'multiply': (1, 1, 0.98), 'saturation': 0.86}
PLANTS = {'multiply': (0.86, 0.94, 0.82), 'saturation': 0.86}
GREEN = ('hyacinth', 'lotus')
# cracks between the boards of its back wall, painted see-through: on the lake they shine like holes
WALL = (190, 440, 1370, 690)
CRACK, ASIDE = 30, 34
CUTS = {
    # name: painting, box in it, painted pixels in a game pixel
    'house': ('house', (24, 12, 1512, 1008), 5.6),
    'pier': ('piers-flat', (20, 248, 740, 520), 5.6),
    'pier-broken': ('piers-flat', (796, 260, 1104, 520), 5.6),
    'boat': ('piers-flat', (20, 708, 660, 864), 5.6),
    'boat-red': ('piers', (16, 720, 648, 868), 5.6),
    'rack': ('piers-flat', (716, 592, 1120, 872), 5.6),
    'lookout': ('piers-flat', (1172, 176, 1512, 872), 5.6),
    'smoke-house': ('smoke-house', (8, 120, 1520, 864), 5),
    'boat-covered': ('boats', (68, 52, 1460, 388), 6.5),
    'raft': ('boats', (368, 460, 1352, 644), 6),
    'post': ('boats', (84, 468, 328, 984), 5.6),
    'bridge': ('boats', (432, 692, 1368, 988), 5.6),
    # the painted pool under its roots stays out: the zone has its own water
    'tree': ('tree', (88, 36, 1480, 926), 5.6),
    'egret': ('things', (92, 12, 296, 272), 8.5),
    'egret-drinks': ('things', (360, 96, 588, 272), 8.5),
    'cormorant': ('things', (668, 16, 1004, 292), 9),
    'duck': ('things', (1060, 132, 1240, 268), 9.5),
    'duck-brown': ('things', (1288, 140, 1472, 268), 9.5),
    'dog': ('things', (64, 372, 364, 476), 7.2),
    'hen': ('things', (424, 308, 592, 488), 8.5),
    'trap': ('things', (668, 344, 916, 488), 8),
    'trap-round': ('things', (960, 344, 1216, 484), 8),
    'net': ('things', (12, 572, 468, 760), 8),
    'jar': ('things', (476, 544, 684, 760), 8),
    'jar-small': ('things', (704, 600, 852, 760), 8),
    'basket': ('things', (940, 608, 1168, 760), 9),
    'lantern': ('things', (1288, 508, 1480, 764), 7),
    'reeds': ('things', (24, 776, 308, 1008), 6),
    'reeds-low': ('things', (360, 856, 596, 1000), 6),
    'hyacinth': ('things', (652, 860, 1020, 988), 6.5),
    'lotus': ('things', (1084, 808, 1512, 1008), 6.5),
}

# the door the road starts at, painted more orange than the village
GATE, GATE_LIGHT, GATE_COLOURS = ('gatehouse', (228, 52, 1304, 932), 9), {'multiply': (0.97, 0.99, 0.98), 'saturation': 0.74}, 26
# its boards were painted green in the shade, which shows once there is light on them
ROOM, WARMER = (176, 412, 1352, 686), (1.16, 0.97, 0.86)


def closed(picture):
    """each crack in the smoke house's wall gets the painted boards beside it"""
    left, top, right, foot = WALL
    pixels = np.asarray(picture).copy()
    for y in range(top, foot):
        clear = pixels[y, left:right, 3] == 0
        edges = np.flatnonzero(np.diff(np.concatenate([[0], clear, [0]])))
        for start, end in zip(edges[::2] + left, edges[1::2] + left):
            if end - start <= CRACK:
                pixels[y, start:end] = pixels[y, start - ASIDE : end - ASIDE]

    return more_light_in(Image.fromarray(pixels), ROOM, WARMER)


def part(name, grade=NEAR):
    return cut('village', *CUTS[name], grade, closed if name == 'smoke-house' else None)


if __name__ == '__main__':
    near = {name: part(name) for name in CUTS if name not in GREEN}
    plants = {name: part(name, PLANTS) for name in GREEN}
    made = {
        **dict(zip(near, pixelized('village-pieces', list(near.values()), COLOURS))),
        # its own sheet: it came later, and the other pieces keep their colours
        'gatehouse': pixelized('village-gate', [cut('village', *GATE, GATE_LIGHT)], GATE_COLOURS)[0],
        **dict(zip(plants, pixelized('village-plants', list(plants.values()), PLANT_COLOURS))),
    }
    OUT.mkdir(parents=True, exist_ok=True)
    for name, picture in made.items():
        picture.save(OUT / f'{name}.png', optimize=True)
        print(name, picture.size)
