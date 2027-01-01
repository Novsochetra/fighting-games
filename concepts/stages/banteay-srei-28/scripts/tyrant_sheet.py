"""Writes the Signal Tyrant's sheet, assets/sprites/enemies/tyrant.png, and his effects, assets/sprites/fx/tyrant*.png, from
ChatGPT's paintings (chatgpt/boss/tyrant-*.png): every pose on the game's pixels (tyrant_poses.py), stood in its cell by the
light in his chest. Nothing is drawn. Then `python3 tools/pack_enemy_sheets.py tyrant` packs the sheet and its atlas."""
import numpy as np
from PIL import Image

from sd_art import GAME, MISSION, cleared, trimmed
from sd_one_sheet import pixelized
from tyrant_poses import INKS, poses, toned

CELL, FEET = (336, 268), (174, 262)
# how far behind the light in his chest the middle of his feet is
BEHIND = 11
# (painting, which of its two): about where the light in his chest is, and how far behind it his feet are, if not BEHIND
POSES = {
    'idle': [((1, 0), 130), ((1, 1), 123)],
    'walk': [((2, 0), 124), ((2, 1), 122), ((13, 0), 124), ((13, 1), 122)],
    'shot': [((4, 0), 91, 4), ((4, 1), 156)],
    'rake': [((9, 0), 114), ((5, 0), 123), ((9, 1), 115), ((5, 1), 122)],
    'leap': [((14, 0), 47, 21), ((6, 1), 131), ((10, 0), 98), ((10, 1), 117)],
    'signal': [((7, 0), 134), ((7, 1), 144), ((11, 0), 98)],
    'rest': [((8, 0), 129, 20), ((11, 1), 123)],
    'hurt': [((8, 1), 134)],
    'ko': [((12, 0), 111, 18), ((12, 1), 128, 38)],
}
# with his light out there is none to find
DARK = {(12, 1)}
NEAR = 16
PAINTED = 4
# his effects are this much larger than the painting's own pixels
LARGER = 1.5


def chest_of(picture, about):
    """the column of the light in his chest: the middle of what is lit near `about`, in the middle of him"""
    values = np.asarray(picture).astype(int)
    lit = (values[..., 3] > 0) & (values[..., 2] > 235) & (values[..., 0] < 250)
    tall = picture.height
    _, columns = np.nonzero(lit[tall * 30 // 100:tall * 72 // 100, about - NEAR:about + NEAR])

    return about - NEAR + round(float(np.median(columns)))


def stood(picture, spot, about, behind=BEHIND):
    middle = (about if spot in DARK else chest_of(picture, about)) + behind
    cell = Image.new('RGBA', CELL)
    left, top = FEET[0] - middle, FEET[1] - picture.height
    assert min(left, top, CELL[0] - left - picture.width) >= 0, (spot, picture.size, left, top)
    cell.alpha_composite(picture, (left, top))

    return cell


def write_sheet():
    drawn = poses()
    sheet = Image.new('RGBA', (CELL[0] * max(map(len, POSES.values())), CELL[1] * len(POSES)))
    for y, row in enumerate(POSES.values()):
        for x, (spot, *where) in enumerate(row):
            sheet.alpha_composite(stood(drawn[spot], spot, *where), (x * CELL[0], y * CELL[1]))
    sheet.save(GAME / 'sprites/enemies/tyrant.png', optimize=True)
    print(sheet.size)


def strip(name, pictures, foot=False, head=False):
    """pictures side by side in cells of one size: about their middle, stood on the cell's last row, or from its left edge"""
    wide, tall = max(picture.width for picture in pictures), max(picture.height for picture in pictures)
    out = Image.new('RGBA', (wide * len(pictures), tall))
    for at, picture in enumerate(pictures):
        top = tall - picture.height if foot else (tall - picture.height) // 2
        left = 0 if head else (wide - picture.width) // 2
        out.alpha_composite(picture, (at * wide + left, top))
    out.save(GAME / f'sprites/fx/{name}.png', optimize=True)
    print(name, (wide, tall), len(pictures))


def write_effects():
    painted = cleared(Image.open(MISSION / 'chatgpt/boss/tyrant-fx.png'))
    rows = {'Bolt': (0, 236, 4), 'Burst': (236, 548, 4), 'Wave': (548, 728, 4), 'Knot': (728, 1024, 3)}
    # where each picture of a row begins: between two of them nothing is painted
    cuts = {'Bolt': (0, 340, 704, 1100, 1536), 'Burst': (0, 336, 660, 1080, 1536), 'Wave': (0, 330, 690, 1100, 1536),
            'Knot': (0, 210, 440, 700)}
    parts = [(name, trimmed(painted.crop((left, top, right, foot)))) for name, (top, foot, _) in rows.items()
             for left, right in zip(cuts[name], cuts[name][1:])]

    def size(picture):
        return round(picture.width * LARGER / PAINTED), round(picture.height * LARGER / PAINTED)

    done = pixelized('tyrant-fx', [(toned(picture), size(picture)) for name, picture in parts], INKS)
    for name in rows:
        mine = [trimmed(picture) for (of, _), picture in zip(parts, done) if of == name]
        strip(f'tyrant{name}', mine, foot=name == 'Wave', head=name == 'Bolt')


if __name__ == '__main__':
    write_sheet()
    write_effects()
