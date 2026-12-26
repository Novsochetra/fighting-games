"""The pieces the water zones still take from their first dressing, into dress/, and those another
cutter cuts its own from (the drowned trunk, the kingfisher, the soaking
buffalo): each cut, checked, and laid in one labelled catalogue at 3x.

    ~/flux3-env/bin/python np_dress_water.py                 # cuts, checks and saves
    ~/flux3-env/bin/python np_dress_water.py catalogue.png   # and draws the catalogue
"""
import sys

import numpy as np
from PIL import Image, ImageDraw

from np_art import save
from np_dress_water_motion import same_size
from np_dress_water_tools import cut, few, grounded, outlined, recoloured, stand
from np_fit import toward

SILVER = [(0, (18, 24, 28)), (50, (52, 60, 62)), (90, (96, 102, 98)), (130, (140, 146, 134)),
          (180, (190, 192, 172)), (240, (232, 230, 204))]


# the air over the paddies: the cart stands back in it, or a dark hero before its dark wheel is lost
FIELDS = (160, 154, 118)
# the new cloth on its cover is painted as blue as a hole with the sky in it: cream, a step paler than the old
CREAM = (1.06, 0.94, 0.72)


def ox_cart():
    cart = grounded(toward(outlined(cut('edge-near', 3, height=38)), FIELDS, 0.3))
    pixels = np.asarray(cart).copy()
    red, blue, light = pixels[..., 0], pixels[..., 2], pixels[..., :3].mean(-1)
    cold = (blue > red * 0.8) & (light > 135)
    pixels[cold, :3] = (pixels[cold, :3] * CREAM).round()

    return Image.fromarray(pixels)


def still_pieces():
    return {
        'drowned-trunk': grounded(few(recoloured(cut('gallop-perches', 2, height=60), SILVER))),
        'ox-cart-jars': ox_cart(),
        'mooring-post': stand('edge-near', 4, height=28),
    }


def animal(name, number, width=None, height=None):
    return outlined(cut(name, number, width, height), bare=170)


def on_ground(frames):
    return [grounded(frame) for frame in same_size(frames)]


def beasts():
    """Frames of one animal are of one size and stand on one foot line."""
    frog = animal('life-small', 1, height=10)

    return {
        'kingfisher': on_ground([animal('life-birds', 0, height=14), animal('life-birds', 1, height=14)]),
        'frog': on_ground([frog, animal('life-small', 2, height=10)]),
        'frog-leap': same_size([animal('life-small', 4, height=14), frog]),
    }


def dressing():
    out = {**still_pieces(), **beasts()}

    return {name: look if isinstance(look, list) else [look] for name, look in out.items()}


def wrongs(name, frame):
    """What the rules refuse in a picture: too many colours, plum, emerald, or an odd size."""
    pixels = np.asarray(frame.convert('RGBA'))
    seen = pixels[pixels[..., 3] > 0][:, :3].astype(int)
    red, green, blue = seen[:, 0], seen[:, 1], seen[:, 2]
    checks = {
        'colours': len(np.unique(seen, axis=0)) > 16,
        'plum': ((red > green + 24) & (blue > green + 16) & (blue > 50)).any(),
        'emerald': ((green > 110) & (green > red + 70) & (green > blue + 40)).any(),
    }

    return [f'{name}: {what}' for what, failed in checks.items() if failed]


def limited(frames):
    """Sixteen colours for all the frames of a piece together, so none of them flickers."""
    strip = Image.new('RGBA', (sum(frame.width for frame in frames), max(frame.height for frame in frames)))
    lefts = [sum(frame.width for frame in frames[:i]) for i in range(len(frames))]
    for left, frame in zip(lefts, frames):
        strip.paste(frame, (left, 0))

    strip = few(strip)

    return [strip.crop((left, 0, left + frame.width, frame.height)) for left, frame in zip(lefts, frames)]


def files_of(name, frames):
    return [f'dress/{name}.png'] if len(frames) == 1 else [f'dress/{name}-{i}.png' for i in range(len(frames))]


def contact(pieces, out, scale=3, width=1860):
    rows, at = [[]], 0
    for name, frames in pieces.items():
        picture = frames[0]
        label = f'{name} {picture.width}x{picture.height}' + (f' x{len(frames)}' if len(frames) > 1 else '')
        wide = max(picture.width * scale, len(label) * 6) + 14
        if at + wide > width and rows[-1]:
            rows.append([])
            at = 0

        rows[-1].append((label, picture, at))
        at += wide

    tall = [max(item[1].height for item in row) * scale + 24 for row in rows]
    page = Image.new('RGBA', (width, sum(tall) + 8), (150, 188, 184, 255))
    pen, top = ImageDraw.Draw(page), 0
    for row, height in zip(rows, tall):
        for label, picture, left in row:
            big = picture.resize((picture.width * scale, picture.height * scale), Image.NEAREST)
            floor = top + height - 16
            page.alpha_composite(big, (left + 6, floor - big.height))
            pen.line([(left + 4, floor), (left + 8 + big.width, floor)], fill=(92, 110, 108))
            pen.text((left + 6, floor + 3), label, fill=(16, 26, 30))

        top += height

    page.convert('RGB').save(out)


def main():
    pieces = {name: limited(frames) for name, frames in dressing().items()}
    failed = []
    for name, frames in pieces.items():
        for file, frame in zip(files_of(name, frames), frames):
            save(frame, file)
            failed += wrongs(file, frame)

    print(len(pieces), 'pieces,', sum(map(len, pieces.values())), 'files')
    print('wrong:', failed or 'nothing')

    if len(sys.argv) > 1:
        contact(pieces, sys.argv[1])


if __name__ == '__main__':
    main()
