"""Puts the pieces that were mended in Pixelize ("Review", then "Fix it") back into the game: each sheet in mended/ is
pieces laid side by side, its .json says which is where. Run it after a script that cuts those pieces again, as
that writes them unmended."""
import json

import numpy as np
from PIL import Image

from bc_art import GAME, MISSION
from bc_sun_terrace import grounded

# its flowers were lost: the first picture is better
KEPT = {'zg-marigold-pot'}
# fronts that go down to the foot of the screen
FRONTS = {'mt-quay', 'sa-terrace', 'sa-ruin'}
# the most colours a piece may have (test/unit/data/banteay-chhmar-dress-eclipse.test.js)
MOST = 40


def same(left, right):
    return left.size == right.size and left.convert('RGBA').tobytes() == right.convert('RGBA').tobytes()


def footed(piece):
    """without the empty rows a mending can leave under it, so the piece stands on its last row"""
    return piece.crop((0, 0, piece.width, piece.getchannel('A').getbbox()[3]))


def fewer(piece):
    """a colour the mending brought in for a few pixels becomes the nearest of those used most"""
    pixels = np.asarray(piece).copy()
    solid = pixels[..., 3] > 0
    colours, spots, counts = np.unique(pixels[solid], axis=0, return_inverse=True, return_counts=True)
    if len(colours) <= MOST:
        return piece

    most = colours[np.argsort(-counts)[:MOST]]
    away = np.abs(colours[:, None, :3].astype(int) - most[None, :, :3].astype(int)).sum(-1)
    pixels[solid] = most[away.argmin(1)][spots.ravel()]

    return Image.fromarray(pixels)


def laid(path, piece, at):
    """a piece that is one frame of a longer sheet goes back to its place `at` in it, every row kept"""
    whole = Image.open(path).convert('RGBA')
    whole.paste(piece, tuple(at))

    return whole


if __name__ == '__main__':
    for layout in sorted((MISSION / 'mended').glob('*.json')):
        sheet = Image.open(layout.with_suffix('.png')).convert('RGBA')
        for name, file, x, y, width, height, *at in json.loads(layout.read_text()):
            path = GAME / file
            # a piece no zone uses is not kept in the game, so its mending has no picture to go back to
            if name in KEPT or not path.exists():
                continue
            piece = sheet.crop((x, y, x + width, y + height))
            whole = grounded(piece) if name in FRONTS else footed(piece)
            mended = laid(path, piece, at) if at else fewer(whole)
            if not same(Image.open(path), mended):
                mended.save(path, optimize=True)
                print('mended', name, len(mended.getcolors(4096)) - 1, 'colours')
