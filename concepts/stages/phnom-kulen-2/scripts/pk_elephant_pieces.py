"""The pieces of the Stone Elephant. `PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python pk_elephant_pieces.py`"""
from pk_pieces import make

STONE = {'multiply': (1.0, 0.98, 0.94), 'saturation': 0.7}
ROOF = {'multiply': (0.9, 0.9, 0.9), 'saturation': 0.66}
LIFE = {'saturation': 0.88}
PLANTS = {'multiply': (0.96, 0.98, 0.94), 'saturation': 0.84}
# half way all stands in honey mist
HONEY = {'multiply': (0.3, 0.28, 0.24), 'saturation': 0.5, 'lift': (142, 118, 92)}

NEAR = {
    'elephant': ('elephant', (80, 16, 1456, 1004), 6.8, STONE),
    'tower': ('tower', (20, 12, 600, 1004), 6, STONE),
    'broken-wall': ('tower', (664, 172, 1420, 364), 5.6, STONE),
    'lintel': ('tower', (764, 452, 1256, 600), 5.6, STONE),
    'lion': ('tower', (692, 672, 916, 972), 6.4, STONE),
    'stone-frog': ('tower', (1044, 808, 1244, 960), 6.4, STONE),
    'basin': ('things', (28, 364, 312, 536), 6.6, STONE),
    'roof-tiles': ('things', (636, 380, 1068, 536), 7.4, ROOF),
}
ANIMALS = {
    'deer': ('things', (36, 24, 276, 272), 7.4, LIFE),
    'deer-eats': ('things', (300, 92, 520, 272), 7.4, LIFE),
    'peahen': ('things', (552, 48, 780, 272), 7.6, LIFE),
    'dog-sleeps': ('things', (812, 148, 1096, 272), 8, LIFE),
    'butterfly': ('things', (1132, 116, 1360, 256), 17, LIFE),
    'butterfly-shut': ('things', (1392, 92, 1512, 256), 17, LIFE),
    'bowl': ('things', (384, 404, 584, 528), 11, LIFE),
    'broom': ('things', (1108, 380, 1512, 536), 9, LIFE),
}
GREEN = {
    'frangipani': ('frangipani', (16, 20, 830, 744), 5.6, PLANTS),
    'root-wall': ('root-wall', (1146, 320, 1510, 890), 5.4, PLANTS),
    'tall-tree': ('tall-tree', (780, 20, 1146, 864), 5.4, PLANTS),
    'blossoms': ('things', (236, 604, 980, 676), 8, PLANTS),
    'fern': ('things', (28, 752, 268, 964), 7.6, PLANTS),
    'fern-tall': ('things', (276, 744, 476, 964), 7.6, PLANTS),
    'fern-low': ('things', (472, 788, 684, 964), 7.6, PLANTS),
    'grass': ('things', (704, 752, 884, 964), 8, PLANTS),
    'bush': ('things', (908, 768, 1188, 964), 7.4, PLANTS),
    'vine-long': ('things', (1364, 680, 1504, 1012), 7, PLANTS),
    'vine-short': ('things', (1228, 688, 1324, 892), 7, PLANTS),
}
HALF_WAY = {
    'mist-frangipani': ('frangipani', (16, 20, 830, 744), 5.6, HONEY),
    'mist-tall-tree': ('tall-tree', (780, 20, 1146, 864), 5, HONEY),
    'mist-tower': ('tower', (20, 12, 600, 1004), 7.4, HONEY),
}
LONELY = ('frangipani', 'tall-tree', 'root-wall', 'mist-frangipani', 'mist-tall-tree')

if __name__ == '__main__':
    make('elephant', {
        'near': (NEAR, 36), 'animals': (ANIMALS, 24), 'green': (GREEN, 26), 'half-way': (HALF_WAY, 8),
    }, LONELY, {'saturation': 0.82, 'part': 740})
