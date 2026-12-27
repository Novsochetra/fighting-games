"""The dry dust of this road, painted by PixelLab (`pixellab/dust`), a pixel to a world pixel (the backdrop's `fx`): what a raider
throws up as he leaps out from behind a cover (`dust-burst` off the road's hay and wood, `-wall` off the great wall's stones, `-stone`,
one low torn heap, in the galleries), what a stone that breaks drives over the floor to both sides (`dust-ring`), and what a gust
drives along the wall (`gust-bank`, and `gust-brown`, only what of it lies on the stone). The lesser `gust-tail` after it is the thin
broken run of grains this road had before (`build/rework/old/fx/gust-low-*`), in the bank's colours.
What stones and heavy feet strike out of a floor: `pk_pixellab_stone_dust.py`.

    ~/flux3-env/bin/python pk_pixellab_dust.py
"""
import numpy as np

from pk_fx_lib import FX
from pk_pixellab_crumbs import crumbling, pieces
from pk_pixellab_strips import coloured, inks, painted
from pk_sheet import picture_of
from pk_wall_painted_cut import lay_on, solid
from pk_wall_painted_old import old
from pk_wall_painted_save import written

# as it was painted, dark to light, and the same in the colours of what it comes off. Their tones lie near each other and near the
# ground's, or the strokes of the dust look like planks and straw
DUST = inks('#4b271b', '#704a34', '#926242', '#b07a52', '#ce9a6a', '#e6c08c')
SAND = inks('#5a402c', '#855c3d', '#a87f54', '#c29a63', '#dcb87e', '#fad296')
HAY = inks('#8f5c31', '#a06a38', '#b07c42', '#c29250', '#d8ad62', '#edcb86')
WALL = inks('#8a5a3c', '#94643f', '#a87048', '#b98454', '#cc9a64', '#dfb37a')
ON_WALL = inks('#53301f', '#704a34', '#8f5f40', '#ad7a52', '#c89662', '#e0b57f')
COPING = inks('#6f4930', '#936441', '#b28152', '#cb9c67', '#dfb67d', '#efcf9a')
HALL = inks('#6f4c38', '#785340', '#80593f', '#896144', '#93694a', '#a2774f')
DUSK = inks('#54382a', '#644331', '#755039', '#845b40', '#946848', '#a67852')


def run(name, *steps):
    return [f'{name}-{step}' for step in steps]


# it is at its highest before the raider comes through it, and has sunk under him when he is over the cover. Then its flakes crumble:
# in how many pictures, and which way they are broken
BURSTS = {
    'dust-burst': (HAY, [*run('burst', 0, 1), *run('road', 2, 3, 4, 5, 6), 'thins-2'], (4, 5)),
    'dust-burst-wall': (WALL, [*run('burst', 0, 1), *run('wall', 2, 3, 4), *run('thins', 0, 2)], (5, 3)),
}
FLAKES, LAST_ONE = 'thins-3', 0.2
# left, top, right, bottom of the canvas. A burst's row 70 is the edge it comes over; what blows lies on the last row
BURST_BOX, LOW_BOX, RING_BOX = (2, 0, 94, 96), (24, 2, 116, 98), (2, 4, 126, 28)
# in the galleries it settles on the lip of the jar he came out of, and what lies beside that falls: pictures, and rows for each. A tone
# darker than it was, so that it does not hang before the dark hall, and half a tone while it is thrown up. The heap was painted on a level
# floor, and the top of a cover may slope: while it is high it ends where a torn cloud ends, so many rows higher
RISING_DUSK, SETTLED_DUSK = DUSK[[0, 1, 2, 3, 4, 4]], DUSK[[1, 1, 2, 3, 4, 5]]
SETTLES, HEAP_LEFT, HEAP_ROW, LIP = ((2, 1), (3, 2), (5, 6), (7, 14), (8, 20)), -2, 8, (27, 65)
TORN_FOOT, FOOT_HIGHER, LAST_HIGH = 'thins-0', 2, 5
# what is still in the sky when the dust under it has sunk goes: a picture, and the first row that stays
LEFT_BEHIND = {'wall-4': 34}
BANK_BOX, LOOP, ON_THE_STONE = (0, 4, 256, 22), 8, 2
# two of its pictures broke off in a straight upright edge: the row their crest is on, and from there down, row by row, where they end now
TORN_ENDS = {3: (9, (60, 47, 55, 51, 58, 53, 60, 50, 46)), 6: (8, (47, 55, 50, 57, 48, 58, 52, 60, 47, 46))}
HEAD_ENDS = 60
# the tail's own colours, dark to light, and the bank's for each; the grains that fly higher than so many rows are left out
GRAINS, TAIL, TAIL_ROWS = inks('#ab8150', '#cda76c', '#e6ca95'), COPING[[2, 3, 4]], 5
# a loose strip more rows up than this looks hung there, and so does what juts out of the crest with so many rows of air under it
LOOSE, AIR = 1, 2
# frame by frame, how much nearer to the middle each side of the ring runs than it was painted, or it hangs past the ends of the ledges
RING_NEARER = (3, 6, 8, 10, 11, 11, 11, 11, 11)
# then its left heap falls apart and what is left of the right one lies in clumps: both were painted for themselves
RING_ENDS, SLIDES_BOX, PUFF_BOX, CLUMPS_FROM = ((1, 4), (2, 5), (3, 6), (5, 7), (6, 8)), (2, 17, 126, 41), (-6, 17, 118, 41), 62


