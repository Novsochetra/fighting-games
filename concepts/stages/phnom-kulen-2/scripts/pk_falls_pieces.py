"""The pieces of the Great Falls. `PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python pk_falls_pieces.py`"""
from pk_pieces import make

STONE = {'multiply': (0.95, 0.96, 0.96), 'saturation': 0.66}
WOOD = {'multiply': (0.97, 0.98, 0.98), 'saturation': 0.74}
LIFE = {'saturation': 0.9}
PLANTS = {'multiply': (0.94, 0.98, 0.94), 'saturation': 0.84}
# half way all stands in the falls' white spray
SPRAY = {'multiply': (0.26, 0.3, 0.3), 'saturation': 0.4, 'lift': (122, 152, 172)}

NEAR = {
    'ledge-long': ('cliffs', (52, 44, 1076, 364), 5.4, STONE),
    'ledge-short': ('cliffs', (44, 476, 536, 692), 5.4, STONE),
    'needle': ('cliffs', (1140, 188, 1480, 916), 5.4, STONE),
    'stage': ('stage', (140, 16, 1384, 1008), 5.4, WOOD),
    'lift-floor': ('gates/lift', (72, 12, 840, 480), 6.2, WOOD),
    'lift-rope': ('gates/lift', (1404, 36, 1436, 992), 6.2, WOOD),
    'lift-weight': ('gates/lift', (984, 408, 1252, 780), 7.4, WOOD),
    'crane': ('gates/lift', (96, 544, 884, 1000), 5.6, WOOD),
    'winch': ('things', (376, 120, 732, 364), 6.2, WOOD),
    'crates': ('things', (756, 160, 980, 360), 5.6, WOOD),
    'barrels': ('things', (1024, 216, 1240, 360), 6, WOOD),
    'sacks': ('things', (1276, 192, 1520, 360), 6.4, WOOD),
    'lantern-post': ('things', (36, 448, 184, 680), 5.6, WOOD),
    'reel': ('things', (240, 464, 512, 684), 6.6, WOOD),
    'awning': ('things', (564, 420, 944, 688), 5.4, WOOD),
    'planks': ('things', (972, 572, 1528, 680), 5.4, WOOD),
}
ANIMALS = {
    'swallow': ('things', (24, 824, 224, 996), 9, LIFE),
    'swallow-up': ('things', (288, 768, 436, 948), 11, LIFE),
    'swallow-down': ('things', (500, 852, 656, 964), 11, LIFE),
    'squirrel': ('things', (736, 796, 1040, 984), 8.5, LIFE),
    'eagle': ('things', (1076, 792, 1524, 940), 9, LIFE),
}
GREEN = {
    'twisted-tree': ('cliffs', (588, 368, 1124, 792), 5.4, PLANTS),
    'hanging-bush': ('cliffs', (80, 776, 412, 980), 6, PLANTS),
    'hanging-bush-small': ('cliffs', (524, 776, 780, 984), 6, PLANTS),
}
HALF_WAY = {
    'spray-needle': ('cliffs', (1140, 188, 1480, 916), 5, SPRAY),
    'spray-tree': ('cliffs', (588, 368, 1124, 792), 5, SPRAY),
    'spray-pale-tree': ('trail/trees', (848, 16, 1168, 992), 6.5, SPRAY),
}
LONELY = ('twisted-tree', 'spray-tree', 'spray-pale-tree', 'ledge-long', 'needle')

if __name__ == '__main__':
    make('falls', {
        'near': (NEAR, 36), 'animals': (ANIMALS, 24), 'green': (GREEN, 18), 'half-way': (HALF_WAY, 8),
    }, LONELY, {'saturation': 0.9})
