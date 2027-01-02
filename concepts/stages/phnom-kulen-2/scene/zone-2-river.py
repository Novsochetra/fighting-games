"""Zone 2, the Carved River. `python zone-2-river.py <scratch folder> [scene [number]]`"""
import sys

from pk_lay import Zone, run

FLOORS = [
    # the bank under the leaning tree, and down into the carved bed
    (0, 152), (64, 160), (128, 176), (160, 200),
    # out of it, up to the terrace before the stone bridge
    (304, 184), (336, 160), (368, 144), (400, 120),
    # the pool under the stone bridge
    (480, 184), (704, 168), (736, 152),
    # the fishers' yard
    (768, 136),
    # the pool under the fall, the log over it
    (880, 184), (992, 168),
    # the low way through the rock, and up to the cave's mouth
    (1120, 152), (1136, 144),
]
BLOCKS = [(1024, 1040, 112, 128), (1040, 1056, 96, 128), (1056, 1104, 88, 128), (1104, 1120, 104, 128)]
BACKS = [(1040, 1104, 128, 168)]
WATERS = [(160, 304, 184), (480, 704, 168), (880, 992, 168)]
AIR = [
    ('air-pale-tree', 60, 196), ('air-leaning-tree', 190, 190), ('air-bamboo', 330, 186), ('air-pale-tree turned', 420, 198),
    ('air-leaning-tree turned', 520, 192), ('air-pale-tree', 660, 196), ('air-bamboo turned', 720, 186),
]
BEHIND = [
    ('leaning-tree', 4, 163), ('carved-bed', 120, 203), ('lotus-stone', 208, 203), ('boulder-small', 170, 203), ('arch', 472, 187),
    ('step-stone', 560, 187), ('boulder-mid', 662, 187), ('leaning-tree turned', 912, 187), ('fall-1', 870, 187),
    ('boulder', 924, 187), ('log', 874, 150), ('boulder turned', 1074, 170),
]
ON_TOP = [
    ('reeds', 86, 162), ('shard', 402, 122), ('reeds turned', 706, 170), ('reeds-low', 740, 154),
    ('jar', 776, 138), ('fish-trap', 802, 138), ('net', 840, 138), ('reeds-low', 1000, 170), ('fern-stone turned', 1090, 170),
    ('boulder-small', 1028, 170), ('kingfisher', 974, 128), ('heron', 196, 202), ('turtle', 612, 152), ('otter', 1078, 89),
]
IN_FRONT = [('lilies', 256, 194), ('lilies turned', 510, 180), ('splash-1', 896, 190)]
HERO = [(40, 152), (172, 200), (256, 160), (440, 120), (590, 76), (540, 184), (806, 136), (944, 127), (1060, 168), (1064, 88)]

if __name__ == '__main__':
    run(Zone(
        name='Zone 2, Carved River', art='river', wide=1152, tile_set=29, colour_set='Phnom Kulen zone 2 ground',
        floors=FLOORS, blocks=BLOCKS, backs=BACKS, behind=[(0.3, AIR), (1, BEHIND)], on_top=ON_TOP, in_front=IN_FRONT, hero=HERO,
        waters=WATERS, far_from=36, hangs=('kingfisher', 'turtle', 'otter', 'log', 'lilies', 'splash-1'),
    ), sys.argv[1:])
