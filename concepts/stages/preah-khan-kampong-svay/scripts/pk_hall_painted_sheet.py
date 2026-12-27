"""Lays the stones of the Fallen Galleries along the whole road as the game does, cuts a sheet of one screen out of them at each
camera, and checks that: no hole on a row the feet stand on, nothing of the ground kit, no joint that is a black lump."""
import json
import subprocess
from functools import cache
from itertools import pairwise
from pathlib import Path

import numpy as np
from PIL import Image

from pk_hall_painted_keep import CAMERA, ROAD, SCREEN, tinted
from pk_sheet import OUT as GAME
from pk_sheet import ROOT, picture_of
from pk_wall_painted_check import pieces_of
from pk_wall_painted_cut import LUMA, lay_on, solid
from pk_wall_painted_save import written
from pk_wall_painted_stones import grown

# the landing, the hall, the split tower, the way to the court, the court, the last tower, the gate
CAMERAS = (0, 123, CAMERA, 443, 599, 735, 876)
SHEETS = ROOT / 'concepts/stages/preah-khan-kampong-svay/build/rework'
LISTS = Path(__file__).with_name('pk_hall_painted_lists.mjs')
SPRITES = GAME.parents[1] / 'sprites' / 'lake'
WATER, END = 196, 1344
# what no list lays: the offset of its first column, and its first row. Of a weak stretch only the first of its three frames
OVER = {'low-roof-west': (381, 103), 'low-roof-east': (591, 119), 'hoist-loaded': (206, 88), 'roof-plug': (192, 56)}
WEAK, FRAME = {'pk-slab': (463, 90), 'pk-slab-b': (543, 106)}, 66
STRETCHES = tuple((first, past, row) for (first, row), (past, _) in pairwise((*ROAD, (END, 0))) if first >= 0)
# walked on: both flat roofs, and all of the road that is not under water
WALKS = ((384, 512, 104), (544, 656, 120), *(walk for walk in STRETCHES if walk[2] < WATER))
# where the ground ends in the air: the first offset, the one past the last, the row of its underside
HOLLOWS = ((32, 96, 144), (128, 176, 168), (192, 224, 168), (704, 864, 152), (1120, 1136, 192), (1136, 1184, 176), (1184, 1200, 192))
# a square so wide and nowhere lighter than this, over the water, is no joint any more
LUMP, NEAR_BLACK = 7, 30
GAP = 25


@cache
def opened(path):
    piece = np.array(Image.open(path).convert('RGBA')).astype(float)
    if tinted(piece).any() and path.is_relative_to(GAME):
        print(f'{path.stem}: magenta or purple')

    return piece


def listed():
    """Both zones' lists as the game reads them: what stands behind, then what lies before the ground."""
    told = subprocess.run(['node', LISTS], capture_output=True, text=True)
    if told.returncode:
        raise SystemExit(f'the lists of the game cannot be read: {told.stderr[:600]}')

    lists = json.loads(told.stdout)
    for name in lists['without']:
        print(f'{name}: in a list, but without a picture or an entry')

    return [[one for one in lists['laid'] if one['behind'] is behind] for behind in (True, False)]


def laid():
    """The stones by themselves, the first drawn first; column 0 is offset 0."""
    on = np.zeros((SCREEN[0], END, 4))
    behind, before = ([(opened(GAME / f'{one["file"]}.png'), one['offset'], one['row']) for one in ones] for ones in listed())
    over = [(opened(GAME / 'gallery' / f'{name}.png'), *at) for name, at in OVER.items()]
    weak = [(opened(SPRITES / f'{name}.png')[:, :FRAME], *at) for name, at in WEAK.items()]
    for piece, first, row in (*behind, *over, *weak, *before):
        lay_on(on, piece, first, row)

    return on


def filled():
    """Where the game fills the ground with the kit's own stone, down to the water."""
    ground = np.zeros((SCREEN[0], END), bool)
    for first, past, row in STRETCHES:
        ground[max(row, 0):WATER, first:past] = True
    for first, past, underside in HOLLOWS:
        ground[underside:, first:past] = False

    return ground


def walked(on, camera):
    for first, past, row in WALKS:
        seen = np.arange(max(first, camera), min(past, camera + SCREEN[1]))
        if row >= 0 and len(seen) and len(holes := seen[~solid(on)[row, seen]]):
            print(f'the walk {first} to {past}, row {row}: {len(holes)} columns open, {holes[0]} to {holes[-1]}')


def covered(on, camera):
    """Under a walk nothing of the ground kit shows but its earth in a gap between two stones."""
    bare = (filled() & ~solid(on))[:, camera:camera + SCREEN[1]]
    for wide, high, column, row in pieces_of(bare):
        if wide * high > GAP:
            print(f'kit shows {wide} x {high} at offset {column + camera}, row {row}')


def without_lumps(on, camera):
    screen = on[:WATER, camera:camera + SCREEN[1]]
    dark = np.pad(solid(screen) & (screen[..., :3] @ LUMA < NEAR_BLACK), LUMP)
    for wide, high, column, row in pieces_of(~grown(~dark, LUMP // 2)):
        first, top = column - LUMP - LUMP // 2, row - LUMP - LUMP // 2
        print(f'black {wide + LUMP - 1} x {high + LUMP - 1} at offset {first + camera} (column {first}), row {top}')


def sheets(cameras):
    on = laid()
    for camera in cameras:
        path = SHEETS / ('galleries-sheet.png' if camera == CAMERA else f'galleries-sheet-{camera:03}.png')
        print(f'-- camera {camera}: {path.name}')
        for check in (walked, covered, without_lumps):
            check(on, camera)
        written(picture_of(on[:, camera:camera + SCREEN[1]]), path)
