"""The Courts' near pieces from their paintings (`chatgpt/court/`), on one sheet for Pixelize so all share one small set of colours;
the animals and small plants have a sheet of their own. Written to `assets/backdrops/banteay-srei-dawn/dress/court-*.png`, or to
the folder given.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python court_pieces.py [folder]
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

from court_ground import CUT, inside
from sd_art import BACKDROPS, MISSION, cleared, graded, pieces, trimmed
from sd_one_sheet import pixelized
from way_pieces import no_plum

COURT = MISSION / 'chatgpt/court'
COLOURS = 56
LIVING_COLOURS = 31
HOLY = {'multiply': (0.94, 0.98, 0.94), 'saturation': 0.68}
FINE = {'multiply': (0.95, 0.99, 0.95), 'saturation': 0.62}
# a wall behind a fight is the quieter one
QUIET = {'multiply': (0.88, 0.94, 0.92), 'saturation': 0.62, 'lift': 14}
WOOD = {'multiply': (0.94, 0.98, 1.0), 'saturation': 0.68}
RED = {'multiply': (0.9, 0.94, 0.9), 'saturation': 0.76}
LEAVES = {'multiply': (0.92, 1.0, 0.94), 'saturation': 0.84}
# the lamp's things stand in the dark cellar
LAMPLIT = {'multiply': (0.84, 0.84, 0.78), 'saturation': 0.72}
CELLAR = {'multiply': (0.42, 0.44, 0.46), 'saturation': 0.66}
CELLAR_BOX, CELLAR_SIZE = (60, 0, 1500, 372), (228, 58)
# the old floor behind an open pit: the painted walk over the painted inside, darker than the way before it
PIT = {'multiply': (0.6, 0.62, 0.62), 'saturation': 0.62}
PIT_SIZE, PIT_RIM = (352, 60), 14

# name: painting, box in it, scale, tone; only the largest thing in the box stays
NEAR = {
    'library': ('library', (0, 0, 1536, 1024), 0.13, FINE),
    'gate': ('gate', (0, 0, 1536, 1024), 0.12, HOLY),
    'wall-windows': ('wall', (0, 140, 1536, 540), 0.15, QUIET),
    'wall-creeper': ('wall', (0, 620, 1040, 930), 0.16, QUIET),
    'wall-end': ('wall', (1040, 640, 1536, 930), 0.16, QUIET),
    'keeper-monkey': ('keepers', (510, 0, 1020, 1024), 0.066, HOLY),
    'keeper-eagle': ('keepers', (1020, 0, 1536, 1024), 0.066, HOLY),
    'stage-long': ('stages', (0, 0, 1536, 340), 0.125, WOOD),
    'stage-high': ('stages', (420, 350, 1100, 840), 0.16, WOOD),
    'planks': ('stages', (100, 870, 1420, 1000), 0.12, WOOD),
    'props': ('dig', (0, 140, 800, 640), 0.121, WOOD),
    'hanging-stone': ('dig', (790, 0, 1536, 640), 0.14, WOOD),
    'dug-heap': ('dig', (0, 690, 800, 1010), 0.1, RED),
    'camp': ('dig', (860, 660, 1450, 1010), 0.1, LAMPLIT),
    'barricade': ('stones', (0, 60, 820, 580), 0.105, WOOD),
    'lintels': ('stones', (820, 200, 1536, 580), 0.11, RED),
    'pedestal': ('stones', (120, 660, 460, 940), 0.1, HOLY),
    'tree': ('plants', (0, 0, 760, 740), 0.17, LEAVES),
    'tree-bare': ('plants', (770, 60, 1150, 440), 0.17, LEAVES),
    'jar-red': ('plants', (650, 480, 985, 790), 0.075, RED),
    'jar-grey': ('plants', (985, 520, 1270, 790), 0.075, RED),
}
# the one who wakes: his few ice-blue spots would be lost among the others' colours
LION, LION_COLOURS = ('keepers', (0, 0, 510, 1024), 0.088, HOLY), 18
RIM_LIGHT, RIM_DULL = 560, (0.76, 0.72, 0.66)
FALLEN = ('stones', (560, 700, 1440, 940), 0.095, RED)
LIVING = {'multiply': (0.98, 0.98, 0.98), 'saturation': 0.88}
LIVING_THINGS = {
    'cat-sit': ('animals', (170, 20, 410, 340), 0.07), 'cat-walk': ('animals', (550, 10, 940, 330), 0.07),
    'cat-sleep': ('animals', (1050, 130, 1350, 330), 0.07),
    'squirrel-sit': ('animals', (40, 390, 300, 640), 0.05), 'squirrel-run': ('animals', (350, 440, 740, 630), 0.05),
    'myna-stand': ('animals', (830, 390, 1090, 640), 0.055), 'myna-wings': ('animals', (1150, 370, 1510, 640), 0.055),
    'dove-stand': ('animals', (20, 740, 290, 980), 0.055), 'dove-peck': ('animals', (330, 800, 650, 980), 0.055),
    'dove-rise': ('animals', (700, 650, 1010, 990), 0.055), 'gecko': ('animals', (1030, 780, 1490, 990), 0.035),
    'incense': ('plants', (1190, 60, 1470, 360), 0.09), 'dish': ('plants', (1170, 370, 1480, 495), 0.08),
    'straw-high': ('plants', (10, 740, 275, 1010), 0.11), 'straw-middle': ('plants', (280, 830, 455, 1010), 0.12),
    'straw-low': ('plants', (465, 900, 590, 1010), 0.13),
    'fern-wide': ('plants', (610, 800, 890, 1010), 0.12), 'fern-small': ('plants', (900, 860, 1110, 1010), 0.12),
}
# single blossoms in a row on the ground
BLOSSOMS = ('plants', (1170, 920, 1420, 990), 0.13, LIVING)


def open_windows(picture):
    """the pale light painted behind the balusters goes: the far view shows there"""
    pixels = np.asarray(picture).copy()
    pixels[(pixels[..., 0] > 228) & (pixels[..., 1] > 205)] = 0

    return Image.fromarray(pixels)


def dull_rims(picture):
    """the painter's cream line all round the wood makes it look cut out and stuck on"""
    pixels = np.asarray(picture).copy()
    bright = pixels[..., :3].astype(int).sum(-1) > RIM_LIGHT
    pixels[bright, :3] = (pixels[bright, :3] * RIM_DULL).astype(np.uint8)

    return Image.fromarray(pixels)


