"""What lives in the Cave and moves: a bat that hangs asleep till a hero comes near, then drops and
flies off; a few bats wheeling for ever round the shaft of day over the sump; roots let down
through the squeeze's roof."""
import numpy as np

from pd_hill_kit import picture_of
from pd_kit_cave import ROCK
from pd_zone_cave_day import ROOT
from pd_zone_cave_things import ASLEEP, FUR, WAKING

# a bat on the wing, facing right: wings up, then down
UP = ('1.......1', '11.....11', '.11.1.11.', '..12321..', '...232...', '....1....')
DOWN = ('...1.1...', '..12321..', '.1123211.', '11..2..11', '1.......1')
DROP = ('..1.1..', '.12321.', '1123211', '1.232.1', '..121..', '...1...')
SIZE = (13, 13)


def drawn(rows, at, out):
    for y, row in enumerate(rows):
        for x, mark in enumerate(row):
            if mark != '.':
                out[at[1] + y, at[0] + x] = (*FUR[int(mark)], 255)

    return out


def bat(frame):
    """One bat's frames, one size: asleep, stirring, let go, wings up, wings down."""
    out = np.zeros((SIZE[1], SIZE[0], 4))
    pose, at = ((ASLEEP, (3, 0)), (WAKING, (1, 0)), (DROP, (3, 3)), (UP, (2, 4)), (DOWN, (2, 5)))[frame]
    if frame < 2:
        out[0, 5] = out[0, 7] = (*FUR[0], 255)

    return picture_of(drawn(pose, at, out))


def flock(frame, frames=8):
    """Four bats round a ring of air, each on its own beat and height, wings beating."""
    width, height = 96, 44
    out = np.zeros((height, width, 4))
    for i, (wide, tall, lag, tilt) in enumerate(((40, 13, 0.0, 0.2), (34, 10, 0.31, -0.3), (44, 15, 0.55, 0.1),
                                                  (30, 9, 0.8, -0.1))):
        turn = (frame / frames + lag) * 2 * np.pi
        x = width / 2 + np.cos(turn) * wide - 4
        y = height / 2 + np.sin(turn) * tall + np.cos(turn) * wide * tilt * 0.2 - 3
        pose = UP if (frame + i) % 2 else DOWN
        drawn(pose, (int(round(np.clip(x, 0, width - 9))), int(round(np.clip(y, 0, height - 7)))), out)

    return picture_of(out)


# the bat that goes out by the great chamber's hole now and then: its place on each frame of the way
SKY_BAT = (100, 76)
SKY_FRAMES = 11


def sky_bat(frame):
    """Frame 0 is the empty air it rests on; on the others a bat comes up from the right under the hole
    and goes out through it, wings beating."""
    out = np.zeros((SKY_BAT[1], SKY_BAT[0], 4))
    if frame:
        share = (frame - 1) / (SKY_FRAMES - 2)
        x = 90 - 62 * share + 6 * np.sin(share * np.pi)
        y = 66 - 80 * share ** 1.15
        pose = UP if frame % 2 else DOWN
        for row, line in enumerate(pose):
            for column, mark in enumerate(line):
                at = (int(round(y)) + row, int(round(x)) - 4 + column)
                if mark != '.' and 0 <= at[0] < SKY_BAT[1] and 0 <= at[1] < SKY_BAT[0]:
                    out[at] = (*FUR[int(mark)], 255)

    return picture_of(out)


def roots(width, height, strands, seed):
    """Roots let down through a crack in the roof: a knot at the crack, fine ends that fray."""
    random = np.random.default_rng(seed)
    out = np.zeros((height, width, 4))
    for start, long in strands:
        out[0, max(start - 1, 0):start + 2] = (*ROCK[0], 255)
        at = float(start)
        for y in range(1, min(long, height)):
            at = np.clip(at + random.uniform(-0.55, 0.55), 0, width - 1)
            tone = 2 if y < long * 0.4 else 1 + (y % 5 == 0)
            out[y, int(round(at))] = (*ROOT[tone], 255)

    return picture_of(out)
