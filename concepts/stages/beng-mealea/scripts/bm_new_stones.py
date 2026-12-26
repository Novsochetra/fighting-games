"""What the raft goes by on the open moat, off the finished screens `lake-a` and `stones-a`: each stone and stage
a deck of its own (24-beng-mealea-crossing.js), as wide as one lands on it, its foot in the water, and under it
its own reflection off the same screen."""
import numpy as np
from scipy import ndimage

from bm_new_front import front
from bm_new_grade import graded
from bm_new_join import boxed, closer, grown, shorter
from bm_new_sheet import picture, pieces, saved

GAME = 'apps/web/games/steel-and-dust-2/assets/backdrops/beng-mealea/decks'
WATER = 197
MIRROR = 15
# what is as dark or as light as open water by this much is water
STILL = 26
# the held block's first row, how many of its rows the roots of its tree cover, and the light on its bark
BLOCK_FROM, ROOTED = 167, 7
BARK = np.array([0.9, 0.86, 0.8])


def reflected(screen, columns, foot):
    # what the water under a thing shows of it, row by row, and nothing of the open water beside it
    rows = picture(f'{screen}-a')[foot : foot + MIRROR]
    open_water = np.median(rows, axis=1)[:, None]
    shown = np.abs(rows - open_water).sum(axis=2) > STILL
    shown &= ndimage.binary_opening(shown, np.ones((1, 3)))
    part = np.zeros((*rows.shape[:2], 4), int)
    part[shown, :3] = rows[shown]
    part[shown, 3] = 255

    return part[:, slice(*columns)]


def thing(screen, columns, rows):
    # rows: from its highest painted pixel to its foot
    painted = front(screen)
    foot = rows[1]

    return boxed(painted, columns, rows), reflected(screen, columns, foot)


def on(part, mirror):
    return np.concatenate([part, mirror])


def lake():
    stage, wet = thing('lake', (13, 68), (152, 197))
    yield 'stage-48', closer(on(stage, wet), (20, 44), 3)

    block, wet = thing('lake', (85, 136), (175, 197))
    yield 'block-32', closer(on(block, wet), (4, 46), 15)

    column, wet = thing('lake', (149, 188), (128, 197))
    yield 'column-32', closer(on(shorter(column, (20, 64), 23), wet), (6, 32), 3)

    head, wet = thing('lake', (210, 279), (156, 197))
    yield 'head-32', closer(on(shorter(head, (14, 38), 3), wet), (6, 36), 9)


def stones():
    lone, wet = thing('stones', (7, 41), (150, 192))
    yield 'lone-32', shorter(on(lone, wet), (16, 40), 4)

    length, wet = thing('stones', (40, 145), (140, 192))
    yield 'lone-80', grown(closer(closer(on(length, wet), (24, 44), 6), (46, 70), 6), (24, 44), 4)

    tipped, wet = thing('stones', (151, 177), (156, 192))
    yield 'tipped-24', shorter(on(tipped, wet), (14, 34), 6)

    sunk, wet = thing('stones', (200, 267), (175, 192))
    sunk[: 176 - 175] = 0
    slab = closer(closer(on(sunk, wet), (4, 40), 12), (4, 40), 11)
    yield 'sunk-40', grown(slab, (6, 14), 5)


def trap_stage():
    # the slab it stands on is a deck of its own: its legs go down behind that into the water
    deck = boxed(front('stones'), (229, 275), (153, 175))

    deck = closer(deck, (10, 38), 8)

    return np.concatenate([deck, *[deck[-7:]] * 3])


def held():
    # the block no wider than one lands on it, and the sheet's own tree where the painted one stands: the key ate
    # that one's twigs
    part, wet = thing('lake', (296, 371), (105, 197))
    block = on(part, wet)[BLOCK_FROM - 105 :]
    block = closer(block, (0, 26), 16)
    block = closer(block, (block.shape[1] - 26, block.shape[1]), 14)
    tree = graded(pieces('grows-h')[1][2], lambda values: values * BARK)

    # a deck's picture lies with its middle on the deck's own
    rows, columns = tree.shape[:2]
    bare, left = rows - ROOTED, (columns - block.shape[1]) // 2
    # its roots end where the block does
    for wall in (slice(0, left - 2), slice(left + block.shape[1] + 2, columns)):
        tree[bare - 4 :, wall] = 0

    sheet = np.zeros((bare + block.shape[0], columns, 4), int)
    sheet[bare:, left : left + block.shape[1]] = block
    sheet[:rows][tree[..., 3] > 0] = tree[tree[..., 3] > 0]

    return sheet


def main():
    for name, part in (*lake(), *stones(), ('held-32', held()), ('trap-32', trap_stage())):
        saved(part, f'{GAME}/crossing-{name}.png')


if __name__ == '__main__':
    main()