def burst(step, ground):
    piece = coloured(painted(f'dust/{step}', LOW_BOX if step == 'burst-low' else BURST_BOX), DUST, ground)
    piece[:LEFT_BEHIND.get(step, 0)] = 0

    return piece


def closer(both, by):
    """The left and the right half of a picture, each nearer to the middle."""
    if by == 0:
        return both

    middle, left, right = both.shape[1] // 2, np.zeros_like(both), np.zeros_like(both)
    left[:, by:middle + by] = both[:, :middle]
    right[:, middle - by:-by] = both[:, middle:]

    return np.where(solid(left)[..., None], left, right)


def crumbled(name):
    ground, steps, (count, seed) = BURSTS[name]
    flakes = burst(FLAKES, ground)

    return [burst(step, ground) for step in steps] + [crumbling(flakes, seed, number + 1, count + LAST_ONE) for number in range(count)]


def slipped(heap, down):
    out = np.zeros_like(heap)
    for piece, column, row in pieces(heap):
        on_the_lip = LIP[0] < column + piece.shape[1] / 2 < LIP[1]
        lay_on(out, piece, column, row + (0 if on_the_lip else down))

    return out


def torn_foot(heap):
    cloud = solid(burst(TORN_FOOT, DUSK))
    ends = np.where(cloud.any(0), len(cloud) - cloud[::-1].argmax(0), 0)
    heap[np.arange(len(heap))[:, None] >= ends - FOOT_HIGHER] = 0

    return heap


def settling(number, down):
    heap = np.zeros_like(burst('burst-0', DUSK))
    tones = RISING_DUSK if number == SETTLES[0][0] else SETTLED_DUSK
    lay_on(heap, coloured(painted(f'dust/heap-{number}'), DUST, tones), HEAP_LEFT, HEAP_ROW)

    return slipped(torn_foot(heap) if number <= LAST_HIGH else heap, down)


def on_the_jar():
    return [burst('burst-0', DUSK), *(settling(*step) for step in SETTLES)]


def ring_end(slides, puff):
    left = painted(f'dust/slides-{slides}', SLIDES_BOX)
    left[:, CLUMPS_FROM:] = 0
    for clump, column, row in pieces(painted(f'dust/puff-{puff}', PUFF_BOX)):
        if column + clump.shape[1] / 2 >= CLUMPS_FROM:
            lay_on(left, clump, column, row)

    return left


def ring(number):
    torn = number - len(RING_NEARER) + len(RING_ENDS)
    painting = painted(f'dust/ring-{number}', RING_BOX) if torn < 0 else ring_end(*RING_ENDS[torn])

    return closer(coloured(painting, DUST, HALL), RING_NEARER[number])


def lies_low(piece):
    """The dust lies on the ground; what flies loose over it is brought down to it, the lowest first."""
    last, out = len(piece) - 1, np.zeros_like(piece)
    for one, column, row in sorted(pieces(piece), key=lambda found: -found[2] - len(found[0])):
        up = last - (row + len(one) - 1)
        lay_on(out, one, column, row + max(0, up - LOOSE))

    return out


def settled(piece):
    """And what still juts out with only air under it is cut off."""
    out = lies_low(piece)
    out[:, ~solid(out)[len(out) - 1 - AIR:].any(0)] = 0

    return out


def torn(piece, number):
    top, ends = TORN_ENDS.get(number, (0, ()))
    for row, end in enumerate(ends, top):
        piece[row, end:HEAD_ENDS] = 0

    return piece


def bank(ground):
    return [torn(settled(coloured(painted(f'dust/bank-{number}', BANK_BOX), SAND, ground)), number) for number in range(LOOP)]


def tail():
    return [coloured(old(f'fx/gust-low-{number}').astype(float), GRAINS, TAIL)[-TAIL_ROWS:] for number in range(LOOP)]


def saved(name, frames):
    for number, frame in enumerate(frames):
        written(picture_of(frame), FX / f'{name}-{number}.png')

    print(name, len(frames), frames[0].shape[:2], [int(solid(frame).sum()) for frame in frames])


if __name__ == '__main__':
    for name in BURSTS:
        saved(name, crumbled(name))

    saved('dust-burst-stone', on_the_jar())
    saved('dust-ring', [ring(number) for number in range(len(RING_NEARER))])
    saved('gust-bank', bank(COPING))
    saved('gust-tail', tail())
    saved('gust-brown', [frame[-ON_THE_STONE:] for frame in bank(ON_WALL)])
