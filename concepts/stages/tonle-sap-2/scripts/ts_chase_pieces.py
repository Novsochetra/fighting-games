"""The Boat Chase's pieces, cut from their paintings and put through Pixelize.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python ts_chase_pieces.py
"""
import numpy as np
from PIL import Image

from ts_art import MISSION
from ts_cut import cut, lighter_wall
from ts_one_sheet import pixelized

OUT = MISSION / 'art/chase'
# three sheets: on one, the amber window and the birds' greys go under in the rust
SHEETS = {'ship': ('ship', 40), 'wood': ('longboat', 36), 'small': ('mine', 28)}
# a little less red than painted; more blue in it turns the shade of the red boats purple
BLUE = {'multiply': (0.93, 1, 0.9), 'saturation': 0.94, 'lift': 5}
# the engine hall's back wall was painted almost black, and a black hero would go under in it; its lines are darker still
HALL, WALL_TONES, LIGHTER = (378, 430, 926, 648), (21, 52), (37, 36, 40)
# a pipe end on the cabin's roof that looks like an animal once small
LUMPS = (266, 158, 288, 209), (288, 158, 334, 205)
CUTS = {
    # name: painting, box in it, painted pixels in a game pixel
    'ship': ('ship', (36, 164, 1496, 868), 4.5),
    'longboat': ('boats', (36, 36, 1496, 284), 6),
    'cargo-boat': ('boats', (164, 372, 1360, 760), 4.2),
    'rowing-boat': ('boats', (456, 856, 1064, 988), 6.4),
    # the market's last raft, here in the blue light
    'market-raft': ('../market/rafts', (72, 148, 1464, 336), 6),
    # the first trees of the Drowned Forest
    'forest-snag': ('../forest/ways', (24, 40, 540, 976), 5.2),
    'forest-knee': ('../forest/ways', (724, 72, 1308, 316), 5),
    'platform': ('lake-things', (76, 28, 1504, 622), 5.2),
    'buoy': ('lake-things', (1092, 632, 1348, 988), 5.4),
    'fish-fence': ('lake-things', (124, 732, 880, 988), 5.6),
    'raider-long': ('raiders', (56, 124, 1452, 396), 7),
    'raider-raft': ('raiders', (796, 520, 1508, 924), 6),
    'raider-ram': ('raiders', (28, 644, 688, 916), 6),
    'mine': ('things', (52, 28, 292, 264), 9),
    'log': ('things', (384, 56, 908, 240), 7),
    'planks': ('things', (996, 88, 1492, 220), 8),
    'lantern': ('things', (364, 280, 484, 496), 10),
    'anchor': ('things', (1312, 288, 1500, 504), 8),
    'tyres': ('things', (1064, 304, 1260, 500), 8),
    'chest': ('things', (40, 312, 304, 500), 9),
    'can-red': ('things', (540, 324, 660, 500), 10),
    'can-green': ('things', (696, 324, 816, 500), 10),
    'rope': ('things', (856, 356, 1028, 496), 10),
    'heron-up': ('things', (120, 516, 444, 712), 9),
    'heron-level': ('things', (588, 624, 924, 712), 9),
    'heron-down': ('things', (1060, 624, 1404, 776), 9),
    'cormorant': ('things', (352, 772, 508, 1008), 8),
    'fish': ('things', (936, 800, 1096, 980), 9),
}


def mended(whole):
    pixels = np.asarray(lighter_wall(whole, HALL, WALL_TONES, LIGHTER)).copy()
    for x, y, end, low in LUMPS:
        pixels[y:low, x:end] = 0

    return Image.fromarray(pixels)


if __name__ == '__main__':
    names = list(CUTS)
    parts = [cut('chase', *CUTS[name], BLUE, mended if name == 'ship' else None) for name in names]
    starts = [names.index(first) for first, _ in SHEETS.values()] + [len(names)]
    made = []
    for (sheet, (_, colours)), start, end in zip(SHEETS.items(), starts, starts[1:]):
        made += pixelized(f'chase-{sheet}', parts[start:end], colours)

    OUT.mkdir(parents=True, exist_ok=True)
    for name, picture in zip(CUTS, made):
        picture.save(OUT / f'{name}.png', optimize=True)
        print(name, picture.size)
