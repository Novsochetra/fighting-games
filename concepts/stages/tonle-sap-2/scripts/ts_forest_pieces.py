"""The Drowned Forest's pieces, cut from their paintings and put through Pixelize.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python ts_forest_pieces.py
"""
from ts_art import MISSION
from ts_crumbs import without_crumbs
from ts_cut import cut
from ts_one_sheet import pixelized

OUT = MISSION / 'art/forest'
# five sheets: on one, the hot seam of the hull and the birds' browns go under in the bark
SHEETS = {'tree': ('tree', 30), 'wood': ('snag', 24), 'alien': ('hull', 20), 'small': ('owl', 20), 'green': ('fern', 14)}
MOON = {'multiply': (1.02, 1.12, 1.12), 'saturation': 0.85, 'lift': 5}
# these trees were painted browner than the giant one, and all stand in one moonlight
WET = {'multiply': (0.74, 0.88, 0.84), 'saturation': 0.7, 'lift': 3}
GREYER = {'multiply': (0.9, 1, 0.94), 'saturation': 0.5, 'lift': 5}
HOT = {'multiply': (0.94, 1, 0.98), 'saturation': 0.8}
DUSK = {'multiply': (0.94, 1.02, 0.95), 'saturation': 0.72, 'lift': 4}
FRESH = {'multiply': (0.92, 1.06, 0.92), 'saturation': 0.9}
GRADES = {'tree': MOON, 'wood': GREYER, 'alien': HOT, 'small': DUSK, 'green': FRESH, 'crocodile': WET}
# tips of the things beside it that reach into a piece's box
STRANGERS = {
    'net': [(850, 478, 990, 512)], 'moss-long': [(1046, 470, 1130, 544)], 'plants': [(1158, 512, 1186, 538)],
}
CUTS = {
    # name: painting, box in it, painted pixels in a game pixel
    'tree': ('tree', (8, 36, 1524, 1008), 3.4),
    'snag': ('ways', (24, 40, 540, 976), 5.2),
    'knee': ('ways', (724, 72, 1308, 316), 5),
    'log': ('ways', (632, 444, 1408, 636), 5),
    'bridge': ('ways', (460, 736, 1508, 984), 5.4),
    # painted with the Wreck's things; the one painted for this zone was too flat to read
    'crocodile': ('../wreck/things', (56, 600, 1244, 740), 9.4),
    'hull': ('things', (32, 688, 1028, 1000), 5),
    'hull-small': ('things', (1124, 720, 1440, 996), 5.6),
    'owl': ('things', (12, 24, 360, 232), 5.6),
    'snake': ('things', (428, 16, 1008, 208), 5.8),
    'net': ('things', (592, 232, 972, 500), 7),
    'moss-long': ('things', (1056, 232, 1264, 532), 7),
    'moss-short': ('things', (1320, 248, 1488, 392), 7),
    'turtles': ('things', (16, 292, 532, 444), 5.8),
    'sunk-boat': ('things', (24, 476, 516, 664), 6),
    'mushrooms': ('things', (584, 524, 792, 636), 9),
    'fern': ('things', (856, 484, 1124, 640), 8),
    'plants': ('things', (1168, 524, 1524, 636), 7),
}

# the wall beside them lies over these: a pale stub at the trunk's roof, and two of three rot holes that look the same
COVERED = [((418, 560, 448, 626), 56), ((452, 660, 532, 706), 76), ((1062, 636, 1146, 688), -110)]


def calmer_wall(whole):
    whole = whole.copy()
    for (left, top, right, foot), beside in COVERED:
        whole.paste(whole.crop((left + beside, top, right + beside, foot)), (left, top))

    return whole


def without(boxes):
    def mend(whole):
        whole = whole.copy()
        for box in boxes:
            whole.paste((0, 0, 0, 0), box)

        return whole

    return mend


def mend_of(name):
    return calmer_wall if name == 'tree' else without(STRANGERS.get(name, []))


if __name__ == '__main__':
    names = list(CUTS)
    starts = [names.index(first) for first, _ in SHEETS.values()] + [len(names)]
    made = []
    for (sheet, (_, colours)), start, end in zip(SHEETS.items(), starts, starts[1:]):
        parts = [cut('forest', *CUTS[name], GRADES.get(name, GRADES[sheet]), mend_of(name)) for name in names[start:end]]
        made += pixelized(f'forest-{sheet}', parts, colours)

    OUT.mkdir(parents=True, exist_ok=True)
    for name, picture in zip(CUTS, made):
        picture = without_crumbs(picture)
        picture.save(OUT / f'{name}.png', optimize=True)
        print(name, picture.size)
