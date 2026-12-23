"""What the years did to a block of the fallen roof (bm_scene_pass_vault.py): the mason's courses still along it, its
corners broken off, its grain.
"""
import numpy as np

from bm_kit_matter import noise


def facing(solid, toward, deep=4):
    """How far a pixel lies on a face that looks `toward` (across, down): 1 on its very edge."""
    out = np.zeros(solid.shape)
    for step in range(1, deep + 1):
        moved = np.roll(solid, (-toward[1] * step, -toward[0] * step), (0, 1))
        out = np.maximum(out, np.where(solid & ~moved, 1 - (step - 1) / deep, 0))

    return out


def coursed(out, rows, columns, random):
    """The mason's mouldings along a block, on the line it lies on now: a roll between two grooves, and its beads."""
    spots = np.stack([columns - columns.mean(), rows - rows.mean()])
    _, _, axes = np.linalg.svd(spots @ spots.T)
    along, across = axes[0] @ spots, axes[1] @ spots
    across = across * (1 if axes[1][1] > 0 else -1)
    half = np.percentile(np.abs(across), 96)
    line = np.round(across - half * random.uniform(-0.35, 0.1)).astype(int)
    for offset, much in ((-3, -0.2), (-2, 0.16), (-1, 0.05), (0, -0.06), (1, -0.24), (2, 0.12), (6, -0.18), (7, 0.12)):
        mine = line == offset
        out.light[rows[mine], columns[mine]] += much

    bead = (line == -1) & (np.round(along).astype(int) % 5 == 0)
    out.light[rows[bead], columns[bead]] -= 0.2


def chipped(out, rows, columns, random):
    """Corners a block has lost: a small dark bite at its edge, a fresh pale face beside it, a crack or two in it."""
    solid = np.zeros(out.light.shape, bool)
    solid[rows, columns] = True
    edge = np.argwhere(solid & (facing(solid, (0, -1), 1) + facing(solid, (0, 1), 1) + facing(solid, (-1, 0), 1) + facing(solid, (1, 0), 1) > 0))
    for y, x in edge[random.permutation(len(edge))[:max(2, len(rows) // 110)]]:
        size = int(random.integers(2, 5))
        for down in range(-size, size + 1):
            for over in range(-size, size + 1):
                spot = y + down, x + over
                if abs(down) + abs(over) <= size and 0 <= spot[0] < solid.shape[0] and 0 <= spot[1] < solid.shape[1] and solid[spot]:
                    out.light[spot] = 0.1 if abs(down) + abs(over) < size - 1 else 0.62 if down + over > 0 else 0.3

    for _ in range(len(rows) // 330):
        at = int(random.integers(len(rows)))
        y, x, lean = rows[at], columns[at], random.choice((-1, 1))
        for step in range(int(random.integers(5, 12))):
            x += lean * int(random.integers(0, 2))
            y += 1
            if 0 <= y < solid.shape[0] and 1 <= x < solid.shape[1] and solid[y, x]:
                out.light[y, x], out.light[y, x - 1] = 0.12, max(out.light[y, x - 1], 0.5)


def grained(out, seed):
    """Sandstone is no plaster: worn in patches, pitted, and streaked where the rain ran."""
    tall, wide = out.light.shape
    patch = noise((wide, tall), (11, 7), seed) * 0.05 + noise((wide, tall), (4, 3), seed + 1) * 0.045
    pits = np.random.default_rng(seed + 2).random((tall, wide)) < 0.016
    out.light += patch
    out.light[pits] -= 0.15
    out.light[1:][pits[:-1]] += 0.09
