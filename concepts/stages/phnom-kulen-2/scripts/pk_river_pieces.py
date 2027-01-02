"""The Carved River's pieces. `PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python pk_river_pieces.py`"""
from pk_pieces import make

STONE = {'multiply': (0.98, 0.99, 1), 'saturation': 0.66}
ARCH = {'multiply': (0.94, 0.98, 1), 'saturation': 0.56}
WOOD = {'multiply': (0.96, 0.97, 0.98), 'saturation': 0.72}
LIFE = {'saturation': 0.9}
PLANTS = {'multiply': (0.94, 0.98, 0.94), 'saturation': 0.84}
FALL = {'multiply': (0.97, 0.99, 1), 'saturation': 0.8}
# the trees half way stand in the blue noon air, near to the far side's own tones
AIR = {'multiply': (0.3, 0.36, 0.36), 'saturation': 0.4, 'lift': (88, 128, 132)}

NEAR = {
    'arch': ('arch', (16, 32, 1524, 976), 6.4, ARCH),
    'carved-bed': ('pieces', (8, 100, 1532, 316), 6, STONE),
    'lotus-stone': ('pieces', (20, 392, 692, 656), 6, STONE),
    'step-stone': ('pieces', (716, 420, 1532, 632), 6, STONE),
    'boulder': ('pieces', (44, 744, 404, 972), 5.4, STONE),
    'boulder-mid': ('pieces', (468, 812, 692, 972), 5.4, STONE),
    'boulder-small': ('pieces', (748, 864, 904, 972), 5.4, STONE),
    'fallen-column': ('pieces', (988, 768, 1460, 980), 6, STONE),
    'log': ('trees', (832, 172, 1516, 380), 5.4, WOOD),
    'jetty': ('trees', (820, 504, 1516, 676), 5.4, WOOD),
    'raft': ('trees', (896, 828, 1412, 920), 5.4, WOOD),
    'net': ('things', (20, 804, 328, 976), 8, WOOD),
    'jar': ('things', (372, 780, 560, 980), 8, WOOD),
    'fish-trap': ('things', (616, 820, 960, 980), 8.5, WOOD),
}
ANIMALS = {
    # grey metal: on the sheet of the stones it would turn brown
    'shard': ('things', (976, 776, 1516, 972), 7, LIFE),
    'kingfisher': ('things', (20, 152, 184, 336), 9.5, LIFE),
    'kingfisher-flies': ('things', (224, 128, 396, 288), 9.5, LIFE),
    'heron': ('things', (412, 48, 588, 336), 8, LIFE),
    'heron-fishes': ('things', (556, 148, 776, 336), 8, LIFE),
    'turtle': ('things', (812, 248, 1036, 336), 9, LIFE),
    'otter': ('things', (1052, 104, 1216, 336), 8.5, LIFE),
    'otter-swims': ('things', (1260, 264, 1512, 312), 8.5, LIFE),
    'dragonfly': ('things', (36, 484, 172, 592), 11, LIFE),
    'dragonfly-blue': ('things', (232, 484, 360, 592), 11, LIFE),
}
GREEN = {
    'leaning-tree': ('trees', (16, 24, 780, 1000), 5.4, PLANTS),
    'reeds': ('things', (408, 376, 644, 668), 6.5, PLANTS),
    'reeds-low': ('things', (616, 552, 860, 668), 6.5, PLANTS),
    'lilies': ('things', (892, 532, 1200, 668), 8, PLANTS),
    'fern-stone': ('things', (1236, 440, 1500, 676), 7, PLANTS),
}
WATER = {
    'fall-1': ('water', (72, 24, 700, 732), 5.4, FALL),
    'fall-2': ('water', (840, 24, 1468, 732), 5.4, FALL),
    'splash-1': ('water', (88, 808, 672, 984), 6, FALL),
    'splash-2': ('water', (856, 808, 1448, 984), 6, FALL),
}
HALF_WAY = {
    'air-leaning-tree': ('trees', (16, 24, 780, 1000), 6.4, AIR),
    'air-pale-tree': ('trail/trees', (848, 16, 1168, 992), 6.5, AIR),
    'air-bamboo': ('trail/trees', (1132, 448, 1452, 992), 7, AIR),
}
LONELY = ('leaning-tree', 'air-leaning-tree', 'air-pale-tree', 'air-bamboo', 'heron', 'heron-fishes', 'otter')

if __name__ == '__main__':
    make('river', {
        'near': (NEAR, 36), 'animals': (ANIMALS, 26), 'green': (GREEN, 24), 'water': (WATER, 24), 'half-way': (HALF_WAY, 8),
    }, LONELY, {'saturation': 0.86})
