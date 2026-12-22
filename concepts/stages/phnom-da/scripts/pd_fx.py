"""Phnom Da's light, fire, rain and water: draws every picture of `assets/backdrops/phnom-da/fx/` and
the few layers that go beside that folder, and one contact sheet of all of them.

    ~/flux3-env/bin/python pd_fx.py [part ...] [--sheet out.png]

A part is a module's last name (rush, front, falls, spill, touch, signs, flame, lamps, day,
shimmer, air, smoke); without one it draws all. The flood itself is pd_water.py's: draw it
again after `rush` or `touch`, whose marks it takes. All are drawn here pixel by pixel but the
torch's and the hearth's flame, which are `pd-fx-flame`'s. The other painted sheets failed: solid
pillars for run-off, pipes for a cascade, a net for water light, flat discs for halos.
"""
import sys
from importlib import import_module

from PIL import Image, ImageDraw

from pd_fx_tools import keep_all

PARTS = ['rush', 'front', 'falls', 'spill', 'touch', 'signs', 'flame', 'lamps', 'day', 'shimmer', 'air', 'smoke']
# pictures that are added onto the game's, shown on black in the sheet as they only add light
ADDED = ('halo', 'pool', 'reflect', 'shaft', 'sun', 'water-light', '/glow')


def draw(parts):
    return {part: import_module(f'pd_fx_{part}').build() for part in parts}


def shown(image, width=300, height=150):
    return image.crop((0, 0, min(image.width, width), min(image.height, height)))


def lay_out(found, across):
    """Rows of pictures with their names, first come first laid: [(name, picture, x, y)] and a height."""
    spots, x, y, tall = [], 6, 6, 0
    for name, image in found:
        cut = shown(image)
        room = max(cut.width, len(name) * 2 + 4)
        if x + room > across:
            x, y, tall = 6, y + tall + 12, 0

        spots.append((name, cut, x, y))
        x, tall = x + room + 6, max(tall, cut.height)

    return spots, y + tall + 14


def contact(drawn, path, across=900, scale=3):
    # of a wide strip's frames only the first: the others differ by a pixel here and there
    found = [(name, image) for part in drawn.values() for name, image in part.items()
             if image.width < 200 or not name.endswith(('-1', '-2', '-3'))]
    spots, height = lay_out(found, across)
    canvas = Image.new('RGBA', (across, height), (58, 66, 72, 255))
    for name, image, x, y in spots:
        if name.startswith(ADDED):
            canvas.paste((8, 8, 10, 255), (x, y, x + image.width, y + image.height))

        canvas.alpha_composite(image, (x, y))

    big = canvas.convert('RGB').resize((across * scale, height * scale), Image.NEAREST)
    pen = ImageDraw.Draw(big)
    for name, image, x, y in spots:
        pen.text((x * scale, (y + image.height + 1) * scale), name, fill=(226, 226, 206))

    big.save(path)


def main(words):
    parts = [word for word in words if word in PARTS] or PARTS
    made = draw(parts)
    for part in made.values():
        for name, image in keep_all(part).items():
            print(name, *image.size)

    out = words[words.index('--sheet') + 1] if '--sheet' in words else None
    if out:
        contact(made, out)


if __name__ == '__main__':
    main(sys.argv[1:])
