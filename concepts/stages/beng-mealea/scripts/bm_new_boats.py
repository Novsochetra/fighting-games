"""The raiders' two dugouts with their wrecks, the balk that drifts down, and the ferry's two landings, out of
ChatGPT's sheet `boats-h` and the finished screen `stones-a`, in the frames the game has for them
(boats.js, beng-mealea-sprites.js)."""
import numpy as np

from bm_new_front import front
from bm_new_grade import graded
from bm_new_join import boxed, closer, grown
from bm_new_sheet import pieces, saved, smaller

SPRITES = 'apps/web/games/steel-and-dust-2/assets/sprites'
LIGHT = np.array([0.94, 0.93, 0.92])
SHARE = 0.72
# the row of a dugout's inner edge, on which they stand: as painted, and in its frame
EDGE, DECK = 28, 34
BOAT, WRECK, LOG = (67, 92), (30, 96), (24, 72)
NEAR, FAR, FLOOR = (132, 119), (132, 97), 96


def framed(size, *laid):
    sheet = np.zeros((*size, 4), int)
    for part, left, top in laid:
        part = part[max(0, -top) :]
        spot = sheet[max(0, top) :, left:][: part.shape[0], : part.shape[1]]
        part = part[: spot.shape[0], : spot.shape[1]]
        spot[part[..., 3] > 0] = part[part[..., 3] > 0]

    return sheet


def dugout(part):
    # shorter between its pole and its load
    small = smaller(part, SHARE)
    small = closer(closer(small, (20, 60), 14), (18, 60), small.shape[1] - 14 - BOAT[1])

    return framed(BOAT, (small, 0, DECK - round(EDGE * SHARE)))


def wreck(part):
    small = smaller(part[14:], SHARE)

    return framed(WRECK, (small, (WRECK[1] - small.shape[1]) // 2, WRECK[0] - small.shape[0] - 2))


def near(post, lamp):
    tall = grown(closer(post, (4, 16), 4), (24, 36), 6)
    lamp = smaller(lamp, 0.55)

    return framed(NEAR, (tall, 103, FLOOR - tall.shape[0]), (lamp, 84, FLOOR - lamp.shape[0]))


def far():
    stage = boxed(front('stones'), (272, 378), (140, 192))
    # the slab before it on the painting is a piece of its own
    stage[:, :1] = 0

    return framed(FAR, (closer(stage, (76, 104), stage.shape[1] - FAR[1]), 0, FLOOR - 36))


def main():
    parts = [graded(part, lambda values: values * LIGHT) for _, _, part in pieces('boats-h')]
    first, second, broken, broken_too, balk, post, _, _, lamp = parts
    for name, whole, halves in (('', first, broken), ('-old', second, broken_too)):
        saved(dugout(whole), f'{SPRITES}/boats/bm-dugout{name}.png')
        saved(wreck(halves), f'{SPRITES}/boats/bm-dugout{name}-wreck.png')

    small = smaller(balk, 0.85)
    saved(framed(LOG, (small, 0, LOG[0] - small.shape[0])), f'{SPRITES}/lake/bm-drift.png')
    saved(near(post, lamp), f'{SPRITES}/lake/bm-stage-near.png')
    saved(far(), f'{SPRITES}/lake/bm-stage-far.png')


if __name__ == '__main__':
    main()
