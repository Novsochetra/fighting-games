"""Pieces sunk into the Cliff Road's body below its walk line, so the retaining wall is not a wall of
identical cobbles (build spec 1, C1 review): pale piers with their caps, square drains with a wet
streak under them, ferns in the joints, rust lichen; and the shelves' stone piers, lit on the left.
"""
import numpy as np
from PIL import Image

from bk_cut import array, fold, picture, resized, sheet_pieces, trimmed
from bk_cells import edged
from ramps import rgb

LICHEN = ['#6e3526', '#94482c', '#b8603a', '#d98a4e']
WET = (22, 39, 46)


def face(index, width):
    found = trimmed(sheet_pieces('bk-tile-road-face', join=3)[index][1])

    return trimmed(resized(found, width / found.width))


TEAL_RIM = '#4e7e7e'


def tall_pier(index, width, height, rim='#bccac6'):
    part = face(index, width)
    out = Image.new('RGBA', (part.width, height))
    out.alpha_composite(part, (0, 0))
    body = part.crop((0, part.height // 3, part.width, part.height))
    for y in range(part.height, height, body.height):
        out.alpha_composite(body, (0, y))

    return lit_left(out, rim)


def lit_left(piece, colour='#bccac6'):
    values = array(piece)
    for y in range(values.shape[0]):
        xs = np.nonzero(values[y, :, 3] > 0)[0]
        if len(xs):
            values[y, xs[0], :3] = rgb(colour)

    return picture(values)


def drain():
    found = trimmed(sheet_pieces('bk-tile-road-arches', join=3)[2][1])
    block = trimmed(resized(found, 16 / found.width))
    out = Image.new('RGBA', (16, block.height + 22))
    for y in range(22):
        alpha = 150 * (1 - y / 22)
        out.putpixel((7, block.height + y), (*WET, int(alpha)))
        out.putpixel((8, block.height + y), (*WET, int(alpha * 0.7)))

    out.alpha_composite(block, (0, 0))

    return out


def lichen(seed=7):
    rng = np.random.default_rng(seed)
    values = np.zeros((6, 10, 4))
    ys, xs = np.ogrid[:6, :10]
    blob = ((xs - 4.5) / 5) ** 2 + ((ys - 2.5) / 3) ** 2 < 1 - rng.random((6, 10)) * 0.35
    shade = rng.integers(0, len(LICHEN), (6, 10))
    for y, x in zip(*np.nonzero(blob)):
        values[y, x, :3], values[y, x, 3] = rgb(LICHEN[shade[y, x]]), 255

    return picture(values)


def wall_stone(piece):
    values = array(piece)
    solid = values[..., 3] > 0
    light = values[..., :3].mean(axis=2)
    cut = np.median(light[solid]) if solid.any() else 0
    values[solid & (light >= cut), :3] = rgb('#74878a')
    values[solid & (light < cut), :3] = rgb('#56686e')
    values[:3][solid[:3]] = (*rgb('#97a8a8'), 255)

    return picture(values)


def flared(piece, extra=2):
    out = Image.new('RGBA', (piece.width + extra, piece.height))
    out.alpha_composite(piece, (extra // 2, 0))
    foot = piece.crop((0, piece.height - 10, piece.width, piece.height)).resize((piece.width + extra, 10))
    out.alpha_composite(foot, (0, piece.height - 10))

    return out


def pieces():
    return {
        'road-buttress': fold(flared(lit_left(wall_stone(tall_pier(0, 14, 112)), '#97a8a8')), 16),
        'road-drain': drain(),
        'road-lichen': lichen(),
        'pier-pale': fold(tall_pier(0, 12, 32), 32),
        # the teal piers' lit edge is a lighter teal, not a pale line that reads as an outline
        'pier-teal': fold(tall_pier(1, 16, 40, TEAL_RIM), 32),
        'pier-teal-tall': fold(tall_pier(1, 16, 64, TEAL_RIM), 32),
    }
