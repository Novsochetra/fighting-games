"""The Lion Pair's sheets: `singha.png` (the Roarer, orange lichen) and `singha-moss.png` (the
Watcher, moss), a row of 256 x 160 cells per strip as src/data/enemies/enemy-sprites.js lists them.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_lions.py

It packs the two as tools/pack_enemy_sheets.py packs every sheet, and leaves the other enemies' alone.

The standing lions are puppets cut from `sp-boss-roar` and `sp-boss-watch` (sp_lions_puppet.py), and
the leap is `sp-boss-pounce` bent (sp_lions_leap.py). `sp_lions_view.py` shows the strips large.
"""
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

import sp_lions_poses as poses
from sp_lions_cuts import ROARER, WATCHER
from sp_lions_leap import DROP, LEAP, landed, leap_frame, leap_parts, mossed
from sp_lions_paint import CLEAR, indexed, native, palette_of
from sp_lions_puppet import FEET, Puppet
from sp_lions_shades import calmed, slated
from sp_lions_stone import stone_strip
from sp_lions_strips import frames_of
from sp_lions_tidy import tidied
from sp_lions_warp import CELL

REPO = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(REPO / 'tools'))
from pack_enemy_sheets import ATLAS, PACKED, SHEETS, module_text  # noqa: E402
from sheet_packing import pack_sheet  # noqa: E402

IDS = {'singha': 'singha', 'singha-moss': 'singhaMoss'}
COLORS = 32
EYE = [(255, 206, 72)]
GREYS = [(74, 80, 92), (108, 112, 118), (146, 148, 146), (184, 182, 170), (214, 210, 194)]
# the Watcher has no orange of its own for the garland, nor red for its tongue
FLOWERS = [(236, 127, 19), (196, 80, 30)]
WATCHER_STONE = [(31, 31, 64), (66, 48, 66), (108, 76, 60), (136, 96, 58), (187, 140, 86), (211, 168, 115), (243, 207, 163),
                 (252, 244, 212)]
WATCHER_MOSS = [(24, 36, 30), (45, 62, 38), (53, 71, 37), (59, 78, 37), (104, 112, 45), (120, 124, 56)]


def lions():
    leap = native('pounce', loose=True)

    return {
        'singha': {
            'rig': ROARER, 'leap': leap, 'kept': EYE, 'fits': ['stand', 'leap'],
            # lichen fades to ochre on the statue
            'grown': {(236, 127, 19): (167, 131, 92), (240, 147, 41): (193, 156, 115), (209, 97, 13): (138, 109, 80),
                      (169, 74, 13): (112, 91, 74), (231, 165, 80): (193, 156, 115), (128, 55, 18): (94, 70, 57)},
        },
        'singha-moss': {
            'rig': WATCHER, 'leap': mossed(leap, WATCHER_STONE, WATCHER_MOSS), 'kept': EYE + FLOWERS, 'fits': ['stand'],
            'grown': {(59, 78, 37): (59, 78, 37), (45, 62, 38): (45, 62, 38), (101, 110, 44): (101, 110, 44),
                      (152, 153, 72): (108, 114, 46), (143, 120, 65): (108, 114, 46)},
        },
    }


def palettes_of(lion, stand):
    """The colours it lives in, and with the statue's greys after them the sheet's whole palette."""
    fits = [{'stand': stand, 'leap': lion['leap']}[name] for name in lion['fits']]
    living = palette_of(fits, COLORS - len(GREYS), lion['kept'])

    return living, np.concatenate([living, np.array(GREYS, np.uint8)])


def stone_of(puppet, lion, palette):
    x, y = FEET[0] - lion['rig']['middle'], FEET[1] - lion['rig']['ground']
    garland = [(across + x, down + y) for across, down in lion['rig']['garland']]
    awake, asleep = (tidied(puppet.drawn({'eyes': eyes})) for eyes in ('lit', 'out'))

    return stone_strip(awake, asleep, palette=palette, grown=lion['grown'], garland=garland)


def strips_of(lion):
    stand = native(lion['rig']['painting'])
    living, palette = palettes_of(lion, stand)
    puppet = Puppet(indexed(stand, living), lion['rig'], living)
    leaping = leap_parts(indexed(lion['leap'], living))
    leap, drop = ([leap_frame(leaping, pose, living) for pose in moves] for moves in (LEAP, DROP))

    return palette, {
        'idle': frames_of(puppet, poses.IDLE, loops=True),
        'walk': frames_of(puppet, poses.walk(), loops=True),
        'attack': frames_of(puppet, poses.ATTACK),
        'hurt': frames_of(puppet, poses.HURT),
        'ko': [landed(frame) for frame in frames_of(puppet, poses.KO)],
        'slam': frames_of(puppet, poses.SLAM),
        'pounce': [*frames_of(puppet, poses.POUNCE_IN), *leap, *frames_of(puppet, poses.POUNCE_OUT)],
        'roar': frames_of(puppet, poses.ROAR),
        'stone': stone_of(puppet, lion, palette),
        'dazed': frames_of(puppet, poses.DAZED, loops=True),
        'dive': [*drop, *frames_of(puppet, poses.DIVE_OUT)],
    }


def sheet_of(palette, strips):
    width, height = CELL
    grid = np.full((height * len(strips), width * max(map(len, strips.values()))), CLEAR, np.uint8)
    for row, frames in enumerate(strips.values()):
        for column, frame in enumerate(frames):
            grid[row * height:(row + 1) * height, column * width:(column + 1) * width] = frame

    # the clear colour comes first in the file, as in the other enemy sheets
    image = Image.fromarray(np.where(grid == CLEAR, 0, grid + 1).astype(np.uint8), 'P')
    image.putpalette([0, 0, 0, *slated(calmed(palette)).ravel().tolist()])

    return image


def packed(name):
    file = f'{name}.png'
    atlas, (_, pixels) = pack_sheet(Image.open(Path(SHEETS) / file), *CELL, str(Path(PACKED) / file))
    path = Path(ATLAS) / f'{IDS[name]}.js'
    path.write_text(module_text(file, atlas))
    subprocess.run(['npx', 'prettier', '--write', '--log-level', 'warn', str(path)], cwd=REPO, check=True)

    return pixels * 4 / 2 ** 20


def main():
    for name, lion in lions().items():
        palette, strips = strips_of(lion)
        path = Path(SHEETS) / f'{name}.png'
        sheet_of(palette, strips).save(path, transparency=0, optimize=True)
        print(path.name, {strip: len(frames) for strip, frames in strips.items()}, f'{packed(name):.1f} MB packed')


if __name__ == '__main__':
    main()
