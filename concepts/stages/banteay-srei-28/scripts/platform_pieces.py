"""The Central Platform's near pieces from their paintings (`chatgpt/platform/`): the temple's stone and the pit's on one sheet
for Pixelize, the buried machine's crown and the signal masts on a second (their ice blue is the zone's one cold light), the
living things on a third. Written to `assets/backdrops/banteay-srei-dawn/dress/plat-*.png`, or to the folder given.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python platform_pieces.py [folder]
"""
import sys
from pathlib import Path

from PIL import Image

from court_pieces import sized
from platform_ground import CUT, inside
from sd_art import BACKDROPS, MISSION, cleared, graded, pieces, trimmed
from sd_one_sheet import pixelized
from way_far import CELL, hazed
from way_pieces import no_plum

PLATFORM, COURT = MISSION / 'chatgpt/platform', MISSION / 'chatgpt/court'
COLOURS, MACHINE_COLOURS, LIVING_COLOURS = 48, 26, 32
AIR = (206, 220, 222)
# the temple stands behind the fight: a little of the morning's air lies on it
TEMPLE = {'multiply': (0.94, 0.98, 0.94), 'saturation': 0.72}
TEMPLE_AIR = 0.34
SLAB = {'multiply': (1.04, 1.1, 1.04), 'saturation': 0.5}
KEEPER = {'multiply': (0.96, 1.0, 0.98), 'saturation': 0.72}
PIT = {'multiply': (0.62, 0.68, 0.68), 'saturation': 0.6}
PIT_BOX, PIT_SIZE = (120, 120, 912, 440), (198, 80)
# the paving the towers stand on, farther off than the way
PAVING = {'multiply': (0.78, 0.83, 0.84), 'saturation': 0.66}
PAVING_SIZE, PAVING_SCALE = (284, 12), 0.62
MACHINE = {'multiply': (1, 1, 1), 'saturation': 0.94}
LIVING = {'multiply': (0.98, 1.0, 0.98), 'saturation': 0.78}

# name: painting, box in it, scale, tone; only the largest thing in the box stays
TEMPLE_PARTS = {
    'tower-great': ('tower-great', (0, 0, 1024, 1536), 0.085), 'tower-side': ('tower-side', (0, 0, 1004, 1566), 0.066),
    'low-hall': ('low-hall', (0, 0, 2062, 763), 0.094), 'terrace': ('terrace', (0, 380, 1536, 740), 0.125),
}
NEAR = {
    'slab': ('slabs', (10, 50, 870, 270), 0.116, SLAB),
    'torn-slabs': ('slabs', (10, 730, 840, 990), 0.075, SLAB), 'stone-large': ('slabs', (890, 830, 1110, 975), 0.075, SLAB),
    'stone-flat': ('slabs', (1140, 890, 1300, 970), 0.075, SLAB),
}
KEEPERS = {'keeper-monkey': (520, 1010), 'keeper-eagle': (1030, 1536)}
KEEPER_SCALE = 0.074
MACHINES = {
    'crown': ('crown', (0, 110, 1891, 750), 0.092), 'mast': ('masts', (40, 0, 400, 1000), 0.104),
    'mast-low': ('masts', (430, 310, 740, 1000), 0.096), 'cable': ('masts', (750, 850, 1530, 1000), 0.09),
}
LIVING_THINGS = {
    'kapok': ('plants', (0, 0, 832, 1012), 0.15), 'branch': ('plants', (866, 20, 1460, 250), 0.14),
    'cotton-a': ('plants', (962, 284, 1056, 348), 0.08), 'cotton-b': ('plants', (1278, 288, 1352, 344), 0.08),
    'straw-high': ('plants', (1280, 350, 1500, 526), 0.1), 'straw-middle': ('plants', (1064, 408, 1260, 524), 0.1),
    'straw-low': ('plants', (888, 440, 1044, 524), 0.1), 'basin': ('plants', (866, 560, 1456, 806), 0.1),
    'dish': ('plants', (812, 846, 1116, 972), 0.06), 'fern-wide': ('plants', (1332, 836, 1516, 964), 0.12),
    'fern-small': ('plants', (1172, 860, 1312, 960), 0.12),
    'egret-bent': ('life', (44, 152, 340, 404), 0.085), 'egret-tall': ('life', (424, 20, 636, 416), 0.085),
    'egret-up': ('life', (708, 32, 1068, 324), 0.085), 'egret-down': ('life', (1104, 168, 1508, 384), 0.085),
    'swallow-up': ('life', (104, 440, 332, 668), 0.05), 'swallow-down': ('life', (464, 508, 716, 700), 0.05),
    'dove-high': ('life', (840, 472, 1060, 660), 0.06), 'dove-low': ('life', (1168, 508, 1396, 656), 0.06),
    'squirrel': ('life', (108, 736, 376, 972), 0.055), 'lizard': ('life', (476, 856, 896, 956), 0.055),
    'butterfly': ('life', (1060, 780, 1208, 920), 0.05), 'butterfly-small': ('life', (1308, 816, 1424, 920), 0.05),
}


