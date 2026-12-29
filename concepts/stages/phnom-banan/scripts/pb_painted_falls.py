"""The small waterfalls of the river and the Naga Stair, four moments each, cut out of one painting
(chatgpt/small-falls); the user's Pixelize makes the pixels, in one set of colours.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python pb_painted_falls.py
"""
import numpy as np
from PIL import Image

from pb_art import MISSION, save
from pb_one_sheet import pixelized
from pb_painted_parts import boxes

COLOURS = 14
# the rows of the painting that are used, from the top, and how tall in the game
ROWS = {1: ('mid', 51), 2: ('slim', 39)}


def without_backdrop(picture):
    """water has no outline of its own: the wine red one the painting drew goes with the magenta"""
    values = np.asarray(picture.convert('RGBA')).copy()
    red, green, blue = (values[..., i].astype(int) for i in range(3))
    values[(red > green + 18) & (blue > green + 4)] = 0

    return Image.fromarray(values)


def moments():
    painted = without_backdrop(Image.open(MISSION / 'chatgpt/small-falls.png'))
    found = sorted(boxes(painted, 4000), key=lambda box: box[1] // 200)
    rows = [sorted(found[i:i + 4]) for i in range(0, 12, 4)]
    named = []
    for row, (name, tall) in ROWS.items():
        # every moment is cut alike from the row's own box, so the fall stands still while its water runs
        top, bottom = min(box[1] for box in rows[row]), max(box[3] for box in rows[row])
        wide = max(right - left for left, _, right, _ in rows[row])
        for number, (left, _, right, _) in enumerate(rows[row]):
            middle = (left + right) // 2
            piece = painted.crop((middle - wide // 2, top, middle + wide - wide // 2, bottom))
            named.append((f'{name}-{number}', (piece, (round(wide * tall / (bottom - top)), tall))))

    return named


def build():
    named = moments()
    for (name, _), picture in zip(named, pixelized('small-falls', [part for _, part in named], COLOURS)):
        save(picture, f'fx/pb-fall-{name}.png')
        print(name, picture.size)


if __name__ == '__main__':
    build()
