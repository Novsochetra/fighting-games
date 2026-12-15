"""Bokor's block tiles, `block-<kit>.png`: one seamless tile of each zone's wall, 32 px tall, laid in
world space under every solid cell by the tile drawer (`block-ground.js`).

Everything stands on one grid of 8 px cells, as the drawer lays them: each course is a cell tall
(its mortar row, its lit top row, its face, then its low row), every brick or slab is whole cells
long with its joint on a cell's first column, and the courses run in a half-brick bond. So any edge
of the ground, a walk line, a step, the side of a ledge or an underside, falls where a course or a
joint already starts, and the one tile needs no edge pieces; the drawer borders the wall with a line
of the tile's own mortar wherever it meets open air, on all four sides alike. Every colour is the
zone's own kit's (`kit-<kit>.png`), so each zone keeps the palette it was graded with.

    python3 concepts/stages/bokor/scripts/bk_block_kit.py
"""
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[4]
FOLDER = ROOT / 'apps/web/games/steel-and-dust/assets/backdrops/bokor'
ART = Path(__file__).resolve().parents[1] / 'art'

HEIGHT, CELL = 32, 8
# each zone's stone, in its own kit's colours: how long a brick is, its mortar, its lit top row, the
# low row over its foot (darker than every face, or a brick of that face loses it) and its faces
KITS = {
    'bk-road': {
        'brick': 16,
        'mortar': '#2c434a',
        'top': '#748688',
        'low': '#46565b',
        'faces': ['#627579', '#54666c', '#687b85'],
    },
    'bk-heath': {
        'brick': 16,
        'mortar': '#2d4348',
        'top': '#839598',
        'low': '#54676a',
        'faces': ['#6a7c80', '#5e7075', '#74868a'],
    },
    'bk-terrace': {
        'brick': 32,
        'mortar': '#5c6963',
        'top': '#cad4c3',
        'low': '#92a397',
        'faces': ['#adbaaa', '#a3ae9c', '#b8c5b5'],
    },
    'bk-cellar': {
        'brick': 16,
        'mortar': '#313e41',
        'top': '#76554b',
        'low': '#4b3b3a',
        'faces': ['#684a44', '#60433d', '#6e504a'],
    },
    'bk-roof': {
        'brick': 32,
        'mortar': '#303d3d',
        'top': '#6a7770',
        'low': '#4a534d',
        'faces': ['#5d6863', '#5a615d', '#646e68'],
    },
}


def rgba(colour):
    value = colour.lstrip('#')

    return (int(value[0:2], 16), int(value[2:4], 16), int(value[4:6], 16), 255)


def tile(kit):
    # every other course starts half a brick along; a brick may run over the tile's wrap and keeps
    # its one tone across it, each brick's tone fixed so neighbours seldom match
    brick, faces = kit['brick'], kit['faces']
    width = brick * 2
    out = np.zeros((HEIGHT, width, 4), dtype=np.uint8)
    for course in range(HEIGHT // CELL):
        shift = (course % 2) * (brick // 2)
        for x in range(width):
            along = (x - shift) % width
            face = faces[(course * 2 + along // brick * (1 + course % 2)) % len(faces)]
            column = [kit['mortar'], kit['top']] + [face] * 5 + [kit['low']]
            for row, colour in enumerate(column):
                joint = along % brick == 0
                out[course * CELL + row, x] = rgba(kit['mortar'] if joint else colour)

    return rounded(out)


def rounded(out):
    # each brick's four corners are cut back to the mortar, a pixel each, so it reads rounded
    width = out.shape[1]
    for course in range(HEIGHT // CELL):
        top, foot = course * CELL + 1, course * CELL + CELL - 1
        for x in np.flatnonzero(np.all(out[top, :, :3] == out[0, 0, :3], axis=1)):
            for side in ((x - 1) % width, (x + 1) % width):
                out[top, side] = out[foot, side] = out[course * CELL, 0]

    return out


def checked(name, out):
    kit = np.asarray(Image.open(FOLDER / f'kit-{name}.png').convert('RGBA'))
    palette = {tuple(colour) for colour in kit[kit[..., 3] == 255][:, :3]}
    used = {tuple(colour) for colour in out[out[..., 3] == 255][:, :3]}
    if not used <= palette:
        raise ValueError(f'colours off the {name} palette: {sorted(used - palette)}')

    return out


def bordered(out, columns, rows):
    tiled = np.tile(out, (rows, columns, 1))
    height, width = tiled.shape[:2]
    wall = np.zeros((height + 1, width + 1, 4), dtype=np.uint8)
    wall[:height, :width] = tiled

    mortar = out[0, 0]
    wall[0, :], wall[-1, :], wall[:, 0], wall[:, -1] = mortar, mortar, mortar, mortar

    for top in range(0, height, CELL):
        for x in (1, width - 1):
            wall[top + 1, x] = wall[top + CELL - 1, x] = mortar

    for y, x in ((0, 0), (0, width), (height, 0), (height, width)):
        wall[y, x] = (0, 0, 0, 0)

    return Image.fromarray(wall)


def preview(out):
    gap, width = 8, out.shape[1]
    picture = Image.new('RGBA', (width * 3 + gap * 3, HEIGHT * 2 + gap * 2), rgba('#33303f'))
    picture.alpha_composite(bordered(out, 1, 1), (gap, gap))
    picture.alpha_composite(bordered(out, 2, 2), (width + gap * 2, gap))

    return picture.resize((picture.width * 6, picture.height * 6), Image.NEAREST)


def main():
    for name, kit in KITS.items():
        out = checked(name, tile(kit))
        Image.fromarray(out).save(FOLDER / f'block-{name}.png', optimize=True)
        preview(out).save(ART / f'block-{name}-preview.png', optimize=True)
        print(f'block-{name}.png', out.shape[1], 'x', out.shape[0])


if __name__ == '__main__':
    main()
