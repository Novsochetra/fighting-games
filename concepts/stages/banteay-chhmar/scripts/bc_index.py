"""Every painting on its own pixels once, in the cache, and an index of it to look at: sheets of
the paintings with each piece numbered as `pieces(painting(name))` gives them.

    ~/flux3-env/bin/python bc_index.py <folder for the sheets> [workers] [name ...]
"""
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from PIL import Image, ImageDraw

from bc_art import RAW, boxed, painting, raw_path

BACK = (84, 96, 108, 255)
# light on black and whole pictures; fx-debris and fx-shadow lie on magenta and are keyed
WHOLE = ('sky', 'mock', 'card', 'fx-', 'wall-army', 'wall-boats', 'wall-daily', 'wall-lokesvara',
         'shaft', 'moat-plane')
ON_MAGENTA = ('fx-debris', 'fx-shadow', 'fx-shadow-r2', 'fx-shadow-r2b')


def names():
    found = [*(RAW / 'banteay-chhmar').glob('bc-*_00001_.png'),
             *(RAW / 'round-2/banteay-chhmar').glob('bc-*_00001_.png')]

    return sorted(path.name.removeprefix('bc-').removesuffix('_00001_.png') for path in found)


def is_keyed(name):
    return name in ON_MAGENTA or not name.startswith(WHOLE)


def look(name):
    keyed = is_keyed(name)
    try:
        picture = painting(name, keyed=keyed)
        painted = Image.open(raw_path(name)).width
    except Exception as problem:
        return name, {'problem': str(problem)[:200]}

    boxes = [list(box) for box, _ in boxed(picture)] if keyed else []
    pixel = round(painted / picture.width, 2)

    return name, {'size': picture.size, 'pixel': pixel, 'keyed': keyed, 'pieces': boxes}


def drawn(name, entry, width=900):
    picture = painting(name, keyed=entry['keyed'])
    scale = max(2, width // picture.width)
    canvas = Image.new('RGBA', picture.size, BACK)
    canvas.alpha_composite(picture)
    canvas = canvas.resize((picture.width * scale, picture.height * scale), Image.NEAREST).convert('RGB')
    pen = ImageDraw.Draw(canvas)
    for i, (left, top, right, bottom) in enumerate(entry['pieces']):
        pen.rectangle([left * scale, top * scale, right * scale - 1, bottom * scale - 1], outline=(255, 240, 90))
        pen.text((left * scale + 2, top * scale + 1), f'{i} {right - left}x{bottom - top}', fill=(255, 255, 255))

    out = Image.new('RGB', (max(canvas.width, 300), canvas.height + 14), (20, 22, 26))
    out.paste(canvas, (0, 14))
    label = f'{name} {picture.width}x{picture.height} (painted pixel {entry["pixel"]}) at x{scale}'
    ImageDraw.Draw(out).text((3, 1), label, fill=(255, 220, 110))

    return out


def main(folder, workers=3, chosen=None):
    folder.mkdir(parents=True, exist_ok=True)
    listed = folder / 'index.json'
    index = json.loads(listed.read_text()) if chosen and listed.exists() else {}
    with ProcessPoolExecutor(workers) as pool:
        index.update(pool.map(look, chosen or names()))

    listed.write_text(json.dumps(index, indent=0, sort_keys=True))
    for name, entry in index.items():
        if 'problem' not in entry and (not chosen or name in chosen):
            drawn(name, entry).save(folder / f'{name}.png')

    print(len(index), 'paintings;', [name for name, entry in index.items() if 'problem' in entry])


if __name__ == '__main__':
    main(Path(sys.argv[1]), int(sys.argv[2]) if len(sys.argv) > 2 else 3, sys.argv[3:])
