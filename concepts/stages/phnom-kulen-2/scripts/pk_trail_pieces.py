"""The Lychee Trail's pieces, cut from their paintings and put through Pixelize on shared sheets, so they share their colours.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python pk_trail_pieces.py
"""
import numpy as np
from PIL import Image

from pk_art import MISSION, graded, grown, labelled, raw_path, trimmed
from pk_cut import cut
from pk_one_sheet import pixelized

OUT = MISSION / 'art/trail'
STONE = {'multiply': (0.94, 0.96, 0.95), 'saturation': 0.62}
WOOD = {'multiply': (0.96, 0.97, 0.96), 'saturation': 0.72}
LIFE = {'saturation': 0.9}
PLANTS = {'multiply': (0.94, 0.98, 0.92), 'saturation': 0.84}
# the trees half way stand in the mist, near to the far side's own tones
MIST = {'multiply': (0.3, 0.36, 0.34), 'saturation': 0.35, 'lift': (112, 138, 127)}

NEAR = {
    # name: painting, box in it, painted pixels in a game pixel, light
    'rock': ('rock', (24, 16, 1512, 948), 5.4, STONE),
    'boulder': ('ways', (36, 712, 536, 988), 5.4, STONE),
    'marker': ('ways', (640, 776, 800, 980), 5.4, STONE),
    'trunk': ('ways', (44, 408, 788, 624), 5.4, WOOD),
    'bridge': ('ways', (32, 32, 1504, 332), 5.4, WOOD),
    'platform': ('ways', (864, 364, 1484, 984), 5.4, WOOD),
    'basket-empty': ('things', (576, 464, 728, 604), 9, WOOD),
    'jar': ('things', (804, 440, 972, 604), 8, WOOD),
    'firewood': ('things', (1032, 484, 1236, 592), 8.5, WOOD),
    'fire-ring': ('things', (1292, 496, 1496, 596), 8.5, STONE),
}
# the red of its fruit is only on this sheet
ANIMALS = {
    'basket': ('things', (356, 448, 520, 600), 9, LIFE),
    'macaque-eats': ('things', (28, 128, 192, 324), 8.5, LIFE),
    'macaque-looks': ('things', (268, 120, 432, 320), 8.5, LIFE),
    'macaque-hangs': ('things', (508, 36, 644, 376), 8.5, LIFE),
    'hornbill': ('things', (724, 128, 904, 344), 9, LIFE),
    'hornbill-up': ('things', (952, 76, 1208, 296), 9, LIFE),
    'hornbill-down': ('things', (1236, 144, 1508, 320), 9, LIFE),
}
GREEN = {
    'lizard': ('things', (36, 492, 296, 596), 10, LIFE),
    'lychee': ('trees', (16, 144, 868, 996), 5.4, PLANTS),
    'pale-tree': ('trees', (848, 16, 1168, 992), 5.4, PLANTS),
    'bamboo': ('trees', (1132, 448, 1452, 992), 5.4, PLANTS),
    'fern': ('things', (24, 696, 296, 904), 7, PLANTS),
    'fern-small': ('things', (324, 784, 464, 892), 7, PLANTS),
    'fern-low': ('things', (492, 832, 588, 892), 7, PLANTS),
    'grass': ('things', (620, 740, 764, 896), 7, PLANTS),
    'mushrooms': ('things', (804, 796, 932, 892), 9, PLANTS),
    'bush': ('things', (972, 732, 1212, 896), 7, PLANTS),
    'creeper': ('things', (1244, 652, 1328, 892), 6.5, PLANTS),
    'creeper-long': ('things', (1396, 640, 1492, 992), 6.5, PLANTS),
}
HALF_WAY = {
    'mist-lychee': ('trees', (16, 144, 868, 996), 7.5, MIST),
    'mist-pale-tree': ('trees', (848, 16, 1168, 992), 6.5, MIST),
    'mist-bamboo': ('trees', (1132, 448, 1452, 992), 7, MIST),
}
SHEETS = {'near': (NEAR, 36), 'animals': (ANIMALS, 26), 'green': (GREEN, 28), 'half-way': (HALF_WAY, 8)}
FAR_COLOURS, FAR_SIZE = 24, (432, 288)


# a leaf of the next tree on the painting comes along in the box
TREES = ('lychee', 'pale-tree', 'bamboo', 'mist-lychee', 'mist-pale-tree', 'mist-bamboo')


def alone(picture):
    pixels = np.asarray(picture).copy()
    labels, count = labelled(grown(pixels[..., 3] > 0, 1))
    largest = max(range(1, count + 1), key=lambda label: (labels == label).sum())
    pixels[labels != largest] = 0

    return trimmed(Image.fromarray(pixels))


def far():
    picture = Image.open(raw_path('trail/far')).convert('RGBA')

    return pixelized('trail-far', [(graded(picture, saturation=0.92), FAR_SIZE)], FAR_COLOURS)[0]


if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    made = {'far': far()}
    for sheet, (cuts, colours) in SHEETS.items():
        parts = [cut('trail', *given) for given in cuts.values()]
        made |= dict(zip(cuts, pixelized(f'trail-{sheet}', parts, colours)))
    for name, picture in made.items():
        picture = alone(picture) if name in TREES else picture
        picture.save(OUT / f'{name}.png', optimize=True)
        print(name, picture.size)
