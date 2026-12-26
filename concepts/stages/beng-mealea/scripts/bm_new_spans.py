"""The old spans of the Rubble Field, out of the causeway's own (`bm-planks-moat`, bm_new_goods.py): the lone one
over the old floor, and the run of two over the sunken court, whose ends stay hanging at their banks."""
import numpy as np
from PIL import Image

from bm_new_goods import GOODS, SPAN, WALK, strip
from bm_new_sheet import saved, trimmed

# the run's cells, and the row it is walked on
RUN, RUN_WALK = (66, 84), 30
BOARD, STUB = 6, 20


def frames():
    sheet = np.asarray(Image.open(f'{GOODS}/bm-planks-moat.png').convert('RGBA')).astype(int)

    return [sheet[:, i * SPAN[0] : (i + 1) * SPAN[0]] for i in range(3)]


def put(cell, part, x, y):
    spot = cell[y : y + part.shape[0], x : x + part.shape[1]]
    solid = part[..., 3] > 0
    spot[solid] = part[solid]


def empty(size):
    return np.zeros((size[1], size[0], 4), int)


def lying(whole, size, floor):
    # its boards on the ground, one end over the other
    boards = trimmed(whole)[:BOARD]
    cell = empty(size)
    put(cell, boards[:, 34:62], 34, floor - BOARD + 1)
    put(cell, boards[:, 2:33], 2, floor - BOARD + 1)
    put(cell, boards[: BOARD - 2, 12:34], 23, max(0, floor - 2 * BOARD + 3))

    return cell


def in_run(frame, lower=0):
    cell = empty(RUN)
    part = trimmed(frame)
    top = int(np.flatnonzero((frame[..., 3] > 0).any(axis=1))[0])
    left = int(np.flatnonzero((frame[..., 3] > 0).any(axis=0))[0])
    put(cell, part, left, RUN_WALK - WALK + top + lower)

    return cell


def hanging(whole, at_left, sway):
    # one board still held by its rope, straight down from the bank
    board = np.rot90(trimmed(whole)[:BOARD, 4 : 4 + STUB])
    cell = empty(RUN)
    put(cell, board, 3 + sway if at_left else RUN[0] - BOARD - 3 - sway, RUN_WALK + 2)

    return cell


def main():
    whole, slack, parted = frames()
    saved(strip([whole, slack, parted, lying(whole, SPAN, WALK)]), f'{GOODS}/bm-planks-field.png')

    cells = []
    for at_left in (True, False):
        cells += [in_run(whole), in_run(slack), in_run(slack, 1), in_run(parted), in_run(parted, 3)]
        cells += [hanging(whole, at_left, sway) for sway in (0, 1, 2)]

    saved(strip([*cells, lying(whole, RUN, RUN_WALK)]), f'{GOODS}/bm-planks-field-run.png')


if __name__ == '__main__':
    main()
