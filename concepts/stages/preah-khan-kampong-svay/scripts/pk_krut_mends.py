"""Krut's parts put right after they are cut: what the cut carried over from a neighbour (bits of the
collar on the far shoulder, half a belt under the chest), the belt and the sash drawn whole, the
fingers of his open hand, and a flat sole."""

import numpy as np

from pk_krut_pixels import ID, OUT

GOLD = [ID[f'g{step}'] for step in range(7)]
RUST = [ID[f'r{step}'] for step in range(8)]
# digits are the rust ramp; the outline shuts the clear columns between the fingers
OPEN_HAND = ['...45665.....', '..4566665....', '..45666665...', '.345666666...', '.3456666655..',
             '.34566666.55.', '.34565656.355', '.24.56.56..35', '.24.56.56...2', '.13.45.45...1',
             '.1..45.34....', '....34.3.....', '....1..1.....', '....1..1.....']


def plain_shoulder(grid):
    """The far upper arm above its band: one muscle in the shade, round at the top."""
    rows, cols = np.indices(grid.shape)
    top = rows < 14
    grid[top] = 0
    x, y = cols - 5.0, rows - 6.5
    body = top & (np.hypot(x / 5.0, y / 7.5) <= 1) | top & (rows > 6) & (np.abs(x) < 4.6)
    tone = 3 + np.round((x - 1) * 0.28 - np.abs(y + 1) * 0.12).astype(int)
    grid[body] = np.array(RUST)[np.clip(tone, 1, 4)][body]


def waistless(grid):
    """The chest ends in the belt's upper edge, which the kilt brings: flesh there instead."""
    low = np.indices(grid.shape)[0] >= 35
    gold = np.isin(grid, GOLD) | (grid == OUT)
    grid[low & gold] = RUST[2]


def belt(grid):
    """The painted belt is broken off left of its buckle: a whole one, round like the crown's rings."""
    for x in range(9, 28):
        top = 1 + round((x - 9) * 0.12)
        share = (x - 20) / 11
        tone = 5 - round(abs(share) * 3)
        grid[:top, x] = 0
        grid[top:top + 4, x] = (GOLD[max(tone, 1)], GOLD[max(tone - (x % 3 == 0) * 2, 1)],
                                GOLD[max(tone - 1, 1)], RUST[0])


def folds(grid):
    """The sash is one flat slab: its cloth falls in folds."""
    rows, cols = np.nonzero((grid == RUST[6]) & (np.indices(grid.shape)[0] < 29))
    fold = np.array([RUST[6], RUST[5], RUST[4], RUST[5]])
    grid[rows, cols] = fold[(cols + rows // 14) % 4]


def flat_sole(grid):
    grid[9:] = 0
    grid[8, 2:29] = np.where(grid[8, 2:29] > 0, grid[8, 2:29], GOLD[0])


def finial(head):
    """The gold leaf behind the crown, a splinter one pixel wide in the painting."""
    leaf = {16: (8,), 17: (8, 9), 18: (8, 9), 19: (7, 8, 9), 20: (7, 8, 9, 10), 21: (7, 8, 9, 10, 11),
            22: (7, 8, 9, 10, 11, 12)}
    for row, columns in leaf.items():
        for place, column in enumerate(columns):
            head[row, column] = GOLD[min(2 + 2 * place, 5)] if place < 3 else GOLD[3]


def mend(parts):
    plain_shoulder(parts['far_upper']['grid'])
    waistless(parts['trunk']['grid'])
    belt(parts['kilt']['grid'])
    folds(parts['sash']['grid'])
    flat_sole(parts['far_foot']['grid'])
    finial(parts['head']['grid'])
    hand = np.array([[0 if mark == '.' else RUST[int(mark)] for mark in row] for row in OPEN_HAND])
    foot = parts['far_foot']
    foot['pivot'] = foot['pivot'][0], foot['pivot'][1] - 1
    parts['open_hand'] = {**parts['open_hand'], 'grid': hand, 'pivot': (5, 0)}
