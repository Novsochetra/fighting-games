"""The Moat's near pieces from their paintings (`chatgpt/moat/`), on one sheet for Pixelize so all share one small set of colours; the
animals have a sheet of their own. Written to `assets/backdrops/banteay-srei-dawn/dress/moat-*.png`, or to the folder given.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python moat_pieces.py [folder]
"""
import sys
from pathlib import Path

from PIL import Image

from sd_art import BACKDROPS, MISSION, cleared, graded, pieces, trimmed
from sd_one_sheet import pixelized
from way_pieces import no_plum

MOAT = MISSION / 'chatgpt/moat'
COLOURS = 56
ANIMAL_COLOURS = 31
STONE = {'multiply': (0.96, 0.96, 0.94), 'saturation': 0.84}
LEAVES = {'multiply': (0.96, 0.98, 0.98), 'saturation': 0.8}
WOOD = {'multiply': (0.98, 1.0, 1.0), 'saturation': 0.74}
RED = {'multiply': (0.88, 0.94, 0.92), 'saturation': 0.78}
LIVING = {'multiply': (0.98, 0.98, 0.98), 'saturation': 0.92}

# name: painting, box in it, scale, tone; only the largest thing in the box stays
NEAR = {
    'bridge-long': ('bridge', (0, 300, 944, 780), 0.25, STONE),
    'bridge-short': ('bridge', (978, 300, 1536, 780), 0.25, STONE),
    'tree': ('tree', (0, 0, 1536, 1024), 0.2, LEAVES),
    'pier': ('pier', (0, 260, 1536, 760), 0.17, WOOD),
    'long-boat': ('boats', (0, 0, 1536, 370), 0.15, WOOD),
    'dugout': ('boats', (360, 400, 1130, 590), 0.15, WOOD),
    'ferry': ('boats', (150, 600, 1370, 840), 0.12, WOOD),
    'raft': ('boats', (240, 880, 1290, 1020), 0.11, WOOD),
    'crane': ('crane-wheel', (0, 0, 1536, 1024), 0.15, WOOD),
    # the first crane had a wheel that looked like a ladder: only its hanging floor is used
    'hoist-floor': ('crane', (835, 190, 1330, 560), 0.15, WOOD),
    'bell': ('crane', (740, 700, 970, 1000), 0.15, WOOD),
    'loot': ('crane', (1060, 700, 1536, 1000), 0.13, RED),
    'wall': ('wall', (0, 60, 1536, 970), 0.17, RED),
    'hut': ('fishers', (0, 0, 850, 690), 0.17, WOOD),
    'net': ('fishers', (870, 20, 1500, 650), 0.15, WOOD),
    'trap': ('fishers', (30, 700, 276, 1000), 0.11, WOOD),
    'trap-lying': ('fishers', (290, 790, 600, 1000), 0.11, WOOD),
    'basket': ('fishers', (610, 780, 840, 1000), 0.1, WOOD),
    'jetty': ('fishers', (930, 760, 1470, 1000), 0.2, WOOD),
}
LIVING_THINGS = {
    'egret-stand': (30, 60, 180, 290), 'egret-drink': (166, 130, 356, 290), 'cormorant': (366, 80, 600, 290),
    'kingfisher': (620, 140, 730, 290), 'turtle': (730, 170, 900, 290), 'monitor': (910, 180, 1262, 290),
    'duck': (1262, 120, 1378, 290), 'duckling': (1374, 150, 1500, 290),
    'lotus-one': (20, 400, 326, 656), 'lotus-wide': (330, 420, 700, 656), 'lotus-pod': (720, 440, 984, 656),
    'reeds-tall': (1010, 320, 1190, 656), 'reeds-low': (1210, 420, 1500, 656),
    'lily-one': (30, 830, 246, 880), 'lily-two': (300, 830, 570, 880), 'lily-three': (610, 820, 880, 884), 'lily-four': (926, 820, 1260, 884),
    'mooring': (1300, 690, 1520, 980),
}
LIFE_SCALE = 0.15
PLANTS = ('lotus', 'reeds', 'lily', 'mooring')
PLANT_SCALE = 0.17


def piece_of(picture, box, scale, tone):
    cut = no_plum(cleared(picture).crop(box))
    largest = max(pieces(cut), key=lambda part: part.width * part.height)
    piece = graded(trimmed(largest), **tone)

    return piece, (max(1, round(piece.width * scale)), max(1, round(piece.height * scale)))


def life_of(picture, name, box):
    if name.startswith('lily'):
        piece = graded(trimmed(no_plum(cleared(picture).crop(box))), **LIVING)
        return piece, (round(piece.width * PLANT_SCALE), max(4, round(piece.height * PLANT_SCALE)))

    return piece_of(picture, box, PLANT_SCALE if name.startswith(PLANTS) else LIFE_SCALE, LIVING)


# the crane's own hook, in its finished picture: the hoist's rope hangs there
HOOK = 'crane', (168, 17, 194, 70)


def saved(out, names, pictures):
    seen = set()
    for name, picture in zip(names, pictures):
        picture = trimmed(picture)
        if name == HOOK[0]:
            picture.paste((0, 0, 0, 0), HOOK[1])
        picture.save(out / f'moat-{name}.png', optimize=True)
        seen |= {colour for _, colour in picture.getcolors(1 << 18) if colour[3]}
        print(name, picture.size)

    return len(seen)


if __name__ == '__main__':
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else BACKDROPS / 'dress'
    paintings = {name: Image.open(MOAT / f'{name}.png') for name in {file for file, *_ in NEAR.values()}}
    near = [piece_of(paintings[file], box, scale, tone) for file, box, scale, tone in NEAR.values()]
    life = Image.open(MOAT / 'life.png')
    living = [life_of(life, name, box) for name, box in LIVING_THINGS.items()]

    first = saved(out, NEAR, pixelized('moat-near', near, COLOURS))
    second = saved(out, LIVING_THINGS, pixelized('moat-life', living, ANIMAL_COLOURS))
    print(first, 'colours near,', second, 'on the living things')
