"""Zone 6, the Open Crown. `python zone-6-crown.py <scratch folder> [scene [number]]`"""
import sys

from pk_lay import Zone, run

FLOORS = [
    # up to the crown's rim, and down into the boss's ground
    (0, 120), (64, 136), (96, 152), (192, 168), (224, 184), (896, 168), (928, 152), (976, 136), (1088, 120),
]
BEHIND_FAR = [('dusk-rib', 60, 190), ('dusk-stones', 180, 196), ('dusk-rib-bent turned', 330, 192), ('dusk-rib turned', 560, 190), ('dusk-stones turned', 700, 196)]
BEHIND = [('rib', 100, 154), ('ship', 392, 188), ('hatch', 790, 186), ('rib turned', 990, 138), ('beam-short', 300, 186), ('beam-short turned', 664, 186)]
ON_TOP = [('lamp', 20, 122), ('cable-stones', 226, 186), ('lamp-dark', 944, 154), ('lamp', 1110, 122)]
HERO = [(40, 120), (150, 152), (260, 184), (350, 172), (500, 184), (710, 172), (870, 184), (1040, 136)]

if __name__ == '__main__':
    run(Zone(
        name='Zone 6, The Open Crown', art='crown', wide=1152, tile_set=33, colour_set='Phnom Kulen zone 6 ground',
        floors=FLOORS, behind=[(0.3, BEHIND_FAR), (1, BEHIND)], on_top=ON_TOP, hero=HERO,
    ), sys.argv[1:])
