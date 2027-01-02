"""Zone 1, the Lychee Trail. `python zone-1-trail.py <scratch folder> [scene [number]]`"""
import sys

from pk_lay import Zone, run

FLOORS = [
    # from the gate up to the lychee terrace
    (0, 160), (112, 152), (144, 144),
    # down the steps and the dip before the hanging rock
    (224, 160), (256, 176), (272, 192),
    # out of the camp and up to the bridge's bank
    (544, 176), (560, 160), (592, 136),
    # a ledge for each foot of the root bridge, and the gully between them: a root never ends in the air
    (656, 152), (704, 192), (784, 176), (816, 160), (832, 152), (896, 136),
    # the sunken way under the old rock
    (1024, 184), (1184, 168), (1200, 152),
    # the dip under the fallen trunk
    (1328, 184), (1376, 152), (1440, 168),
    # the pickers' yard, and up to the last terrace
    (1600, 152), (1632, 136), (1712, 144), (1776, 152),
]
BLOCKS = [(1056, 1136, 96, 136), (1136, 1168, 104, 128)]
BACKS = [(1072, 1136, 136, 184), (1136, 1152, 128, 184)]
MIST = [
    ('mist-pale-tree', 92, 196), ('mist-lychee', 210, 186), ('mist-pale-tree turned', 352, 200), ('mist-lychee turned', 452, 190),
    ('mist-pale-tree', 560, 190), ('mist-lychee', 640, 192), ('mist-pale-tree turned', 760, 196),
]
BEHIND = [
    ('lychee', 130, 152), ('rock', 270, 193), ('pale-tree', 612, 142), ('bridge', 640, 154),
    ('pale-tree turned', 890, 142), ('bamboo', 1180, 169), ('boulder', 916, 142), ('pale-tree', 1250, 158), ('boulder turned', 1222, 156),
    ('trunk', 1281, 155), ('bamboo turned', 1374, 156), ('platform', 1444, 170), ('lychee turned', 1560, 160),
]
ON_TOP = [
    ('fern', 120, 154), ('basket', 196, 146), ('fern-small', 250, 177), ('mushrooms', 1352, 185), ('fern-low', 290, 193),
    ('fern-small turned', 530, 193), ('marker', 1680, 138), ('fern', 724, 194), ('mushrooms', 716, 193), ('creeper', 692, 189), ('basket', 1562, 170),
    ('basket-empty', 1462, 170), ('jar', 1532, 170), ('fern', 1700, 146), ('fern-small', 1300, 153), ('bush', 988, 138), ('bush turned', 1136, 186),
    ('macaque-eats', 362, 55), ('hornbill', 1140, 105), ('creeper-long', 1060, 166), ('creeper', 1154, 160), ('lizard', 1252, 109),
]
HERO = [(60, 160), (180, 144), (330, 168), (440, 60), (640, 136), (776, 143), (776, 192), (1090, 184), (1090, 96), (1350, 121), (1500, 120),
        (1660, 136)]

if __name__ == '__main__':
    run(Zone(
        name='Zone 1, Lychee Trail', art='trail', wide=1840, tile_set=28, colour_set='Phnom Kulen zone 1 ground',
        floors=FLOORS, blocks=BLOCKS, backs=BACKS, behind=[(0.3, MIST), (1, BEHIND)], on_top=ON_TOP, hero=HERO, far_from=20,
        hangs=('macaque-eats', 'lizard', 'hornbill', 'creeper', 'creeper-long'),
    ), sys.argv[1:])
