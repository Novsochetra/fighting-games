"""The four boss designs made into pixel art by Pixelize and set into a real picture of the court, to choose from.

    SD_CACHE=~/.cache/ta-prohm-boss PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python designs_in_court.py court.png
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE.parents[1] / 'banteay-srei-28/scripts'))
from sd_art import cleared, trimmed
from sd_one_sheet import pixelized

# how tall each stands, his middle and the row of his feet, in the game's pixels
PLACES = {'a': (122, 292, 171), 'b': (118, 288, 171), 'c': (116, 284, 171), 'd': (114, 288, 171)}


def lone_share(sprite):
    picture = np.asarray(sprite).astype(int)
    solid = picture[..., 3] > 0
    twins = np.zeros(solid.shape, bool)
    for axis in (0, 1):
        for step in (-1, 1):
            twins |= (np.roll(picture, step, axis) == picture).all(-1)

    return (solid & ~twins).sum() / solid.sum()


if __name__ == '__main__':
    court = Image.open(sys.argv[1]).convert('RGBA')
    shots = []
    for name, (tall, middle, feet) in PLACES.items():
        painting = trimmed(cleared(Image.open(HERE / f'chatgpt/design-{name}.png')))
        size = round(painting.width * tall / painting.height), tall
        [sprite] = pixelized(f'design-{name}', [(painting, size)], 24, agent='Ta Prohm boss')
        sprite.save(HERE / f'art/design-{name}.png')
        colours = len(np.unique(np.asarray(sprite)[np.asarray(sprite)[..., 3] > 0], axis=0))
        print(name, size, 'colours', colours, 'lone pixels %.1f%%' % (100 * lone_share(sprite)),
              'alphas', np.unique(np.asarray(sprite)[..., 3]))
        shot = court.copy()
        big = sprite.resize((sprite.width * 2, sprite.height * 2), Image.NEAREST)
        shot.alpha_composite(big, (middle * 2 - sprite.width, feet * 2 - big.height))
        shot.save(HERE / f'shown/court-{name}.png')
        shots.append(shot)
    wide, high = court.size
    sheet = Image.new('RGB', (wide * 2 + 8, high * 2 + 8), (16, 16, 20))
    for i, shot in enumerate(shots):
        sheet.paste(shot.convert('RGB'), (i % 2 * (wide + 8), i // 2 * (high + 8)))
    sheet.save(HERE / 'shown/four-designs.png')
