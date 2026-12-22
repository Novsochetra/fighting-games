"""The door of the eight-sided tower and what grows on its crown: a leaf arch, a lintel with a wave of leaves, ringed
colonettes, and the dark a candle is lit in. Called by sp_layers_west_raft.py.
"""
import numpy as np

from sp_zone_raft_tower import FRONT, LEFT, MOSS, RIGHT, SIZE, STONE, TIERS, VOID, Drawing, aged, cornice, mossed, openings, wall
from sp_zone_raft_tower_wear import weathered


def arch(out, top, foot, reach):
    """bricks within, a rope of leaves along its edge that curls up at each end, its shade on the wall behind"""
    tall = foot - top
    halves = [round(reach * np.sin(np.pi / 2 * ((i + 1) / tall) ** 0.72)) for i in range(tall)]
    for i, half in enumerate(halves):
        y = top + i
        out.shade(half + 1, y, 1.6)
        out.shade(half + 2, y + 1, 1.2)
        for dx in range(-half, half + 1):
            edge = half - abs(dx)
            leaf = (y + abs(dx)) % 3 == 0
            if edge < 3:
                out.put(dx, y, STONE, edge * 1.1 + leaf + (dx > 0) * 1.2)
            else:
                out.put(dx, y, FRONT, 1 + (i % 3 == 2) * 0.9 + (edge == 3) * 1.6)

    for side in (-1, 1):
        for up, out_by in enumerate((0, 1, 2, 2, 1)):
            for i in range(2):
                out.put(side * (reach + out_by - i), foot - 1 - up, STONE, (0.3 if side < 0 else 1.8) + i)


def lintel(out, top):
    for y in range(top, top + 6):
        for dx in range(-10, 11):
            stem = y == top + 3 + round(1.2 * np.sin(dx * 1.05))
            out.put(dx, y, STONE, 0 if y == top else 4 if y == top + 5 else 0.6 if stem else 2 + (dx > 6) * 0.8)


def doorway(out, top, foot):
    for y in range(top, foot):
        ring = (y - top) % 7 == 3
        for dx in range(-9, 10):
            if abs(dx) > 5:
                # round, so its middle is its lightest; a ring stands out of it
                turn = dx + 9 if dx < 0 else dx - 6
                out.put(dx, y, STONE, (0.8, 0.2, 1.6, 3)[turn] + (dx > 0) * 0.5 - ring * 0.6 + ((y - top) % 7 == 4) * 1.2)
            else:
                out.put(dx, y, VOID, 2 if y < top + 2 or dx < -3 else 0 if dx > 2 else 1)


def panel(out, box, ramp):
    # a plain sunk panel on each side of the body: shade under its head and down its sunward edge, light on its sill
    left, right, top, foot = box
    for dx in range(left, right + 1):
        out.shade(dx, top, 1.5)
        out.put(dx, foot, ramp, 0.3)

    for y in range(top, foot):
        out.shade(left, y, 1.2)
        out.shade(right, y, -0.9)


def crowned(out, rng):
    # a small tree has seeded on its broken crown, leaning out over the sunlit side
    for middle, across, count in ((-9, 4.6, 34), (6, 3.4, 16)):
        for dx, dy in np.clip(rng.normal(0, 1, (count, 2)), -1.5, 1.5):
            x, y = round(middle + dx * across), round(3 + dy * 1.6)
            for i in range(2):
                out.put(x + i, y, MOSS, 1 + dx * 0.8 + dy * 0.8 + (middle > 0))


def tower():
    out, rng = Drawing(SIZE), np.random.default_rng(6)
    for top, half, rows, tall in TIERS:
        wall(out, top + rows, top + rows + tall, half, rng)
        if rows:
            cornice(out, top, half, rows)

    for dx in range(-9, 10):
        out.put(dx, 1, LEFT if dx < -4 else FRONT if dx < 5 else RIGHT, 0)

    openings(out)
    panel(out, (-30, -21, 60, 84), LEFT)
    panel(out, (21, 30, 60, 84), RIGHT)
    aged(out, rng)
    weathered(out)
    arch(out, 50, 66, 15)
    lintel(out, 66)
    doorway(out, 72, SIZE[1])
    mossed(out, rng)
    crowned(out, rng)

    return out.picture()
