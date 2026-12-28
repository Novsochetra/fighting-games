"""The forest giant at the end of the heart's court, cut from ChatGPT's chatgpt/gate-giant.png: its trunk goes out of the
top of the screen, so the heart's sky ends behind it and the sanctuary's starts there (`cutAt` in
src/data/backdrops/banteay-chhmar-scene-heart.js), and the two never lie over each other."""
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

from bc_art import MISSION, graded, painting, save, trimmed

# the whole painting's width in game pixels, and the row of the screen its foot stands on: the walk's, and one under it
WIDE, WALK, HIGH = 178, 153, 216
SHADE = {'multiply': (0.86, 0.98, 1.06), 'saturation': 0.72}

# a pixel with fewer than KIN neighbours within NEAR of its colour is a crumb of the painting, not a shape
NEAR, KIN = 40, 2
CANDLES = (66, 92, 94, 118)


def settled(picture, passes=2):
    """without the lone dots a painting leaves when it is made this small: each takes the colour in the middle of those
    round it; the candles, which are small on purpose, stay"""
    pixels = np.asarray(picture).astype(int)
    for _ in range(passes):
        was = pixels.copy()
        for y in range(1, picture.height - 1):
            for x in range(1, picture.width - 1):
                if not was[y, x, 3] or (CANDLES[0] <= x < CANDLES[2] and CANDLES[1] <= y < CANDLES[3]):
                    continue
                round_it = np.delete(was[y - 1:y + 2, x - 1:x + 2].reshape(9, 4), 4, axis=0)
                round_it = round_it[round_it[:, 3] > 0][:, :3]
                if (np.linalg.norm(round_it - was[y, x, :3], axis=1) < NEAR).sum() < KIN:
                    middle = np.linalg.norm(round_it[:, None] - round_it[None], axis=2).sum(axis=1).argmin()
                    pixels[y, x, :3] = round_it[middle]

    return Image.fromarray(pixels.astype(np.uint8))


if __name__ == '__main__':
    with tempfile.TemporaryDirectory() as folder:
        cut = Path(folder) / 'gate-giant-calm5.png'
        whole = Image.open(MISSION / 'chatgpt/gate-giant.png').convert('RGB')
        whole.filter(ImageFilter.MedianFilter(5)).save(cut)
        tree = graded(trimmed(painting(cut, WIDE, 40)), **SHADE)

    out = Image.new('RGBA', (tree.width, HIGH))
    out.alpha_composite(tree.crop((0, tree.height - WALK, tree.width, tree.height)))
    out = settled(out)
    save(out, 'heart-giant.png')
    print(tree.size, out.size, 'the trunk at the top', out.crop((0, 0, out.width, 1)).getchannel('A').getbbox())
