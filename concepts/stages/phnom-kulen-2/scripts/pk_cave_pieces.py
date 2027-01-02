"""The pieces of the cave behind the falls. `PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python pk_cave_pieces.py`"""
from pk_pieces import make

STONE = {'multiply': (0.84, 0.95, 1.1), 'saturation': 0.5}
TOWER = {'multiply': (0.78, 0.9, 1.04), 'saturation': 0.48}
WOOD = {'multiply': (0.84, 0.9, 1), 'saturation': 0.62}
LIFE = {'multiply': (0.94, 0.98, 1.04), 'saturation': 0.8}
SEAM = {'multiply': (0.66, 0.76, 0.9), 'saturation': 1}
PLANTS = {'multiply': (0.9, 0.98, 1.02), 'saturation': 0.72}
FALL = {'multiply': (0.94, 0.97, 1), 'saturation': 0.8}
# half way stand columns in the falls' blue haze
HAZE = {'multiply': (0.28, 0.36, 0.38), 'saturation': 0.4, 'lift': (34, 72, 82)}

NEAR = {
    'tower': ('big', (36, 32, 1500, 992), 5.4, TOWER),
    'drip-1': ('pieces', (68, 16, 408, 552), 5.4, STONE),
    'drip-2': ('pieces', (456, 20, 696, 244), 5.4, STONE),
    'drip-3': ('pieces', (796, 20, 940, 248), 5.4, STONE),
    'drip-4': ('pieces', (1052, 24, 1136, 152), 5.4, STONE),
    'drip-5': ('pieces', (1252, 24, 1300, 88), 5.4, STONE),
    'spire-1': ('pieces', (376, 272, 584, 544), 5.4, STONE),
    'spire-2': ('pieces', (612, 364, 760, 544), 5.4, STONE),
    'spire-3': ('pieces', (784, 416, 896, 544), 5.4, STONE),
    'spire-4': ('pieces', (920, 420, 980, 544), 5.4, STONE),
    'frame': ('pieces', (1016, 260, 1436, 656), 5.4, WOOD),
    'flowstone': ('pieces', (72, 596, 612, 756), 5.4, STONE),
    'plank-bridge': ('pieces', (68, 792, 1460, 1000), 5.4, WOOD),
    'crate': ('things', (560, 768, 788, 936), 7, WOOD),
    'rubble': ('things', (236, 776, 532, 932), 6.4, STONE),
    'rope': ('things', (828, 820, 1036, 956), 7.5, WOOD),
}
# the amber of the seam is only on this sheet
LIFE_SHEET = {
    'seam': ('things', (1076, 780, 1500, 940), 5.8, SEAM),
    'lamp': ('things', (40, 824, 220, 916), 9, LIFE),
    'bat-hangs': ('things', (76, 92, 168, 296), 10, LIFE),
    'bat-up': ('things', (232, 92, 472, 276), 11, LIFE),
    'bat-down': ('things', (504, 136, 728, 296), 11, LIFE),
    'cricket': ('things', (800, 140, 1052, 272), 13, LIFE),
    'frog': ('things', (1072, 180, 1204, 276), 9, LIFE),
    'blind-fish': ('things', (1264, 176, 1484, 256), 10, LIFE),
}
GREEN = {
    'shelf-mushrooms': ('things', (40, 432, 260, 616), 7, PLANTS),
    'pale-fern': ('things', (320, 432, 560, 616), 7, PLANTS),
    'pale-fern-tall': ('things', (584, 432, 792, 616), 7, PLANTS),
    'pale-fern-low': ('things', (808, 488, 1004, 616), 7, PLANTS),
    'roots': ('things', (1076, 392, 1224, 584), 6, PLANTS),
    'roots-long': ('things', (1308, 388, 1488, 740), 6, PLANTS),
}
WATER = {
    'window-1': ('water', (152, 48, 668, 832), 5.4, FALL),
    'window-2': ('water', (868, 48, 1388, 832), 5.4, FALL),
    'foam-1': ('water', (124, 908, 700, 988), 6, FALL),
    'foam-2': ('water', (840, 908, 1416, 988), 6, FALL),
}
HALF_WAY = {
    'haze-drip': ('pieces', (68, 16, 408, 552), 5, HAZE),
    'haze-drip-small': ('pieces', (456, 20, 696, 244), 4.6, HAZE),
    'haze-spire': ('pieces', (376, 272, 584, 544), 3.6, HAZE),
    'haze-spire-small': ('pieces', (612, 364, 760, 544), 4, HAZE),
}
LONELY = ('drip-1', 'spire-1', 'haze-drip', 'haze-spire', 'bat-up', 'bat-down')

if __name__ == '__main__':
    make('cave', {
        'near': (NEAR, 34), 'life': (LIFE_SHEET, 26), 'green': (GREEN, 20), 'water': (WATER, 22), 'half-way': (HALF_WAY, 8),
    }, LONELY, {'saturation': 0.84})
