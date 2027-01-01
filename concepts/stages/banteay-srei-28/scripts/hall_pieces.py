"""The drowned hall's near pieces from their paintings (`chatgpt/hall/`): stone, roots and wood on one sheet for Pixelize, the
buried machine on its own (its ice blue is the zone's one cold light), the living things on a third. Written to
`assets/backdrops/banteay-srei-dawn/dress/hall-*.png`, or to the folder given.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python hall_pieces.py [folder]
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

from court_pieces import dull_rims, sized
from sd_art import BACKDROPS, MISSION, cleared, graded, pieces, trimmed
from sd_one_sheet import pixelized
from way_pieces import no_plum

HALL = MISSION / 'chatgpt/hall'
COLOURS, MACHINE_COLOURS, LIVING_COLOURS = 48, 26, 28
STONE = {'multiply': (0.96, 1.0, 1.02), 'saturation': 0.76}
# the wet laterite was painted as bright as the courts above
WET_RED = {'multiply': (0.76, 0.84, 0.84), 'saturation': 0.46}
WOOD = {'multiply': (0.86, 0.94, 0.94), 'saturation': 0.62}
FALLEN = {'multiply': (0.86, 0.9, 0.88), 'saturation': 0.5}
MACHINE = {'multiply': (1, 1, 1), 'saturation': 0.96}
# its stones were painted yellower than the hall's; the parts of its width they fill
MACHINE_STONES = {'multiply': (0.94, 0.97, 0.94), 'saturation': 0.62}
STONES_TO = (0.4, 0.6)
LIVING = {'multiply': (0.96, 0.98, 0.98), 'saturation': 0.8}

# name: painting, box in it, scale, tone; only the largest thing in the box stays
NEAR = {
    'bridge-long': ('bridge', (0, 280, 1010, 830), 0.25, STONE),
    'bridge-short': ('bridge', (1010, 280, 1536, 830), 0.25, STONE),
    'root-great': ('roots', (0, 0, 704, 1024), 0.15, STONE),
    'root-curtain': ('roots', (702, 30, 1180, 660), 0.13, STONE),
    'root-small': ('roots', (1200, 130, 1500, 520), 0.13, STONE),
    'root-level': ('roots', (700, 720, 1536, 960), 0.16, STONE),
    'drain': ('drains', (600, 90, 860, 660), 0.12, WET_RED),
    'pillar': ('drains', (870, 0, 1230, 1000), 0.17, WET_RED),
    'pillar-broken': ('drains', (1230, 430, 1536, 1000), 0.17, WET_RED),
    'heap': ('drains', (0, 670, 870, 1000), 0.12, FALLEN),
    'pump': ('pump', (0, 0, 606, 520), 0.13, WOOD),
    'walk': ('pump', (600, 180, 1536, 500), 0.12, WOOD),
    'tripod': ('pump', (0, 520, 390, 1000), 0.12, WOOD),
    'barrels': ('pump', (390, 620, 820, 1000), 0.1, WOOD),
    'raft': ('pump', (860, 800, 1536, 970), 0.12, WOOD),
}
# its water is the only pale blue-green thing near by, and would take the moss's colour on a sheet with the others
MOUTH, MOUTH_COLOURS = ('drains', (0, 0, 600, 670), 0.13, WET_RED), 18
LIVING_THINGS = {
    'bats-asleep': ('life', (40, 30, 580, 390), 0.1), 'bat-up': ('life', (630, 60, 1040, 330), 0.055),
    'bat-down': ('life', (1040, 150, 1440, 370), 0.055), 'toad': ('life', (90, 440, 380, 640), 0.06),
    'crab': ('life', (480, 450, 870, 640), 0.05), 'fish-jump': ('life', (60, 680, 470, 985), 0.06),
    'snake': ('life', (460, 810, 1030, 910), 0.06),
    'shelf-wide': ('plants', (30, 50, 370, 260), 0.1), 'shelf-middle': ('plants', (420, 70, 680, 240), 0.1),
    'shelf-small': ('plants', (740, 100, 960, 230), 0.1),
    'mushrooms': ('plants', (1030, 80, 1200, 230), 0.1), 'mushrooms-small': ('plants', (1310, 110, 1440, 230), 0.1),
    'moss-wide': ('plants', (90, 270, 510, 510), 0.12), 'moss-middle': ('plants', (650, 285, 1010, 500), 0.12),
    'moss-small': ('plants', (1130, 280, 1370, 505), 0.12),
    'fern-wide': ('plants', (10, 500, 480, 760), 0.12), 'fern-small': ('plants', (500, 515, 760, 740), 0.12),
    'jar': ('plants', (40, 780, 320, 1000), 0.09), 'candles': ('plants', (380, 770, 680, 985), 0.09),
    'stone-large': ('plants', (725, 815, 940, 975), 0.12), 'stone-middle': ('plants', (950, 855, 1130, 975), 0.12),
    'stone-small': ('plants', (1140, 885, 1280, 960), 0.12),
}
LEAVES = {'leaves-wide': (780, 610, 1206, 684), 'leaves-small': (1270, 625, 1500, 690)}


def largest_of(picture, box, scale, tone):
    cut = no_plum(cleared(picture).crop(box))
    largest = max(pieces(cut), key=lambda part: part.width * part.height)
    if tone is WOOD:
        largest = dull_rims(largest)

    return sized(graded(trimmed(largest), **tone), scale)


def mouth():
    picture, size = largest_of(Image.open(HALL / f'{MOUTH[0]}.png'), *MOUTH[1:])
    pixels = np.asarray(picture).copy()
    painted, _ = largest_of(Image.open(HALL / f'{MOUTH[0]}.png'), *MOUTH[1:3], {})
    first = np.asarray(painted).astype(int)
    water = (first[..., 2] > first[..., 0] + 24) & (first[..., 1] > 90)
    pixels[water] = np.asarray(graded(painted, saturation=0.8))[water]

    return Image.fromarray(pixels), size


def machine():
    """the thing with its cables and the stones they run into"""
    whole = graded(trimmed(cleared(Image.open(HALL / 'machine.png'))), **MACHINE)
    pixels, wet = np.asarray(whole).copy(), np.asarray(graded(whole, **MACHINE_STONES))
    column = np.arange(whole.width)
    stones = (column < whole.width * STONES_TO[0]) | (column > whole.width * STONES_TO[1])
    pixels[:, stones] = wet[:, stones]

    return sized(Image.fromarray(pixels), 0.155)


def saved(out, names, pictures):
    seen = set()
    for name, picture in zip(names, pictures):
        picture = trimmed(picture)
        picture.save(out / f'hall-{name}.png', optimize=True)
        seen |= {colour for _, colour in picture.getcolors(1 << 18) if colour[3]}
        print(name, picture.size)

    return len(seen)


if __name__ == '__main__':
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else BACKDROPS / 'dress'
    out.mkdir(parents=True, exist_ok=True)
    paintings = {name: Image.open(HALL / f'{name}.png') for name in ('bridge', 'roots', 'drains', 'pump', 'life', 'plants')}
    near = [largest_of(paintings[file], box, scale, tone) for file, box, scale, tone in NEAR.values()]
    living = [largest_of(paintings[file], box, scale, LIVING) for file, box, scale in LIVING_THINGS.values()]
    leaves = cleared(paintings['plants'])
    living += [sized(graded(trimmed(leaves.crop(box)), **LIVING), 0.14) for box in LEAVES.values()]

    first = saved(out, NEAR, pixelized('hall-pieces', near, COLOURS))
    second = saved(out, ['machine'], pixelized('hall-machine', [machine()], MACHINE_COLOURS))
    second += saved(out, ['mouth'], pixelized('hall-mouth', [mouth()], MOUTH_COLOURS))
    third = saved(out, [*LIVING_THINGS, *LEAVES], pixelized('hall-life', living, LIVING_COLOURS))
    print(first, 'colours near,', second, 'on the machine and the drain,', third, 'on the living things')
