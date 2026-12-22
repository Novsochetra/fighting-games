"""The second trestle in the Dig's pool (decks/sp-trestle-48-b), as wide and high as the raiders' own and mended since:
its brace goes down the other way with a rail under it in place of the second, one plank has cracked and sags, its right post
stands on a new foot bound to the old, the hoist's spare rope hangs on its beam, and moss has come up out of the water.

Run after sp_decks.py: ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_dig_trestle.py
"""
import numpy as np
from PIL import Image

import sp_art as art
from sp_decks_brace import COOL, FAR, GREY, LIT, NEAR, PALE, POST, RIGHT_POST, SHADE, UNDER, board, put
from sp_rope_coil import coil

DECKS = 'backdrops/sambor-prei-kuk/decks'
PLANKS, BEAM = 5, slice(6, 12)
MOSS = [(104, 110, 74), (76, 88, 64), (50, 66, 58)]
ROPE = [(190, 162, 112), (142, 116, 80), (92, 78, 60)]
# new timber, not yet greyed by the water
FRESH = [(160, 132, 96), (128, 104, 76), (96, 80, 64), (53, 43, 31)]
# the plank that cracked: its columns, and how far each of them has gone down
CRACKED, SAG = slice(21, 32), [0, 0, 1, 1, 2, 3, 2, 2, 1, 1, 0]


def turned_planks(values):
    """The same boards the other way round, so no gap of theirs stands where the first trestle has it."""
    values[:PLANKS] = values[:PLANKS, ::-1]
    sagging = values[:PLANKS, CRACKED].copy()
    values[:PLANKS + 3, CRACKED] = 0
    for i, down in enumerate(SAG):
        column = CRACKED.start + i
        values[down:down + PLANKS, column] = sagging[:, i]
        values[down + PLANKS:PLANKS + 3, column] = (*SHADE, 255)

    middle = CRACKED.start + 5
    for y, x in ((3, middle), (4, middle), (5, middle + 1), (6, middle)):
        put(values, x, y, SHADE)

    for y in range(8, 12):
        put(values, middle - (y > 9), y, LIT if y < 10 else PALE)


def braces(values):
    height, width = values.shape[:2]
    span = (POST + 2, width - RIGHT_POST)
    values[UNDER:, span[0]:span[1]] = 0
    # a rail behind, a little out of level, its left end short of the post
    board(values, (span[0], span[1]), (31, 29), FAR[:2] + FAR[3:5] + FAR[-1:])
    board(values, span, (17, 37), NEAR)
    for x in range(*span):
        for y in range(UNDER, UNDER + 2):
            if values[y, x, 3]:
                values[y, x, :3] = COOL


def new_foot(values):
    """The right post's lower half, sawn out and a fresh one bound on in its place, a finger wider."""
    height, width = values.shape[:2]
    left = width - RIGHT_POST
    values[25:, left:width] = 0
    for y in range(23, height):
        for i in range(9):
            grain = (y * 5 + i * 11) % 13 < 2
            tone = 3 if i == 8 else 2 if i == 7 or grain else 0 if i in (0, 1) else 1
            put(values, left + i, y, FRESH[tone])

    for i in range(9):
        put(values, left + i, 23, FRESH[0])
        put(values, left + i, 22, SHADE)

    for top in (25, 30):
        for x in range(left - 1, left + 10):
            put(values, x, top, ROPE[0] if x % 3 else ROPE[1])
            put(values, x, top + 1, ROPE[1] if x % 3 else ROPE[2])
            put(values, x, top + 2, SHADE)


def spare_rope(values):
    hung = coil(13, 21, ROPE, SHADE)
    for y, x in zip(*np.nonzero(hung[..., 3])):
        put(values, 10 + x, BEAM.start - 1 + y, hung[y, x, :3])


def mossed(values, random):
    """Up both posts from the water, and over the boards at the wet end in runs, a strand of it hanging here and there."""
    height, width = values.shape[:2]
    for x in range(width):
        if values[height - 4, x, 3]:
            for y in range(height - 3 - int(random.integers(0, 7)), height):
                if values[y, x, 3] and random.random() < 0.6:
                    put(values, x, y, MOSS[min(2, int(random.integers(0, 2)) + (y > height - 5))])

    x = 33
    while x < width - 1:
        run = int(random.integers(1, 4))
        for i in range(x, min(width - 1, x + run)):
            for y in range(2, 3 + int(random.choice([0, 1, 1, 2, 5]))):
                put(values, i, y, MOSS[0 if y < 3 else 1 if y < 5 else 2])

        x += run + int(random.integers(2, 5))


def trestle():
    values = np.asarray(Image.open(art.GAME / DECKS / 'sp-trestle-48.png').convert('RGBA')).copy()
    turned_planks(values)
    braces(values)
    new_foot(values)
    spare_rope(values)
    mossed(values, np.random.default_rng(31))

    return Image.fromarray(values, 'RGBA')


if __name__ == '__main__':
    art.save(trestle(), f'{DECKS}/sp-trestle-48-b.png')
