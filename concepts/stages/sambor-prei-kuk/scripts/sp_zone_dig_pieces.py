"""The Dig's own pieces, drawn from its kit's earth so they belong to its footings:

dress/dig-prop-log         the cracked-off foot of a footing on one raw log jammed under it, a wedge at its foot
dress/dig-prop-block       that foot alone, as it falls and stays as a step (40 x 32)
dress/dig-prop-log-fallen  the log knocked flat, its wedge beside it
dress/dig-shore            two poles leant into an earth face, lagging boards behind their heads
dress/dig-heap             what came down with him: fresh earth, brick, a broken slab, torn roots
dress/dig-rat              a rat that runs off
dress/dig-drain            an old drain under the floor, water lit in it
dress/dig-pier             a pier of the footing under the store's floor

Run after sp_kits.py dig, and sp_zone_dig_faces.py after it: ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_dig_pieces.py
"""

import numpy as np

from sp_zone_dig_draw import LOG, block, cracked, lay, lit_edges, log, sag, save
from sp_zone_dig_heap import drain, heap, rat

# a prop holds its block this high (22-sambor-prei-kuk-dig.js and timber-props.js); the step it leaves
POST, STEP, CROWN = 40, 32, 7
WEDGE = [(30, 28, 32), (96, 74, 52), (136, 108, 74)]


def wedge(canvas, foot):
    y, x = foot
    for i in range(6):
        for j in range(i // 2 + 1):
            tone = WEDGE[2] if j == 0 else WEDGE[1]
            canvas[y - j, x + i, :3], canvas[y - j, x + i, 3] = tone, 255

    canvas[y, x:x + 6, :3] = WEDGE[0]


def crumbs(canvas, x, top, random):
    for i in range(4):
        y = top + 2 + i * int(random.integers(3, 7))
        if y < canvas.shape[0] - 2:
            canvas[y, x + int(random.integers(-1, 2)), :3] = (122, 98, 72)
            canvas[y, x + int(random.integers(-1, 2)), 3] = 255


def standing(random):
    stone = sag(block((STEP, 40), random, crown=CROWN), 24)
    stone = cracked(stone, (CROWN + 2, 23), random, 14)
    canvas = np.zeros((CROWN + STEP + POST, 48, 4))
    pole, foot = log(48, 7, 58, random)
    lay(canvas, pole, (canvas.shape[0] - pole.shape[0] + 5, 7))
    lay(canvas, stone, (0, 4))
    wedge(canvas, (canvas.shape[0] - 1, 6))
    crumbs(canvas, 36, CROWN + STEP, random)

    return canvas, stone[CROWN:]


def fallen(random):
    pole, _ = log(44, 7, 4, random)
    canvas = np.zeros((pole.shape[0] + 2, 54, 4))
    lay(canvas, pole, (2, 0))
    wedge(canvas, (canvas.shape[0] - 1, 46))

    return canvas


def shore(random):
    """Boards laid up against an earth face, and two raw poles from a wedge on the floor pressed into them."""
    canvas = np.zeros((48, 40, 4))
    for i in range(5):
        tall = int(random.integers(26, 34))
        board = np.zeros((tall, 4, 4))
        board[..., :3], board[..., 3] = LOG[1 + i % 2], 255
        board[:, 0, :3], board[:, -1, :3] = LOG[3], LOG[0]
        board[-1, :, :3] = LOG[0]
        lay(canvas, board, (int(random.integers(0, 5)), 18 + i * 4))

    for start, angle, length in ((2, 52, 44), (8, 60, 40)):
        pole, _ = log(length, 6, angle, random)
        lay(canvas, pole, (canvas.shape[0] - pole.shape[0] + 1, start))

    wedge(canvas, (47, 2))

    return canvas


def main():
    random = np.random.default_rng(61)
    prop, stone = standing(random)
    save(prop, 'dress/dig-prop-log')
    save(stone, 'dress/dig-prop-block')
    save(fallen(random), 'dress/dig-prop-log-fallen')

    # a piece no longer kept, still drawn so that the ones after it come out the same
    cracked(block((20, 26), random, crown=2, bite=4), (3, 12), random, 9)
    save(shore(random), 'dress/dig-shore')
    save(heap(random), 'dress/dig-heap')
    save(rat(), 'dress/dig-rat')
    save(drain(random), 'dress/dig-drain')
    save(block((40, 16), random, bite=0), 'dress/dig-pier')


if __name__ == '__main__':
    main()
