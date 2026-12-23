"""How the raiders put a crib together, wherever the road has one: logs laid up dark at the back, long baulks run
level past plain posts, a brace from the foot of one post to the head of the next, square ends only where a cross
timber rests on a baulk, rope at some joints, and one ragged opening on the stones behind."""
from dataclasses import dataclass

import numpy as np

from bm_kit_atlas import CELL
from bm_kit_timber import GREY, HONEY, baulk, brace, lashing, post, split
from bm_kit_timber_ends import butt

# the lowest baulk's row in the world, just over the ferns; how far apart the next ones lie
SILL, APART = 207, (22, 28)
# under a walk line: its boards and the bearer they are nailed to
HEAD = 14
BACK, FRONT, POST = 1.6, 3.1, 3.5


@dataclass(frozen=True)
class Run:
    """A stretch of solid crib: its first column, past its last, and the row of the walk line over each."""
    left: int
    right: int
    tops: np.ndarray

    def head(self, left, wide):
        """The first free row under the walk lines over some of its columns."""
        first = max(0, left - self.left)

        return int(self.tops[first:max(first + 1, left - self.left + wide)].max()) + HEAD


def runs_of(ground):
    """The stretches that are solid from their walk line down, wider than a post; the bed of the water is none."""
    tops = ground.solid.argmax(0)
    whole = ground.used & (ground.solid.sum(0) == len(ground.solid) - tops) & (tops > 0) & (tops + ground.skip < SILL - 16)
    edges = np.flatnonzero(np.diff(np.r_[False, whole, False].astype(int)))

    return [Run(left, right, tops[left:right]) for left, right in edges.reshape(-1, 2) if right - left > CELL]


def rails_of(run, ground, random):
    """The rows of its baulks, from the sill up, and where each begins and ends: under the stairs it stops where
    a tread is in its way."""
    out, row = [], SILL - ground.skip
    while row > run.tops.min() + HEAD + 4:
        free = np.flatnonzero(run.tops + HEAD <= row)
        out.append((row, run.left + free[0], run.left + free[-1] + 1))
        row -= int(random.integers(*APART))

    return out


def posts_of(run, random):
    """Uneven bays between them, the last close to the end of the crib, where it meets its neighbour."""
    out, at = [], run.right - 15
    while at > run.left + 14:
        out.append((at, int(random.integers(10, 14))))
        at -= int(random.integers(37, 51))

    return [(run.left + 4, 10), *out[::-1]]


def laid_up(frame, ground):
    """The logs behind, with an old grey one here and there."""
    top = 0
    while top < len(frame.tones):
        tall = int(frame.random.integers(8, 13))
        baulk(frame, (0, top, ground.width, tall), BACK)
        for _ in range(3):
            left, long = int(frame.random.integers(ground.width)), int(frame.random.integers(34, 80))
            baulk(frame, (left, top, long, tall), *((BACK + 0.6, GREY) if frame.random.random() < 0.5 else (BACK + 0.4, HONEY)))

        top += tall


def opened(frame, box):
    """A bay where no log was laid: what is behind shows, but for the broken ends that reach into it."""
    left, top, wide, tall = box
    random = frame.random
    for row in range(tall):
        short = [int(random.integers(0, 4)) if row % 4 else 0 for _ in 'lr']
        columns = np.arange(left + short[0], left + wide - short[1]) % frame.tones.shape[1]
        frame.tones[top + row, columns] = np.nan


def built(frame, ground, run):
    random = frame.random
    rails, posts = rails_of(run, ground, random), posts_of(run, random)
    bays = [(left + wide, following) for (left, wide), (following, _) in zip(posts, posts[1:])]
    if len(rails) > 1 and bays:
        inside = max(bays, key=lambda bay: bay[1] - bay[0])
        opened(frame, (inside[0], rails[1][0] + 9, inside[1] - inside[0], rails[0][0] - rails[1][0] - 9))

    for i, (row, left, right) in enumerate(rails):
        baulk(frame, (left, row, right - left, 10 if i == 0 else 8), FRONT, HONEY, 'l')
        split(frame, (left + int(random.integers(4, max(5, right - left - 20))), row + 4), int(random.integers(9, 17)))

    braced(frame, run, rails, bays)
    for left, wide in posts:
        for row, first, last in rails[::2]:
            if first < left - 9 and last > left + wide and random.random() < 0.7:
                butt(frame, (left - 9, row - 8, 9, 8))

        top = run.head(left, wide)
        post(frame, (left, top, wide, len(frame.tones) - top), POST)

    for i, (left, wide) in enumerate(posts):
        over = [row for row, *_ in rails if row > run.head(left, wide) + 6]
        if over and i % 2 != len(posts) % 2:
            lashing(frame, (left, over[-1] + 1, wide, 7))


def braced(frame, run, rails, bays):
    """One brace in every second bay, let into the sill at its foot and under the head of the post at its top."""
    for i, (left, right) in enumerate(bays):
        head = run.head(right - 6, 6) + 4
        if (i + len(bays)) % 2 and rails[0][0] - head > 30 and right - left > 22:
            brace(frame, (left, rails[0][0] - 1), (right, head + 6), 5)


def crib(frame, ground):
    laid_up(frame, ground)
    for run in runs_of(ground):
        built(frame, ground, run)
