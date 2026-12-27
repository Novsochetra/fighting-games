"""The old stonework west of the bridge, of whole painted stones with sandstone slabs on all that is walked on: the three steps
under the termite mound (`road/painted-steps`), what is left of the old bank with its overhanging slab (`road/painted-old-bank`),
and the bank that the bridge stands on (`road/painted-cliff`).

    ~/flux3-env/bin/python pk_road_painted_west.py
"""
from pk_road_painted_masonry import built
from pk_wall_painted_save import save

WALLS = {
    'painted-steps': ((302, 160, 404, 216), (
        ('25', 'brown', 303, 187), ('67', 'umber', 303, 208), ('46', 'wine', 321, 179), ('34', 'rust', 327, 193),
        ('66', 'umber', 337, 171), ('b50', 'wine', 376, 171, -2, -3), ('b76', 'brown', 358, 193, -2), ('75', 'umber', 359, 209, -8),
    ), (('-7', 303, 176, -1), ('2', 320, 168, -12), ('3', 336, 160), ('-1', 369, 160, 1)),
        ((305, 180, 398, 216), (322, 172, 398, 216), (338, 164, 398, 216))),
    'painted-old-bank': ((412, 128, 482, 196), (
        ('w15', 'umber', 416, 139), ('p17', 'sand', 431, 139), ('l50', 'brown', 451, 139), ('w1', 'umber', 466, 139, -2),
        ('w7', 'wine', 417, 152, 3), ('w8', 'brown', 416, 165), ('w9', 'rust', 441, 165), ('w10', 'umber', 413, 183),
    ), (('0', 415, 128, 1), ('6', 447, 128)), ((417, 131, 446, 151), (446, 131, 478, 143), (418, 150, 446, 192))),
    'painted-cliff': ((543, 120, 612, 216), (
        ('61', 'umber', 550, 206), ('67', 'rust', 541, 208), ('45', 'wine', 544, 195), ('50', 'brown', 561, 183, -8),
        ('s59', 'rust', 561, 165), ('s77', 'umber', 590, 165), ('52', 'umber', 593, 131), ('65', 'wine', 594, 147),
    ), (('-7', 543, 184), ('4', 560, 152, -7)), ((545, 188, 608, 216), (562, 156, 608, 216), (593, 128, 608, 216))),
}

if __name__ == '__main__':
    for name, wall in WALLS.items():
        save(name, built(wall), 60, 'road')