def largest_of(picture, box, scale, tone):
    cut = no_plum(cleared(picture).crop(box))
    largest = max(pieces(cut), key=lambda part: part.width * part.height)

    return sized(graded(trimmed(largest), **tone), scale)


def in_the_air(piece):
    picture, size = piece

    return hazed(picture, AIR, TEMPLE_AIR), size


def pit():
    return graded(inside().crop(PIT_BOX), **PIT), PIT_SIZE


def paving():
    slabs = cleared(Image.open(CUT / 'platform-top.png').convert('RGB'))
    slabs = slabs.resize([round(side * PAVING_SCALE) for side in slabs.size], Image.Resampling.NEAREST)
    top = slabs.getchannel('A').getbbox()[1]
    width, height = PAVING_SIZE

    return graded(slabs.crop((0, top, width * CELL, top + height * CELL)), **PAVING), PAVING_SIZE


def saved(out, names, pictures):
    seen = set()
    for name, picture in zip(names, pictures):
        picture = trimmed(picture)
        picture.save(out / f'plat-{name}.png', optimize=True)
        seen |= {colour for _, colour in picture.getcolors(1 << 18) if colour[3]}
        print(name, picture.size)

    return len(seen)


if __name__ == '__main__':
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else BACKDROPS / 'dress'
    out.mkdir(parents=True, exist_ok=True)
    files = ('tower-great', 'tower-side', 'low-hall', 'terrace', 'slabs', 'crown', 'masts', 'plants', 'life')
    paintings = {name: Image.open(PLATFORM / f'{name}.png') for name in files}
    keepers = Image.open(COURT / 'keepers.png')

    stone = [in_the_air(largest_of(paintings[file], box, scale, TEMPLE)) for file, box, scale in TEMPLE_PARTS.values()]
    stone += [largest_of(paintings[file], box, scale, tone) for file, box, scale, tone in NEAR.values()]
    stone += [largest_of(keepers, (left, 0, right, 1024), KEEPER_SCALE, KEEPER) for left, right in KEEPERS.values()]
    stone += [pit(), paving()]
    machines = [largest_of(paintings[file], box, scale, MACHINE) for file, box, scale in MACHINES.values()]
    living = [largest_of(paintings[file], box, scale, LIVING) for file, box, scale in LIVING_THINGS.values()]

    first = saved(out, [*TEMPLE_PARTS, *NEAR, *KEEPERS, 'pit', 'paving'], pixelized('plat-stone', stone, COLOURS))
    second = saved(out, MACHINES, pixelized('plat-machines', machines, MACHINE_COLOURS))
    third = saved(out, LIVING_THINGS, pixelized('plat-life', living, LIVING_COLOURS))
    print(first, 'colours on the stone,', second, 'on the machines,', third, 'on the living things')