def sized(piece, scale):
    return piece, (max(1, round(piece.width * scale)), max(3, round(piece.height * scale)))


def largest_of(picture, box, scale, tone):
    cut = no_plum(cleared(picture).crop(box))
    largest = max(pieces(cut), key=lambda part: part.width * part.height)

    if tone is QUIET:
        largest = open_windows(largest)
    if tone is WOOD:
        largest = dull_rims(largest)

    return sized(graded(trimmed(largest), **tone), scale)


def all_of(picture, box, scale, tone):
    return sized(graded(trimmed(no_plum(cleared(picture).crop(box))), **tone), scale)


def pit_back():
    earth = inside().resize((1536, 1024))
    whole = Image.new('RGBA', (PIT_SIZE[0] * 4, PIT_SIZE[1] * 4))
    whole.paste(earth.crop((0, 0, whole.width, whole.height)), (0, PIT_RIM * 2))
    rim = trimmed(cleared(Image.open(CUT / 'court-top.png')))
    whole.alpha_composite(rim.crop((0, rim.height - 64, rim.width, rim.height)).crop((0, 0, whole.width, 64)))

    return graded(whole, **PIT), PIT_SIZE


def saved(out, names, pictures):
    seen = set()
    for name, picture in zip(names, pictures):
        picture = trimmed(picture)
        picture.save(out / f'court-{name}.png', optimize=True)
        seen |= {colour for _, colour in picture.getcolors(1 << 18) if colour[3]}
        print(name, picture.size)

    return len(seen)


if __name__ == '__main__':
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else BACKDROPS / 'dress'
    out.mkdir(parents=True, exist_ok=True)
    files = {file for file, *_ in NEAR.values()} | {'animals', 'plants'}
    paintings = {name: Image.open(COURT / f'{name}.png') for name in files}
    near = [largest_of(paintings[file], box, scale, tone) for file, box, scale, tone in NEAR.values()]
    near.append(all_of(paintings[FALLEN[0]], *FALLEN[1:]))
    near.append((graded(inside().crop(CELLAR_BOX), **CELLAR), CELLAR_SIZE))
    near.append(pit_back())
    living = [largest_of(paintings[file], box, scale, LIVING) for file, box, scale in LIVING_THINGS.values()]
    living.append(all_of(paintings[BLOSSOMS[0]], *BLOSSOMS[1:]))

    first = saved(out, [*NEAR, 'fallen', 'cellar', 'pit-back'], pixelized('court-near', near, COLOURS))
    second = saved(out, [*LIVING_THINGS, 'blossoms'], pixelized('court-life', living, LIVING_COLOURS))
    third = saved(out, ['keeper-lion'], pixelized('court-lion', [largest_of(paintings[LION[0]], *LION[1:])], LION_COLOURS))
    print(first, 'colours near,', third, 'on the lion,', second, 'on the living things')
