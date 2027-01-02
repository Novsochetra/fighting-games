"""Zone 4, the Great Falls. `python zone-4-falls.py <scratch folder> [scene [number]]`"""
import sys

from pk_lay import Zone, run

FLOORS = [
    # out of the cave, and up to the long ledge over the ravine
    (0, 168), (64, 160), (112, 152), (208, 192), (368, 176), (384, 160), (400, 152),
    # down to the raiders' timber stage
    (464, 168), (496, 184),
    # the low way under the cliff, and out to the lift
    (752, 168),
]
BLOCKS = [(0, 48, 0, 72), (48, 96, 0, 48), (96, 112, 0, 24), (736, 768, 88, 120), (768, 896, 88, 112), (896, 912, 96, 112)]
BACKS = [(752, 896, 112, 168)]
AIR = [
    ('spray-pale-tree', 160, 196), ('spray-needle', 250, 192), ('spray-tree', 330, 180), ('spray-pale-tree turned', 440, 200),
    ('spray-needle turned', 560, 196), ('spray-tree turned', 640, 186), ('spray-pale-tree', 760, 198),
]
BEHIND = [
    ('ledge-long', 184, 194), ('stage', 486, 186), ('twisted-tree', 842, 95), ('needle', 896, 170),
    ('crane', 954, 170), ('lift-floor', 1026, 172),
]
ON_TOP = [
    ('hanging-bush', 30, 100), ('hanging-bush-small', 740, 146), ('crates', 216, 194), ('lantern-post', 262, 194),
    ('awning', 396, 154), ('sacks', 412, 154), ('barrels', 700, 186), ('reel', 660, 186), ('winch', 548, 186),
    ('squirrel', 770, 90), ('swallow', 20, 90), ('eagle', 400, 60),
]
IN_FRONT = []
HERO = [(40, 168), (160, 152), (330, 149), (300, 192), (430, 152), (560, 144), (540, 102), (660, 58), (520, 184), (850, 168), (840, 88),
        (1070, 166)]

if __name__ == '__main__':
    run(Zone(
        name='Zone 4, The Great Falls', art='falls', wide=1152, tile_set=31, colour_set='Phnom Kulen zone 4 ground',
        floors=FLOORS, blocks=BLOCKS, backs=BACKS, behind=[(0.3, AIR), (1, BEHIND)], on_top=ON_TOP, in_front=IN_FRONT, hero=HERO,
        far_from=36, hangs=('hanging-bush', 'hanging-bush-small', 'squirrel', 'swallow', 'eagle', 'lift-floor'),
    ), sys.argv[1:])
