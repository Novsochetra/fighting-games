"""Every painting on its own pixels once, in the cache, and an index of it to look at: sheets of
the paintings with each piece numbered as `pieces(painting(name))` gives them.

    ~/flux3-env/bin/python pb_index.py <folder for the sheets> [workers]
"""
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from PIL import Image, ImageDraw

from pb_art import RAW, labelled, grown, painting
import numpy as np

WHOLE = ('sky', 'mock', 'card', 'fx-boss-light', 'fx-caustics', 'fx-drips', 'fx-flame', 'fx-glints', 'fx-gust', 'fx-light',
         'fx-motes', 'fx-smoke', 'fx-sunrays', 'fx-water', 'pool-body', 'river-body', 'shaft', 'deep-back', 'shrine-back')


def names():
    found = [*(RAW / 'phnom-banan').glob('pb-*_00001_.png'), *(RAW / 'round-2/phnom-banan').glob('pb-*_00001_.png')]

    return sorted(path.name.removeprefix('pb-').removesuffix('_00001_.png') for path in found)


def boxes_of(picture):
    pixels = np.asarray(picture)[..., 3] > 0
    if pixels.all():
        return []

    labels, count = labelled(grown(pixels, 1))
    found = []
    for label in range(1, count + 1):
        ys, xs = np.nonzero((labels == label) & pixels)
        if len(ys) >= 12:
            found.append([int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1])

    return sorted(found)


def look(name):
    keyed = not name.startswith(WHOLE)
    try:
        picture = painting(name, keyed=keyed)
    except Exception as problem:
        return name, {'problem': str(problem)[:200]}

    return name, {'size': picture.size, 'keyed': keyed, 'pieces': boxes_of(picture) if keyed else []}


def drawn(name, entry, width=620):
    picture = painting(name, keyed=entry['keyed'])
    scale = max(1, width // picture.width)
    canvas = Image.new('RGBA', picture.size, (84, 96, 108, 255))
    canvas.alpha_composite(picture)
    canvas = canvas.resize((picture.width * scale, picture.height * scale), Image.NEAREST).convert('RGB')
    pen = ImageDraw.Draw(canvas)
    for i, (left, top, right, bottom) in enumerate(entry['pieces']):
        pen.rectangle([left * scale, top * scale, right * scale - 1, bottom * scale - 1], outline=(255, 240, 90))
        pen.text((left * scale + 2, top * scale + 1), f'{i} {right - left}x{bottom - top}', fill=(255, 255, 255))

    out = Image.new('RGB', (max(canvas.width, 300), canvas.height + 14), (20, 22, 26))
    out.paste(canvas, (0, 14))
    ImageDraw.Draw(out).text((3, 1), f'{name} {picture.width}x{picture.height} at x{scale}', fill=(255, 220, 110))

    return out


if __name__ == '__main__':
    folder = Path(sys.argv[1])
    folder.mkdir(parents=True, exist_ok=True)
    with ProcessPoolExecutor(int(sys.argv[2]) if len(sys.argv) > 2 else 4) as pool:
        index = dict(pool.map(look, names()))

    (folder / 'index.json').write_text(json.dumps(index, indent=0))
    for name, entry in index.items():
        if 'problem' not in entry:
            drawn(name, entry).save(folder / f'{name}.png')
    print(len(index), 'paintings;', [name for name, entry in index.items() if 'problem' in entry])
