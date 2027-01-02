"""The Pressure King's sheet, assets/sprites/enemies/pressureKing.png, and his loose pieces, assets/sprites/fx/king*.png,
from the finished cuts in art/king/. Nothing is drawn, scaled or turned: each pose is stood whole in its cell.

    TS_GAME=<worktree>/apps/web/games/steel-and-dust-2 PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python ts_king_sheet.py
    python3 tools/pack_enemy_sheets.py pressureKing     # in that worktree: the packed sheet and its atlas

One pixel of the sheet is one of the game's. The soles stand on one line; across, a pose is stood where its planted feet
lie nearest to those he rests on and its round window nearest to the middle, the feet counting double. What is measured is
printed as the table of src/data/enemies/pressure-king-spots.js.
"""
import json
import os
from pathlib import Path

import numpy as np
from PIL import Image

from ts_art import MISSION

GAME = Path(os.environ.get('TS_GAME', MISSION.parents[2] / 'apps/web/games/steel-and-dust-2')) / 'assets'
ART = MISSION / 'art/king'
CELL, FEET = (240, 168), (120, 162)
SOLE = 4

# the row's strips, as src/data/enemies/pressure-king-sheets.js names them
ROWS = {
    'idle': ('rest', 'breath'), 'walk': ('step-b', 'step-a'), 'harpoon': ('aim', 'fired'), 'claw': ('claw-up', 'claw-down'),
    'drill': ('ready', 'run', 'stuck'), 'bombs': ('bombs',), 'pressure': ('pressure',), 'hurt': ('struck',), 'ko': ('struck', 'beaten'),
    'asleep': ('asleep',),
}
# which of a pose's soles is which of his feet, left to right; a claw or a drill on the floor is no foot
FEET_OF = {
    'step-a': ('heel', 'back'), 'step-b': ('under',), 'claw-down': (None, 'back'), 'run': ('front',), 'stuck': (None, 'front', 'back'),
    'struck': ('back',), 'beaten': (None, 'front', 'back', None), 'asleep': ('under',),
}
# by eye, from the top left of the cut: his window and the lamp in his belly, each then measured, and what else a move needs
ABOUT = {
    'rest': {'window': (95, 48), 'belly': (98, 81)}, 'breath': {'window': (94, 48), 'belly': (95, 82)},
    'step-a': {'window': (94, 49), 'belly': (97, 85)}, 'step-b': {'window': (91, 49), 'belly': (93, 84)},
    'aim': {'window': (98, 44), 'belly': (92, 78), 'lamp': (64, 30), 'tip': (0, 31)},
    'fired': {'window': (95, 53), 'belly': (103, 85), 'lamp': (55, 54), 'muzzle': (4, 54)},
    'claw-up': {'window': (102, 75), 'belly': (108, 112), 'claw': (170, 24)},
    'claw-down': {'window': (86, 55), 'belly': (106, 93), 'claw': (46, 121)},
    'ready': {'window': (93, 50), 'belly': (99, 80), 'lamp': (56, 73), 'tip': (0, 76)},
    'run': {'window': (82, 51), 'belly': (95, 82), 'lamp': (53, 72), 'tip': (0, 79)},
    'stuck': {'window': (89, 57), 'belly': (92, 97), 'lamp': (38, 91), 'tip': (2, 135)},
    'bombs': {'window': (90, 57), 'belly': (96, 92), 'box': (65, 19)},
    'pressure': {'window': (92, 64), 'belly': (96, 99), 'valve': (122, 4), 'valve2': (145, 8)},
    'struck': {'window': (114, 41), 'belly': (107, 87)},
    'beaten': {'window': (99, 68)}, 'asleep': {'window': (69, 67)},
}
LAMPS = ('belly', 'lamp')
PLATE = 112
# the heel comes down in front of where the whole foot will lie, and one foot alone stands under him: neither places a pose
PLACING = ('front', 'back')

STRIPS = {
    'kingHarpoon': ('harpoon',), 'kingCable': ('cable',), 'kingBomb': ('bomb-1', 'bomb-2', 'bomb-3', 'bomb-hot'),
    'kingPilot': ('pilot-looks', 'pilot-runs-1', 'pilot-runs-2', 'pilot-fist'), 'kingBubble': ('pilot-bubble',),
    'kingPlate': ('plate-1', 'plate-2', 'plate-3', 'plate-4', 'plate-5', 'pipe'), 'kingMoss': ('moss',),
}
STOOD = ('kingPilot',)


def opened(name):
    return Image.open(ART / f'{name}.png').convert('RGBA')


