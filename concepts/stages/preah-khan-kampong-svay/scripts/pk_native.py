"""Puts every Krea painting back onto its own pixels with Pixelize, then keys the magenta out at
that size, where no pixel is a blend. Run with the pixelize project's python:
`uv run --project <pixelize> python pk_native.py`. Writes ~/ComfyUI-Shared/output/preah-khan-pixel/
native/<name>.png (as painted) and keyed/<name>.png (clear background), and sizes.json.
"""
import json
import sys
from colorsys import rgb_to_hsv
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from PIL import Image
from pixelize import Colours, Options, pixelize

ROUNDS = Path.home() / 'ComfyUI-Shared/output'
SOURCES = [ROUNDS / 'preah-khan-kampong-svay', ROUNDS / 'round-2/preah-khan-kampong-svay']
OUT = ROUNDS / 'preah-khan-pixel'
ON_BLACK = ('pk-fx-boss-light', 'pk-fx-dust', 'pk-fx-flame', 'pk-fx-light', 'pk-fx-sand', 'pk-fx-sparks', 'pk-fx-water')
WHOLE = ('pk-sky', 'pk-mock', 'pk-card', 'pk-moat-water', 'pk-fall-shaft')
NEAR = 46
# scenes whose fine pixels the tool takes for bigger ones, and the width of their own
WIDTHS = {
    'pk-baray-far': 392,
    'pk-baray-far-r2': 500,
    'pk-baray-far-r2b': 500,
    'pk-card': 340,
    'pk-door-end-tall': 270,
    'pk-fx-dust-wall-b': 286,
    'pk-gallery-mid': 400,
    'pk-road-far': 500,
    'pk-stung': 460,
    'pk-stung-b': 460,
    'pk-stung-r2': 460,
    'pk-stung-r2b': 460,
    'pk-thkol-r2': 466,
    'pk-thkol-r2b': 466,
    'pk-wall-mid': 400,
}


def is_pink(pixel):
    red, green, blue = pixel[:3]
    hue, saturation, value = rgb_to_hsv(red / 255, green / 255, blue / 255)

    return 0.78 < hue < 0.97 and saturation > 0.5 and value > 0.4


def background_of(image):
    pixels = image.load()
    width, height = image.size
    edge = [(x, y) for x in range(width) for y in (0, height - 1)]
    edge += [(x, y) for y in range(height) for x in (0, width - 1)]
    pink = [pixels[spot][:3] for spot in edge if is_pink(pixels[spot])]

    return tuple(sorted(channel)[len(channel) // 2] for channel in zip(*pink)) if pink else None


def key_out(image):
    back = background_of(image)
    if back is None:
        return image

    pixels = image.load()
    near = lambda pixel: is_pink(pixel) and sum((a - b) ** 2 for a, b in zip(pixel[:3], back)) < (NEAR * 1.7) ** 2
    for y in range(image.height):
        for x in range(image.width):
            if near(pixels[x, y]):
                pixels[x, y] = (0, 0, 0, 0)

    return image


def convert(path):
    name = path.name.replace('_00001_.png', '')
    result = pixelize(Image.open(path).convert('RGB'), Options(WIDTHS.get(name), Colours('none', 256)))
    small = result.image.convert('RGBA')
    small.save(OUT / 'native' / f'{name}.png')
    if not name.startswith(ON_BLACK + WHOLE):
        key_out(small).save(OUT / 'keyed' / f'{name}.png')

    return name, {'size': small.size, 'pixel': result.pixel}


def main(only):
    paths = [path for folder in SOURCES for path in sorted(folder.glob('*_00001_.png'))]
    paths = [path for path in paths if not only or any(path.name.startswith(name) for name in only)]
    with ProcessPoolExecutor(8) as pool:
        sizes = dict(pool.map(convert, paths))
    known = OUT / 'sizes.json'
    kept = json.loads(known.read_text()) if known.exists() else {}
    known.write_text(json.dumps({**kept, **sizes}, indent=1))
    for name, found in sizes.items():
        print(name, *found['size'], found['pixel'] and round(found['pixel'], 2))


if __name__ == '__main__':
    main(sys.argv[1:])
