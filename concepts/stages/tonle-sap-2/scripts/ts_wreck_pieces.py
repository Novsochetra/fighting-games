"""The Wreck's pieces, cut from their paintings and put through Pixelize.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python ts_wreck_pieces.py
"""
from PIL import Image

from ts_art import MISSION
from ts_crumbs import without_crumbs
from ts_cut import cut, only_hot
from ts_one_sheet import pixelized

OUT = MISSION / 'art/wreck'
SHEETS = {'heart': ('heart', 34), 'hull': ('ring', 24), 'small': ('pod', 24), 'life': ('crab', 24), 'ember': ('heart-ember', 8)}
# chalk grey in cold light; the ember keeps its orange
CHALK = {'multiply': (0.84, 0.92, 0.92), 'saturation': 0.78, 'lift': 3}
GRADES = {'heart': CHALK, 'hull': CHALK, 'small': CHALK, 'life': {'multiply': (0.76, 0.88, 0.84), 'saturation': 0.7, 'lift': 3}, 'ember': {'multiply': (1.05, 1, 0.9), 'saturation': 1.1}}
CUTS = {
    # name: painting, box in it, painted pixels in a game pixel
    'heart': ('heart', (16, 16, 1520, 1008), 4.4),
    'ring': ('ways', (80, 12, 648, 456), 5.6),
    'rib-steps': ('ways', (760, 100, 1448, 456), 6.4),
    'hanging-plate': ('ways', (100, 484, 612, 784), 5.5),
    'fallen-plate': ('ways', (780, 600, 1460, 760), 5.6),
    'block-round': ('ways', (40, 832, 368, 1000), 6),
    'block-torn': ('ways', (452, 816, 688, 1000), 6),
    'block-vent': ('ways', (764, 872, 1044, 1000), 5.2),
    'rib-stump': ('ways', (1124, 820, 1404, 1000), 6),
    'pod': ('things', (964, 32, 1476, 320), 6),
    'machine': ('things', (24, 348, 388, 528), 7),
    'plates': ('things', (444, 356, 868, 524), 7),
    'cables-long': ('things', (32, 28, 568, 324), 6.4),
    'cables-short': ('things', (648, 72, 940, 284), 6.4),
    'crab': ('things', (928, 404, 1188, 516), 11),
    'bat-1': ('things', (1292, 380, 1344, 496), 7),
    'bat-2': ('things', (1368, 380, 1416, 496), 7),
    'bat-3': ('things', (1436, 380, 1480, 500), 7),
    'root': ('things', (1248, 552, 1460, 888), 6.4),
    'crocodile': ('things', (56, 600, 1244, 740), 9),
    'mushrooms': ('things', (36, 812, 424, 996), 7),
    'mud': ('things', (488, 896, 1392, 984), 7.5),
    # only what is hot in it: on the sheet of the grey plates its orange goes under, and the game lets it breathe
    'heart-ember': ('heart', (16, 16, 1520, 1008), 4.4),
}
EMBER = (716, 310, 856, 480)
# the twist of the plate's ropes comes again after so many rows
TWIST, TURNS = 9, 15


def with_long_ropes(plate):
    """the ropes were painted short: their own twist goes on upward, out of the picture"""
    rope = plate.crop((0, 1, plate.width, 1 + TWIST))
    out = Image.new('RGBA', (plate.width, plate.height - 1 + TWIST * TURNS))
    for turn in range(TURNS):
        out.alpha_composite(rope, (0, TWIST * turn))
    out.alpha_composite(plate.crop((0, 1, plate.width, plate.height)), (0, TWIST * TURNS))

    return out


if __name__ == '__main__':
    names = list(CUTS)
    starts = [names.index(first) for first, _ in SHEETS.values()] + [len(names)]
    made = []
    for (sheet, (_, colours)), start, end in zip(SHEETS.items(), starts, starts[1:]):
        made += pixelized(f'wreck-{sheet}', [cut('wreck', *CUTS[name], GRADES[sheet], (lambda whole: only_hot(whole, EMBER)) if sheet == 'ember' else None) for name in names[start:end]], colours)

    OUT.mkdir(parents=True, exist_ok=True)
    for name, picture in zip(CUTS, made):
        picture = with_long_ropes(picture) if name == 'hanging-plate' else without_crumbs(picture)
        picture.save(OUT / f'{name}.png', optimize=True)
        print(name, picture.size)
