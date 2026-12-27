"""Krut's crown and collar, drawn again on the enlarged head and trunk: whole tiers, even beads, and
an eye that shows its gold. Both parts are never turned by more than a bow, so these pixels are the
ones the game shows."""

import numpy as np

from pk_krut_pixels import ID, OUT

GOLD = np.array([ID[f'g{step}'] for step in range(7)])
RUST = np.array([ID[f'r{step}'] for step in range(8)])
MIDDLE = 19.0
# the crown's tiers from its point down: rows, half width there, ring or gold
TIERS = [(4, 1, 'gold'), (2, 2, 'gold'), (1, 2, 'ring'), (2, 3, 'gold'), (1, 3, 'ring'),
         (2, 4, 'gold'), (1, 4, 'ring'), (2, 6, 'gold'), (1, 6, 'ring'), (2, 8, 'gold')]
DOME = 18
COLLAR = np.array([(7, 3.4), (20, 9.4), (30, 13), (37, 14.4), (46, 9.6)])


def round_gold(shares):
    """A gold ring seen from the side: its light a little to his front, both ends in shade."""
    tone = 5.6 - np.abs(shares - 0.22) * np.where(shares < 0.22, 3.6, 3.4)
    return GOLD[np.clip(np.round(tone), 1, 6).astype(int)]


def crown(head):
    head[:DOME, 10:29] = 0
    row = 0
    for rows, half, kind in TIERS:
        columns = np.arange(int(MIDDLE - half), int(MIDDLE + half))
        shares = (columns + 0.5 - MIDDLE) / half
        ring = np.where(np.abs(shares) > 0.75, GOLD[1], RUST[1])
        for line in range(rows):
            head[row + line, columns] = ring if kind == 'ring' else round_gold(shares)
        row += rows
    dome(head)


def dome(head):
    columns = np.arange(11, 30)
    head[DOME, columns[2:-3]] = np.where(columns[2:-3] % 3 == 1, GOLD[2], GOLD[5])
    head[DOME + 1, columns[1:-1]] = round_gold((columns[1:-1] - 20) / 9)
    head[DOME + 2, columns] = round_gold((columns - 20) / 10)
    head[DOME + 3, columns[2:]] = RUST[1]
    band = np.arange(15, 31)
    head[DOME + 4, band] = GOLD[6]
    head[DOME + 5, band] = np.where(band % 4 == 2, RUST[4], GOLD[4])


def eye(head):
    head[28, 20:23] = GOLD[4], GOLD[6], GOLD[5]
    head[29, 20:23] = GOLD[2], GOLD[4], OUT


def plain_neck(head):
    """The painted neck ends in bits of the collar, which the trunk brings."""
    low = head[43:]
    rows, cols = np.nonzero(np.isin(low, GOLD))
    low[rows, cols] = np.where((rows * 2 + cols) % 5 < 2, RUST[4], RUST[2])


def along_collar(x, y):
    """How far each pixel lies along the collar and to which side of its middle, + below it."""
    best = np.full(x.shape, 1e9)
    walk, side, gone = np.zeros(x.shape), np.zeros(x.shape), 0
    for start, end in zip(COLLAR[:-1], COLLAR[1:]):
        step = end - start
        length = np.hypot(*step)
        way = step / length
        reach = np.clip((x - start[0]) * way[0] + (y - start[1]) * way[1], 0, length)
        dx, dy = x - start[0] - way[0] * reach, y - start[1] - way[1] * reach
        away = np.hypot(dx, dy)
        near = away < best
        walk = np.where(near, gone + reach, walk)
        side = np.where(near, np.where(way[0] * dy - way[1] * dx > 0, away, -away), side)
        best = np.where(near, away, best)
        gone += length
    return walk, side


def collar(trunk):
    y, x = np.indices(trunk.shape) + 0.5
    walk, side = along_collar(x, y)
    over = (side < -3) & (x > 9) & (x < 42) & (y < 13)
    trunk[over] = 0
    bead = np.floor(walk) % 4
    beads = np.select([bead == 0, bead == 1, bead == 2], [GOLD[4], GOLD[5], GOLD[3]], RUST[1])
    colour = np.select([side < -2, side < -1.1, side < 1.1, side < 2.1], [GOLD[3], GOLD[1], beads, GOLD[5]],
                       GOLD[2])
    band = (np.abs(side) < 3) & (trunk > 0) & (x > 6) & (x < 46)
    trunk[band] = colour[band]


def finish(parts):
    head = parts['head']['grid']
    crown(head)
    eye(head)
    plain_neck(head)
    collar(parts['trunk']['grid'])
