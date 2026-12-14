"""Bokor's cap strips, `cap-<kit>.png`: the one course of moss, cornice or roof tiles the tile drawer
(`block-cap.js`) lays along every top of a zone's wall that meets the air, over its block tile.

A cap is 8 px tall, one cell, and its pieces sit side by side in one picture: a middle 32 px long,
laid in world space like the block tile, then a left end (8 px), a right end and a piece for a lone
column (9 px each: a right side's border lies on the first column past the wall). An end's outer
corner is curved, two pixels round, and its side line runs on into the wall's border under it. The
outline is the block tile's own mortar, and every colour is the zone's kit's. Each cap's preview
(`bk_cap_preview.py`) is written beside the zone's other art.

Heath's cap is two cells tall: under it its grass block (9 px, outlined all round), laid on every
open side of the wall under the grass, so the grass runs down the wall's edges.

    python3 concepts/stages/bokor/scripts/bk_cap_kit.py
"""
import numpy as np
from PIL import Image

from bk_block_kit import ART, CELL, FOLDER, KITS, checked, rgba
from bk_cap_preview import preview

MIDDLE = 32
CLEAR = (0, 0, 0, 0)


def heath(x):
    # grass along the top, moss under it with a flower here and there, dripping over the stone
    flower = {5: '#9c5038', 14: '#8f6745', 23: '#9c5038', 29: '#8f6745'}
    tuft = '#7b8960' if x % 5 == 2 else '#8d9d6d'
    moss = flower.get(x, '#40685c')
    drip = '#40685c' if x % 6 in (1, 2) else '#2c4b54'

    return [tuft, '#628265', moss, '#40685c', '#31585b', drip, '#2c4b54']


def terrace(x):
    # a coping slab of the wall's own stone (its lit top, face and foot), inlaid with a band of the
    # kit's teal mosaic, a pixel tall and two long, a row offset
    check = ['#275458', '#adbaaa'][(x // 2) % 2]
    other = ['#adbaaa', '#275458'][(x // 2) % 2]

    return ['#cad4c3', '#adbaaa', check, other, '#adbaaa', '#a3ae9c', '#92a397']


def roof(x):
    # a lit ridge, then a row of curved tiles a cell wide, now terracotta, now slate
    if x % CELL == 0:
        return ['#c56f4e', '#583036', '#583036', '#583036', '#583036', '#583036', '#583036']

    slate = x // CELL % 4 == 2
    lit, face, shade = ('#5c7886', '#445767', '#354956') if slate else ('#a05f4c', '#924d36', '#714438')
    rim = shade if x % CELL in (1, CELL - 1) else face

    return ['#c56f4e', lit, rim, rim, rim, shade, '#583036']


PAINTERS = {'bk-heath': heath, 'bk-terrace': terrace, 'bk-roof': roof}

# Heath's grass block, laid on every open side of the wall under its grass: a brick overgrown with
# moss, its outline the tile's mortar all round and its corners cut back a pixel like every brick
GRASS = [
    'ooooooooo',
    'oo#####oo',
    'o#=====#o',
    'o===f===o',
    'o=======o',
    'o=-===-=o',
    'o-------o',
    'oo_____oo',
]
GRASS_COLOURS = {'#': '#7b8960', '=': '#40685c', 'f': '#9c5038', '-': '#31585b', '_': '#2c4b54'}


def grass_block(mortar, width):
    out = np.zeros((CELL, width, 4), dtype=np.uint8)
    for row, keys in enumerate(GRASS):
        for column, key in enumerate(keys):
            out[row, column] = mortar if key == 'o' else rgba(GRASS_COLOURS[key])

    return out


def middle(name):
    mortar = rgba(KITS[name]['mortar'])
    out = np.zeros((CELL, MIDDLE, 4), dtype=np.uint8)
    for x in range(MIDDLE):
        out[0, x] = mortar
        for row, colour in enumerate(PAINTERS[name](x), start=1):
            out[row, x] = rgba(colour)

    return out


def ended(piece, mortar, *, left, right):
    # the outer corner rounds off two pixels: the outline steps in along a diagonal
    out = piece.copy()
    last = out.shape[1] - 1
    if left:
        out[2:, 0] = mortar
        out[0, 0] = out[0, 1] = out[1, 0] = CLEAR
        out[1, 1] = mortar

    if right:
        out[2:, last] = mortar
        out[0, last] = out[0, last - 1] = out[1, last] = CLEAR
        out[1, last - 1] = mortar

    return out


def widened(piece):
    # a right end reaches the column past its cell, where a right border lies
    return np.concatenate([piece, piece[:, -1:]], axis=1)


def cap(name):
    mortar = rgba(KITS[name]['mortar'])
    run = middle(name)
    cell = run[:, :CELL]
    pieces = [
        run,
        ended(cell, mortar, left=True, right=False),
        ended(widened(cell), mortar, left=False, right=True),
        ended(widened(cell), mortar, left=True, right=True),
    ]

    strip = np.concatenate(pieces, axis=1)
    if name != 'bk-heath':
        return strip

    return np.concatenate([strip, grass_block(mortar, strip.shape[1])], axis=0)


def main():
    for name in PAINTERS:
        strip = checked(name, cap(name))
        Image.fromarray(strip).save(FOLDER / f'cap-{name}.png', optimize=True)
        preview(name, strip).save(ART / f'cap-{name}-preview.png', optimize=True)
        print(f'cap-{name}.png', strip.shape[1], 'x', strip.shape[0])


if __name__ == '__main__':
    main()
