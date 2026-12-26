"""Hand repairs made in Pixelize, kept so that a cutter that runs again does not lose them.

    np_touch.py take sprites/lake/np-horse.png /tmp/np-horse-mended.png   # lay an edited copy in, remember it
    np_touch.py lay                                                       # after any cutter: put them all back
    np_touch.py check                                                     # which repairs are not in the game now
    np_touch.py lift sprites/lake/np-horse.png                            # take a picture's repairs out again

Paths are under the game's assets/. Each picture's repairs lie in ../touch/ as [x, y, was, now].
"""
import json
import sys

import numpy as np
from PIL import Image

from np_art import GAME, MISSION

TOUCH = MISSION / 'touch'


def note_of(asset):
    return TOUCH / f"{str(asset).removesuffix('.png').replace('/', '__')}.json"


def asset_of(note):
    return f"{note.stem.replace('__', '/')}.png"


def pixels_of(path):
    pixels = np.asarray(Image.open(path).convert('RGBA')).copy()
    pixels[pixels[..., 3] == 0] = 0

    return pixels


def word(pixel):
    return '#' + ''.join(f'{int(part):02x}' for part in pixel)


def colour(text):
    return [int(text[i:i + 2], 16) for i in (1, 3, 5, 7)]


def palette_of(picture):
    flat = picture.getpalette('RGBA')

    return [tuple(flat[i:i + 4]) for i in range(0, len(flat), 4)]


def indexed_again(pixels, picture):
    """An indexed sheet keeps its palette: a repair may only use the colours that are in it."""
    palette = palette_of(picture)
    index_of = {entry: i for i, entry in enumerate(palette) if entry[3]}
    flat = [tuple(int(part) for part in pixel) for pixel in pixels.reshape(-1, 4)]
    strange = {word(pixel) for pixel in flat if pixel[3] and pixel not in index_of}
    if strange:
        sys.exit(f'These colours are not in the sheet, use its own: {sorted(strange)[:12]}')

    through = picture.info.get('transparency', 0)
    cells = np.array([index_of[pixel] if pixel[3] else through for pixel in flat], np.uint8)
    out = Image.fromarray(cells.reshape(pixels.shape[:2]), 'P')
    out.putpalette(picture.getpalette('RGB'))

    return out, {'transparency': through}


def write(pixels, path):
    picture = Image.open(path)
    if picture.mode == 'P':
        out, extra = indexed_again(pixels, picture)
        out.save(path, optimize=True, **extra)
        return

    Image.fromarray(pixels).convert(picture.mode).save(path, optimize=True)


def known(asset):
    note = note_of(asset)
    if not note.exists():
        return {}

    return {(x, y): (was, now) for x, y, was, now in json.loads(note.read_text())['pixels']}


def noted(size, rows):
    """As Prettier writes it, so that a note saved again still passes the check."""
    body = ',\n'.join(f'    {json.dumps(row)}' for row in rows)
    pixels = f'[\n{body}\n  ]' if len(rows) > 1 else json.dumps(rows)

    return f'{{\n  "size": {json.dumps(list(size))},\n  "pixels": {pixels}\n}}\n'


def remember(asset, size, touches):
    TOUCH.mkdir(exist_ok=True)
    rows = [[x, y, was, now] for (x, y), (was, now) in sorted(touches.items()) if was != now]
    note = note_of(asset)
    if not rows:
        note.unlink(missing_ok=True)
        return

    note.write_text(noted(size, rows))


def take(asset, edited):
    path = GAME / asset
    before, after = pixels_of(path), pixels_of(edited)
    if before.shape != after.shape:
        sys.exit(f'{asset} is {before.shape[1]}x{before.shape[0]}, the edit {after.shape[1]}x{after.shape[0]}')

    touches = known(asset)
    changed = np.argwhere((before != after).any(-1))
    for y, x in changed:
        spot = (int(x), int(y))
        was = touches[spot][0] if spot in touches else word(before[y, x])
        touches[spot] = (was, word(after[y, x]))

    write(after, path)
    remember(asset, (before.shape[1], before.shape[0]), touches)
    print(f'{asset}: {len(changed)} pixels changed, {len(touches)} repaired in all')


def lay(asset, backwards=False):
    """Only where the picture still is what the hand saw; the rest is counted, never forced."""
    path = GAME / asset
    pixels = pixels_of(path)
    laid = lost = 0
    for (x, y), (was, now) in known(asset).items():
        old, new = (now, was) if backwards else (was, now)
        inside = y < pixels.shape[0] and x < pixels.shape[1]
        here = word(pixels[y, x]) if inside else None
        if here == new:
            continue

        if here != old:
            lost += 1
            continue

        pixels[y, x] = colour(new)
        laid += 1

    if laid:
        write(pixels, path)

    return laid, lost


def lay_again(assets):
    """For the end of a cutter: the hand's repairs of the pictures it has just saved."""
    for asset in assets:
        if note_of(asset).exists():
            laid, lost = lay(asset)
            print(f'{asset}: {laid} laid' + (f', {lost} NO LONGER FIT: mend by hand' if lost else ''))


def missing(asset):
    pixels = pixels_of(GAME / asset)
    size = pixels.shape

    return sum(y >= size[0] or x >= size[1] or word(pixels[y, x]) != now
               for (x, y), (_, now) in known(asset).items())


def main():
    order, *rest = sys.argv[1:] or ['help']
    notes = sorted(TOUCH.glob('*.json'))
    wanted = rest or [asset_of(note) for note in notes]

    if order == 'take':
        take(rest[0], rest[1])
    elif order == 'lay':
        lay_again(wanted)
    elif order == 'lift':
        lay(rest[0], backwards=True)
        note_of(rest[0]).unlink(missing_ok=True)
    elif order == 'check':
        gone = [asset for asset in wanted if not (GAME / asset).exists()]
        for asset in gone:
            print(f'{asset}: no such picture in the game, move its note away')

        for asset in (one for one in wanted if one not in gone):
            count = missing(asset)
            if count:
                print(f'{asset}: {count} repaired pixels are not in the game')

        print(f'{len(wanted)} repaired pictures looked at')
    else:
        print(__doc__)


if __name__ == '__main__':
    main()
