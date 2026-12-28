"""Makes true pixel art of every picture of the mission that is not yet: too many colours, or grain. Run it last, after
the cutters and bc_mended.py: `~/flux3-env/bin/python -B bc_cleaned.py`. The frames of one thing share their colours, so
nothing flickers. Water, light and sparks are left: clear pixels and single ones are what they are made of."""
import re
from collections import defaultdict

import numpy as np
from PIL import Image

from bc_art import BACKDROPS, GAME
from bc_true_pixels import cleaned, measured

FOLDERS = [BACKDROPS, BACKDROPS / 'dress', BACKDROPS / 'decks', BACKDROPS / 'ride']
SPRITES = [*GAME.glob('sprites/boats/bc-*.png'), *GAME.glob('sprites/lake/bc-fence.png'),
           GAME / 'sprites/props/doors/banteay-chhmar.png', GAME / 'sprites/props/doors/banteay-chhmar-out.png']
# a tile kit is half clear where it wears off over the wall behind it
TILES = re.compile(r'^(kit|mat|glow)-')
MOST_LONE, MOST_COLOURS, FEWEST_PIXELS = 0.2, 64, 900
THING_COLOURS, LAYER_COLOURS = 24, 40


def things():
    """the pictures by the thing they show: `sa-fire-bowl-0` to `-3` are one"""
    found = defaultdict(list)
    for file in [*(file for folder in FOLDERS for file in sorted(folder.glob('*.png'))), *SPRITES]:
        if not TILES.match(file.name):
            found[file.parent / re.sub(r'-\d+$', '', file.stem)].append(file)

    return found


def is_painting(picture):
    colours, _, lone = measured(picture)
    pixels = (np.asarray(picture.convert('RGBA'))[..., 3] > 0).sum()

    return pixels >= FEWEST_PIXELS and (lone > MOST_LONE or colours > MOST_COLOURS)


def clean(files):
    pictures = [Image.open(file).convert('RGBA') for file in files]
    if not any(map(is_painting, pictures)):
        return

    tall = max(picture.height for picture in pictures)
    row = Image.new('RGBA', (sum(picture.width for picture in pictures), tall))
    lefts = np.cumsum([0, *(picture.width for picture in pictures)])
    for left, picture in zip(lefts, pictures):
        row.paste(picture, (int(left), 0))

    done = cleaned(row, LAYER_COLOURS if max(row.size) > 330 and len(files) == 1 else THING_COLOURS)
    for left, picture, file in zip(lefts, pictures, files):
        part = done.crop((int(left), 0, int(left) + picture.width, picture.height))
        before, after = measured(picture), measured(part)
        part.save(file, optimize=True)
        print(f'{file.stem}: {before[0]} colours to {after[0]}, {before[2]:.0%} alone to {after[2]:.0%}')


if __name__ == '__main__':
    for group in things().values():
        clean(group)
