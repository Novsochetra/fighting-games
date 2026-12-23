"""The landing stages: a post at every column the game stands them on, the bearer on them and short blocks under
it, tied here and there; and the bearer of every other floor of the raiders' too."""
import numpy as np

from bm_kit_atlas import CELL, HALF
from bm_kit_timber import HONEY, lashing, post, put

# the bearer under every floor, from the eighth row under its walk line on
BEARER = (3.9, 3.1, 2.6, 2.6, 1.6, 0.6)


def bearers(frame, ground):
    """The long timber the boards are nailed to: it runs on in front of every post, so its rows are the same all
    along and only its grain is not."""
    for edge in ground.tops:
        columns = np.arange(edge.left - 2, edge.right + 2) % ground.width
        for down, tone in enumerate(BEARER):
            grain = frame.grain[edge.y + down, columns]
            rough = (np.where(grain > 0.6, 0.6, 0) - np.where(grain < -0.6, 0.8, 0)) * (0 < down < 4)
            row = edge.y + HALF + down
            frame.tones[row, columns], frame.wood[row, columns] = tone + rough, HONEY


def single_posts(ground):
    """The columns of ground one block wide that go all the way down."""
    whole = ground.used & (ground.solid.sum(0) == len(ground.solid) - ground.solid.argmax(0))
    narrow = [np.flatnonzero(whole[left:left + CELL]).size == CELL for left in range(0, ground.width, CELL)]
    fill = [left for left, is_whole in zip(range(0, ground.width, CELL), narrow) if is_whole]

    return [left for left in fill if left - CELL not in fill and left + CELL not in fill]


def stages(frame, ground):
    """Gives back what hangs under the boards."""
    seen = np.zeros(ground.solid.shape, bool)
    lefts = single_posts(ground)
    for left in lefts:
        top = int(ground.solid[:, left].argmax()) + HALF
        post(frame, (left, top, CELL, len(frame.tones) - top), 3.4)

    bearers(frame, ground)
    for edge in ground.undersides:
        columns = np.arange(edge.left, edge.right) % ground.width
        frame.tones[edge.y + 6:edge.y + 8, columns] = np.nan
        for x, way in ((edge.left, 1), (edge.right - 1, -1)):
            for i in range(5):
                tall = 2 - i // 3
                put(frame, edge.y + 6 + np.arange(tall), np.full(tall, x + way * i), np.array([2.6, 0.9])[:tall])

        rows = slice(edge.y - 5, edge.y + 8)
        seen[rows, columns] = ~np.isnan(frame.tones[rows, columns])

    for i, left in enumerate(lefts):
        if i % 2:
            lashing(frame, (left + 4, int(ground.solid[:, left].argmax()) + HALF - 1, 8, 5))

    return seen
