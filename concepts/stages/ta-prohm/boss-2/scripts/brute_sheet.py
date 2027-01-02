"""Writes the Siege Brute's sheet, assets/sprites/enemies/siege-brute.png: every pose of art/brute/ stood in a cell of one size by
the middle of his feet. Nothing is drawn. Then `python3 tools/pack_enemy_sheets.py siegeBrute` packs it.

    ~/flux3-env/bin/python brute_sheet.py
"""
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parents[1]
GAME = HERE.parents[3] / 'apps/web/games/steel-and-dust-2/assets'
CELL, FEET = (240, 152), (128, 146)
# each strip's poses, and the column of each that stands on his feet's middle
STRIPS = {
    'idle': [('rest-1', 71), ('rest-2', 70)],
    'walk': [('walk-1', 78), ('walk-2', 76), ('walk-3', 75), ('walk-4', 74)],
    'fist': [('fist-up', 62), ('fist-down', 100)],
    'swing': [('fist-lifts', 69), ('fist-strikes', 108), ('fist-pressed', 96), ('fist-pulled', 90)],
    'stride': [('step-1', 61), ('step-2', 59)],
    'gun': [('gun-aims', 64), ('gun-fires', 58)],
    'ram': [('ready', 93), ('charge', 85)],
    'tank': [('tank', 80)],
    'fall': [('falls', 62)],
    'hot': [('hot', 68)],
    'hurt': [('struck', 90)],
    'ko': [('kneels', 66), ('dead', 100)],
}


def stood(name, middle):
    pose = Image.open(HERE / f'art/brute/{name}.png').convert('RGBA')
    left, top = FEET[0] - middle, FEET[1] - pose.height
    room = (left, top, CELL[0] - left - pose.width)
    assert min(room) >= 1, (name, pose.size, room)
    cell = Image.new('RGBA', CELL)
    cell.alpha_composite(pose, (left, top))

    return cell


def write_sheet():
    sheet = Image.new('RGBA', (CELL[0] * max(map(len, STRIPS.values())), CELL[1] * len(STRIPS)))
    for y, poses in enumerate(STRIPS.values()):
        for x, (name, middle) in enumerate(poses):
            if not (HERE / f'art/brute/{name}.png').exists():
                print('not painted yet:', name)
                continue

            sheet.alpha_composite(stood(name, middle), (x * CELL[0], y * CELL[1]))
    sheet.save(GAME / 'sprites/enemies/siege-brute.png', optimize=True)
    print(sheet.size)


if __name__ == '__main__':
    write_sheet()
