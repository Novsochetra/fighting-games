"""The water of the hoist's fall, for bm_scene_pass_fall.py: its threads, a row at a time, and what they do where they
meet a stone that stands out of the wall."""
from typing import NamedTuple

import numpy as np

from bm_kit_matter import ramp

WIDE, TURN, FRAMES, STEP = 13, 120, 12, 10
VEIL, WATER = np.array([150, 193, 201]), ramp('#8fbcc6', '#b4d6da', '#dcefed', '#f6fbf6')
# the stones it breaks on: (row, how far left of its middle, half as wide)
LEDGES = ((64, 1, 5), (127, -2, 4))
# how many rows its two halves take to come together again under one, and how high the drops go
JOINS, HOPS = 58, 6


class Thread(NamedTuple):
    middle: float
    swing: float
    phase: float
    wide: int
    # how many STEPs a frame, and how much of it has to be there to be seen
    pace: int
    least: float
    seed: int


THREADS = (Thread(5.0, 1.7, 0.0, 3, 1, 0.0, 3), Thread(6.2, 3.1, 2.4, 2, 2, 0.1, 5), Thread(7.4, 3.3, 4.4, 1, 2, 0.4, 8))


def over(out, row, column, colour, much):
    """A see-through colour laid on what is there."""
    if not (0 <= row < out.shape[0] and 0 <= column < out.shape[1]):
        return

    before = out[row, column]
    held = before[3] / 255 * (1 - much)
    whole = held + much
    out[row, column, :3] = (before[:3] * held + np.asarray(colour) * much) / max(whole, 1e-6)
    out[row, column, 3] = whole * 255


def flow(seed):
    """How much water comes, 0 to 1, along TURN rows of a thread that meet at their ends."""
    random, at = np.random.default_rng(seed), np.arange(TURN) / TURN * 2 * np.pi
    waves = sum(np.sin(at * turns + random.uniform(0, 6.3)) / turns ** 0.35 for turns in (2, 3, 5, 8, 13, 19))

    return (waves - waves.min()) / np.ptp(waves)


def parted(row):
    """How far apart a stone has thrown the water at a row under it: 0 where it runs as one."""
    under = [(row - top - 3, half) for top, _, half in LEDGES if row >= top]
    if not under or under[-1][0] > JOINS:
        return 0

    down, half = under[-1]

    # it falls straight at first, and finds its way back only lower down
    return (half - 0.5) * (0.5 + 0.5 * np.cos(np.pi * max(0, down) / JOINS))


def drawn(out, row, frame, left, apart=0.0):
    """One row of all three, `left` in the picture; where they are `apart`, the first goes to one side."""
    strip = row % TURN
    for i, thread in enumerate(THREADS):
        comes = flow(thread.seed)[(strip - thread.pace * STEP * frame) % TURN]
        if comes < thread.least:
            continue

        way = thread.middle + thread.swing * np.sin(strip / TURN * 2 * np.pi + thread.phase)
        first = round(left + way + (-1 if i == 0 else 1) * apart - thread.wide / 2)
        level = min(3, int(comes * 4))
        for side in range(thread.wide):
            # the widest has a soft edge on both its sides and its light in the middle
            edge = thread.wide == 3 and side != 1
            over(out, row, first + side, WATER[max(0, level - edge)], 0.42 + 0.14 * level - 0.14 * edge)

        if i == 0:
            for side in (-1, thread.wide):
                over(out, row, first + side, VEIL, 0.22)


def broken(out, frame, top, middle, half, seed):
    """Where it meets a stone: a bright line along its edge, and drops that hop off it and fall by its sides."""
    random = np.random.default_rng(seed)
    for x in range(middle - half, middle + half + 1):
        wet = 0.5 + 0.5 * np.sin(x * 1.9 + frame * np.pi / 3 + seed)
        over(out, top - 1, x, WATER[2 + (wet > 0.6)], 0.5 + 0.45 * wet)
        if wet > 0.72 and abs(x - middle) < half:
            over(out, top - 2, x, WATER[2], 0.7)

    for _ in range(11):
        side, high, begun = random.choice((-1, 1)) * random.uniform(0.3, 1), random.uniform(0.4, 1), random.integers(FRAMES)
        share = ((frame + begun) % FRAMES + 0.5) / FRAMES
        x, y = middle + side * (half + 4) * share, top - 2 - HOPS * high * 4 * share * (1 - share) + 9 * share ** 3
        over(out, round(y), round(x), WATER[3 if share < 0.45 else 2], 0.95 - 0.5 * share)
