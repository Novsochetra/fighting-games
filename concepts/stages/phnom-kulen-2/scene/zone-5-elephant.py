"""Zone 5, the Stone Elephant. `python zone-5-elephant.py <scratch folder> [scene [number]]`"""
import sys

from pk_lay import Zone, run

FLOORS = [
    # off the lift, up to the first terrace, and the gallery under it
    (0, 168), (64, 160), (96, 144), (128, 128), (160, 184), (336, 168), (368, 176),
    # the elephant's court; then the stairs of the second terrace
    (656, 160), (688, 144), (720, 128), (816, 184), (912, 168), (944, 152), (1088, 136), (1120, 120),
]
BLOCKS = [(160, 224, 104, 136), (224, 288, 104, 128), (288, 304, 112, 128)]
BACKS = [(160, 224, 136, 184), (224, 288, 128, 184)]
MIST = [
    ('mist-tall-tree', 40, 190), ('mist-tower', 180, 196), ('mist-frangipani turned', 330, 190), ('mist-tall-tree turned', 560, 194),
    ('mist-tower turned', 690, 196), ('mist-tall-tree', 800, 190), ('mist-frangipani', 900, 190),
]
BEHIND = [
    ('tall-tree', 52, 162), ('elephant', 404, 178), ('broken-wall', 612, 178), ('frangipani', 820, 186),
    ('tower', 984, 154),
]
ON_TOP = [
    ('root-wall', 262, 186),
    ('fern', -6, 170), ('lion', 26, 170), ('peahen', 236, 106), ('basin', 176, 186), ('roof-tiles', 212, 186),
    ('deer', 604, 178), ('bush', 370, 178), ('grass', 640, 178), ('dog-sleeps', 744, 130), ('deer-eats', 876, 186), ('stone-frog', 914, 170),
    ('lion turned', 952, 154), ('fern-low', 1060, 154), ('butterfly', 560, 60),
]
IN_FRONT = [('blossoms', 820, 188)]
HERO = [(40, 168), (200, 104), (210, 184), (350, 168), (500, 176), (700, 144), (780, 128), (850, 184), (1040, 152), (1130, 120)]

if __name__ == '__main__':
    run(Zone(
        name='Zone 5, The Stone Elephant', art='elephant', wide=1152, tile_set=32, colour_set='Phnom Kulen zone 5 ground',
        floors=FLOORS, blocks=BLOCKS, backs=BACKS, behind=[(0.3, MIST), (1, BEHIND)], on_top=ON_TOP, in_front=IN_FRONT, hero=HERO,
        far_from=0, hangs=('butterfly', 'vine-short', 'vine-long', 'blossoms'),
    ), sys.argv[1:])
