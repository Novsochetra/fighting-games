"""Cliff Road's block tile, `block-bk-road.png`: one seamless 32 x 32 tile of the road's wall, laid in
world space under every solid cell by the tile drawer (`block-ground.js`).

Everything stands on one grid of 8 px cells, as the drawer lays them: each course is a cell tall
(its mortar row, its lit top row, its face, then its low row), every brick is whole cells long with
its joint on a cell's first column, and the courses run in a half-brick bond. So any edge of the
ground, a walk line, a step, the side of a ledge or an underside, falls where a course or a joint
already ends, and the one tile needs no edge pieces; the drawer borders the wall with a line of the
tile's own mortar wherever it meets open air, on all four sides alike. Every colour is the shipped kit's (`kit-bk-road.png`), so the road keeps
the palette its zone was graded with.

    python3 concepts/stages/bokor/scripts/bk_block_kit.py
"""
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[4]
FOLDER = ROOT / 'apps/web/games/steel-and-dust/assets/backdrops/bokor'
PREVIEW = Path(__file__).resolve().parents[1] / 'art/block-bk-road-preview.png'

SIZE, CELL, BRICK = 32, 8, 16
MORTAR = '#2c434a'
TOP, LOW = '#748688', '#46565b'
FACES = ['#627579', '#54666c', '#687b85']


def rgba(colour):
    value = colour.lstrip('#')

    return (int(value[0:2], 16), int(value[2:4], 16), int(value[4:6], 16), 255)


def tile():
    # every other course starts half a brick along; a brick may run over the tile's wrap and keeps
    # its one tone across it, each brick's tone fixed so neighbours seldom match
    out = np.zeros((SIZE, SIZE, 4), dtype=np.uint8)
    for course in range(SIZE // CELL):
        shift = (course % 2) * CELL
        for x in range(SIZE):
            along = (x - shift) % SIZE
            brick = along // BRICK
            face = FACES[(course * 2 + brick * (1 + course % 2)) % len(FACES)]
            column = [MORTAR, TOP] + [face] * 5 + [LOW]
            for row, colour in enumerate(column):
                joint = along % BRICK == 0
                out[course * CELL + row, x] = rgba(MORTAR if joint else colour)

    return rounded(out)


def rounded(out):
    # each brick's four corners are cut back to the mortar, a pixel each, so it reads rounded
    for course in range(SIZE // CELL):
        top, foot = course * CELL + 1, course * CELL + CELL - 1
        for x in np.flatnonzero(np.all(out[top, :, :3] == out[0, 0, :3], axis=1)):
            for side in ((x - 1) % SIZE, (x + 1) % SIZE):
                out[top, side] = out[foot, side] = out[course * CELL, 0]

    return out


def checked(out):
    kit = np.asarray(Image.open(FOLDER / 'kit-bk-road.png').convert('RGBA'))
    palette = {tuple(colour) for colour in kit[kit[..., 3] == 255][:, :3]}
    used = {tuple(colour) for colour in out[..., :3].reshape(-1, 3)}
    if not used <= palette:
        raise ValueError(f'colours off the road palette: {sorted(used - palette)}')

    return out


def bordered(out, columns, rows):
    tiled = np.tile(out, (rows, columns, 1))
    height, width = tiled.shape[:2]
    wall = np.zeros((height + 1, width + 1, 4), dtype=np.uint8)
    wall[:height, :width] = tiled

    mortar = rgba(MORTAR)
    wall[0, :], wall[-1, :], wall[:, 0], wall[:, -1] = mortar, mortar, mortar, mortar

    for top in range(0, height, CELL):
        for x in (1, width - 1):
            wall[top + 1, x] = wall[top + CELL - 1, x] = mortar

    for y, x in ((0, 0), (0, width), (height, 0), (height, width)):
        wall[y, x] = (0, 0, 0, 0)

    return Image.fromarray(wall)


def preview(out):
    gap = 8
    picture = Image.new('RGBA', (SIZE * 3 + gap * 3, SIZE * 2 + gap * 2), rgba('#33303f'))
    picture.alpha_composite(bordered(out, 1, 1), (gap, gap))
    picture.alpha_composite(bordered(out, 2, 2), (SIZE + gap * 2, gap))

    return picture.resize((picture.width * 6, picture.height * 6), Image.NEAREST)


def main():
    out = checked(tile())
    Image.fromarray(out).save(FOLDER / 'block-bk-road.png', optimize=True)
    preview(out).save(PREVIEW, optimize=True)
    print('block-bk-road.png', SIZE, 'x', SIZE)


if __name__ == '__main__':
    main()
