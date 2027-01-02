"""The poses one after the other in the court: a preview of how he moves, not the fight.

    ~/flux3-env/bin/python move_preview.py court.png
"""
import sys
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parents[1]
FEET = 171
# pose, how long in ms, where the back of his drum is, how high off the floor
WALK = [('walk-1', 0), ('walk-2', -7), ('walk-3', -14), ('walk-4', -21)]
SHOTS = [
    *[('rest-1', 260, 372, 0), ('rest-2', 260, 372, 0)] * 2,
    *[(name, 170, 372 + by, 0) for name, by in WALK],
    ('rest-1', 200, 346, 0), ('fist-up', 620, 340, 0), ('fist-down', 520, 342, 0), ('rest-2', 260, 346, 0),
    ('gun-aims', 560, 346, 0), *[('gun-fires', 80, 346, 0), ('gun-fires', 80, 348, 0)] * 5,
    ('rest-1', 240, 346, 0), ('ready', 600, 348, 0), ('charge', 130, 316, 6), ('charge', 130, 270, 8), ('charge', 130, 224, 4),
    ('hot', 900, 224, 0), ('struck', 300, 232, 0), ('rest-2', 300, 232, 0), ('tank', 600, 232, 0), ('rest-1', 300, 232, 0),
]


def shot(court, name, back, high):
    sprite = Image.open(HERE / f'art/brute/{name}.png')
    big = sprite.resize((sprite.width * 2, sprite.height * 2), Image.NEAREST)
    picture = court.copy()
    picture.paste(big, (back * 2 - big.width, (FEET - high) * 2 - big.height), big)

    return picture.convert('RGB')


if __name__ == '__main__':
    court = Image.open(sys.argv[1]).convert('RGBA')
    frames = [shot(court, name, back, high) for name, _, back, high in SHOTS]
    colours = frames[0].quantize(255, dither=Image.Dither.NONE)
    flat = [frame.quantize(palette=colours, dither=Image.Dither.NONE) for frame in frames]
    flat[0].save(HERE / 'shown/brute-moves.gif', save_all=True, append_images=flat[1:], duration=[one[1] for one in SHOTS], loop=0)
    sheet = Image.new('RGB', (768 * 2, 432 * 2))
    for i, one in enumerate((9, 10, 14, 27)):
        sheet.paste(flat[one].convert('RGB'), (i % 2 * 768, i // 2 * 432))
    sheet.save(HERE / 'shown/brute-in-court.png')