def runs(row):
    """the soles on the floor, each as (first, last) column"""
    steps = np.flatnonzero(np.diff(np.concatenate(([0], row.astype(int), [0]))))

    return [(int(first), int(last) - 1) for first, last in zip(steps[::2], steps[1::2])]


def window_of(pixels, about):
    """the middle of the round window: of all rings near `about`, the one with the lightest rim round the darkest edge"""
    light = pixels[..., :3].mean(-1) > PLATE
    down, across = np.mgrid[:light.shape[0], :light.shape[1]]
    best = (-9, 0, 0)
    for far in range(16, 21):
        for y in range(about[1] - 6, about[1] + 7):
            for x in range(about[0] - 6, about[0] + 7):
                away = np.hypot(down - y, across - x)
                rim, glass = (away >= far) & (away < far + 3), (away >= far - 4) & (away < far - 1)
                best = max(best, (light[rim].mean() - light[glass].mean(), x, y))

    return best[1:]


def lamp_of(pixels, about):
    """the middle of what burns orange within a lamp's width of `about`"""
    red, _, blue, solid = (pixels[..., i].astype(int) for i in range(4))
    hot = (solid > 0) & (red > 170) & (red - blue > 90)
    down, across = np.nonzero(hot)
    near = np.hypot(down - about[1], across - about[0]) < 8

    return round(across[near].mean()), round(down[near].mean())


def measured(name):
    pixels = np.asarray(opened(name))
    soles = runs((pixels[-SOLE:, :, 3] > 0).any(0))
    feet = {foot: sum(sole) / 2 for foot, sole in zip(FEET_OF.get(name, ('front', 'back')), soles) if foot}
    spots = dict(ABOUT[name])
    spots['window'] = window_of(pixels, spots['window'])
    spots |= {lamp: lamp_of(pixels, spots[lamp]) for lamp in LAMPS if lamp in spots}

    return {'size': pixels.shape[:2], 'spots': spots, 'feet': feet}


def middles(poses):
    """the column of each pose that stands on the cell's middle"""
    rest = poses['rest']
    found = {}
    for name, pose in poses.items():
        wanted = [pose['spots']['window'][0]]
        for foot in PLACING:
            if foot in pose['feet'] and name not in ('run', 'step-a'):
                wanted += [pose['feet'][foot] - rest['feet'][foot] + rest['spots']['window'][0]] * 2
        found[name] = round(sum(wanted) / len(wanted))

    return found


def write_sheet():
    poses = {name: measured(name) for name in sorted({name for row in ROWS.values() for name in row})}
    middle = middles(poses)
    sheet = Image.new('RGBA', (CELL[0] * max(map(len, ROWS.values())), CELL[1] * len(ROWS)))
    for y, row in enumerate(ROWS.values()):
        for x, name in enumerate(row):
            picture = opened(name)
            left, top = FEET[0] - middle[name], FEET[1] - picture.height
            assert min(left, top, CELL[0] - left - picture.width) >= 1, (name, left, top, picture.size)
            sheet.alpha_composite(picture, (x * CELL[0] + left, y * CELL[1] + top))

    sheet.save(GAME / 'sprites/enemies/pressureKing.png', optimize=True)
    print(sheet.size, len(np.unique(np.asarray(sheet).reshape(-1, 4), axis=0)) - 1, 'colours')
    for name, pose in poses.items():
        tall = pose['size'][0]
        spot = {key: [int(x) - middle[name], int(y) - tall] for key, (x, y) in pose['spots'].items()}
        feet = {foot: round(at - middle[name], 1) for foot, at in pose['feet'].items()}
        print(f'{name:10s}', json.dumps(spot), 'feet', feet, 'left', -middle[name], 'right', pose['size'][1] - middle[name], 'tall', tall)


def write_pieces():
    """pictures side by side in cells of one size: about their middle, or stood on the cell's last row"""
    for name, parts in STRIPS.items():
        pictures = [opened(part) for part in parts]
        wide, tall = max(picture.width for picture in pictures), max(picture.height for picture in pictures)
        strip = Image.new('RGBA', (wide * len(pictures), tall))
        for at, picture in enumerate(pictures):
            top = tall - picture.height if name in STOOD else (tall - picture.height) // 2
            strip.alpha_composite(picture, (at * wide + (wide - picture.width) // 2, top))
        strip.save(GAME / f'sprites/fx/{name}.png', optimize=True)
        print(name, (wide, tall), len(pictures))


if __name__ == '__main__':
    write_sheet()
    write_pieces()
