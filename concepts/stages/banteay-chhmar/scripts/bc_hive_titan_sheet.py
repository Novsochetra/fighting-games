"""Writes the Hive Titan's sheet, assets/sprites/enemies/hiveTitan.png, from ChatGPT's paintings of his heads and
claws (chatgpt/head-*.png, claws-*.png): each is put onto the game's pixels by Pixelize and laid in its cell
in the colours of his scene (bc_hive_titan_tones.py), nothing drawn. Every head keeps its place on its painting, so the looks change without a jump. Then:
`python3 tools/pack_enemy_sheets.py hiveTitan` for the packed sheet and its atlas."""
import numpy as np
from PIL import Image

from bc_art import GAME, MISSION, painting, trimmed
from bc_hive_titan_tones import FACES_LIGHT, NONE, in_scene

CELL, FEET = (244, 244), (122, 152)
HEAD_WIDE, HAND_WIDE = 232, 248
COLOURS = 48
# the middle of his throat on a painting's pixels, laid on FEET in every cell
THROAT = (116, 146)

HEADS = {
    'idle': ['calm', 'blow', 'breathe'],
    'walk': ['wrath', 'open-1'],
    'attack': ['open-2', 'open-3'],
    'puff': ['full'],
    'hurt': ['stun'],
    'ko': ['off', 'breaking'],
}
# (painting, which of its two, how far right of the middle of the claw its own middle on the floor is)
HANDS = {
    'hang': [(1, 0, 0)],
    'fist': [(1, 1, 4), (2, 0, 4)],
    'palm': [(2, 1, 6)],
    'lean': [(3, 1, 4)],
    'limp': [(4, 0, 6), (4, 1, 6)],
    'wall': [(5, 0, 0), (3, 0, 0), (5, 1, 0)],
}


def source(name):
    return MISSION / 'chatgpt' / f'{name}.png'


def head(name):
    # with his power off no light lies on him
    light_from = NONE if name == 'off' else FACES_LIGHT
    picture = in_scene(painting(source(f'head-{name}'), HEAD_WIDE, COLOURS, 'violet'), light_from)
    cell = Image.new('RGBA', CELL)
    cell.alpha_composite(picture, (FEET[0] - THROAT[0], FEET[1] - THROAT[1]))

    return cell


def halves(picture):
    """the two claws of a painting: apart at the widest clear gap about its middle"""
    clear = ~(np.asarray(picture.getchannel('A')) > 0).any(axis=0)
    wide = picture.width
    runs, start = [], None
    for x in range(wide // 4, wide * 3 // 4):
        if clear[x] and start is None:
            start = x
        if start is not None and not clear[x]:
            runs.append((x - start, (x + start) // 2))
            start = None
    middle = max(runs)[1]

    return [trimmed(picture.crop((0, 0, middle, picture.height))),
            trimmed(picture.crop((middle, 0, wide, picture.height)))]


def without_floor(claw):
    """the painted line of the ground under the driven claw goes: the game has a floor of its own"""
    solid = np.asarray(claw.getchannel('A')) > 0
    foot = claw.height
    while solid[foot - 1].mean() > 0.9:
        foot -= 1

    return trimmed(claw.crop((0, 0, claw.width, foot)))


def hand(number, which, aside):
    claw = without_floor(halves(in_scene(painting(source(f'claws-{number}'), HAND_WIDE, COLOURS, 'violet')))[which])
    cell = Image.new('RGBA', CELL)
    cell.alpha_composite(claw, (FEET[0] - claw.width // 2 + aside, FEET[1] - claw.height))

    return cell


def write_sheet():
    rows = [[head(name) for name in names] for names in HEADS.values()]
    rows += [[hand(*pose) for pose in poses] for poses in HANDS.values()]
    sheet = Image.new('RGBA', (CELL[0] * max(map(len, rows)), CELL[1] * len(rows)))
    for y, row in enumerate(rows):
        for x, cell in enumerate(row):
            sheet.alpha_composite(cell, (x * CELL[0], y * CELL[1]))
    sheet.save(GAME / 'sprites/enemies/hiveTitan.png', optimize=True)

    return sheet


if __name__ == '__main__':
    print(write_sheet().size)
