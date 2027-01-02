"""The Prism Hunter's cuts laid out as the game's sheets, and where his mirrors hang in each pose, ready to copy.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python pk_hunter_sheet.py

He stands on his hips' column in every pose, so a change of pose never moves him. Each cut is only laid down.
"""
import json

from PIL import Image

from pk_art import GAME
from pk_hunter_cut import OUT

CELL, FEET = (326, 248), (196, 242)
# his soles lie so far under the line he stands on, as every boss's do
SINKS = 2
STRIPS = (
    ('idle', 'rest', 'breath'), ('walk', 'stride', 'pass'), ('leap', 'crouch', 'leap'), ('lance', 'drawn', 'thrust'),
    ('aim', 'opens', 'aim'), ('call', 'call', 'sweep'), ('lunge', 'lunge'), ('kneel', 'kneel'), ('asleep', 'asleep'),
    ('ko', 'beaten'),
)
# the column of his hips in each cut
HIPS = {
    'rest': 105, 'breath': 108, 'stride': 122, 'pass': 110, 'crouch': 95, 'leap': 110, 'drawn': 88, 'thrust': 186,
    'opens': 98, 'aim': 138, 'call': 117, 'sweep': 120, 'lunge': 114, 'kneel': 90, 'asleep': 76, 'beaten': 88,
}
# name: the cell, the spot of it that is laid on a place (None: the middle; or the painted one from the cut's bottom left), cuts
THINGS = {
    'hunterMirrors': ((36, 54), None, ('hanging-1', 'hanging-2', 'hanging-3', 'mirror', 'mirror-turned', 'mirror-edge', 'mirror-cracked')),
    'hunterDart': ((28, 48), 'foot', ('dart',)),
    'hunterPlates': ((84, 42), None, ('plate-1', 'plate-2', 'plate-3')),
}


def cut_of(name):
    return Image.open(OUT / f'{name}.png').convert('RGBA')


def body_sheet():
    width, height = CELL
    most = max(len(poses) for _, *poses in STRIPS)
    sheet = Image.new('RGBA', (width * most, height * len(STRIPS)))
    for row, (_, *poses) in enumerate(STRIPS):
        for column, pose in enumerate(poses):
            cut = cut_of(pose)
            left, top = FEET[0] - HIPS[pose], FEET[1] + SINKS - cut.height
            assert min(left, top, width - left - cut.width, height - top - cut.height) >= 2, pose
            sheet.paste(cut, (column * width + left, row * height + top))

    return sheet


def strip_of(cell, foot, names):
    width, height = cell
    strip = Image.new('RGBA', (width * len(names), height))
    for i, name in enumerate(names):
        cut = cut_of(name)
        down = height - 2 - cut.height if foot else (height - cut.height) // 2
        strip.paste(cut, (i * width + (width - cut.width) // 2, down))

    return strip


def hanging():
    """how far behind his hips and over his soles each mirror hangs, in pixels of the game"""
    spots = json.loads((OUT / 'spots.json').read_text())
    for pose, found in spots.items():
        tall = cut_of(pose).height
        places = [[(x - HIPS[pose]) / 2, (tall - SINKS - y) / 2] for x, y in found]
        print(f'{pose:8s}', places)


if __name__ == '__main__':
    sprites = GAME / 'sprites'
    body_sheet().save(sprites / 'enemies/prismHunter.png', optimize=True)
    for key, (cell, foot, names) in THINGS.items():
        strip_of(cell, foot, names).save(sprites / f'fx/{key}.png', optimize=True)
    hanging()
