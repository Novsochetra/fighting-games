"""The food a hero finds on the road, cut from ChatGPT's chatgpt/food-box.png: the lashed box and the low basket, each
whole and broken, set behind the eight frames of `bc-breakables.png` (`crate`, `lowCrate` in src/data/lake-prop-sets.js)."""
import tempfile
from pathlib import Path

from PIL import Image

from bc_art import GAME, MISSION, painting, trimmed

SHEET = GAME / 'sprites/lake/bc-breakables.png'
FRAME, HIGH, BEFORE = 48, 30, 8
# the box of each in the painting, and how many game pixels wide it is
THINGS = {
    'box': ((60, 230, 313, 500), 29),
    'box-broken': ((440, 330, 715, 500), 33),
    'basket': ((810, 290, 1090, 500), 32),
    'basket-broken': ((1195, 330, 1480, 500), 33),
}


def thing(name, box, wide):
    with tempfile.TemporaryDirectory() as folder:
        cut = Path(folder) / f'food-{name}.png'
        Image.open(MISSION / 'chatgpt/food-box.png').convert('RGB').crop(box).save(cut)
        first = trimmed(painting(cut, 120, 24))

        return trimmed(painting(cut, round(120 * wide / first.width), 24))


if __name__ == '__main__':
    old = Image.open(SHEET).convert('RGBA').crop((0, 0, FRAME * BEFORE, HIGH))
    out = Image.new('RGBA', (FRAME * (BEFORE + len(THINGS)), HIGH))
    out.paste(old, (0, 0))
    for i, (name, (box, wide)) in enumerate(THINGS.items(), BEFORE):
        picture = thing(name, box, wide)
        print(name, picture.size)
        out.alpha_composite(picture, (i * FRAME + (FRAME - picture.width) // 2, HIGH - picture.height))
    out.save(SHEET, optimize=True)
