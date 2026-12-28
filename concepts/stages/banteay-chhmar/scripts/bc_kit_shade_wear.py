"""What hands and time cut into the stones of a pile, in steps of their own tones: the holes they were
lifted by, the chisel's strokes, cracks."""
import numpy as np


def drilled(tones, pile_, share, seed):
    """The round holes the builders drilled to lift a stone, two or three in a row, lit on their lower lip."""
    random = np.random.default_rng(seed)
    height, width = tones.shape
    out = tones.copy()
    for stone in pile_['stones']:
        if min(stone.wide, stone.tall * 1.6) < 20 or random.random() > share:
            continue
        x, y = stone.x - stone.wide * random.uniform(0.1, 0.25), stone.y + random.uniform(-0.2, 0.2) * stone.tall
        for i in range(int(random.integers(2, 4))):
            column, row = int(x + i * stone.wide * 0.22), int(y)
            for dy, dx, step in ((0, 0, -3.6), (0, 1, -3.0), (1, 0, -2.8), (1, 1, -2.0), (2, 0, 0.9), (2, 1, 1.3), (1, 2, 0.8)):
                out[(row + dy) % height, (column + dx) % width] += step

    return out


def cracked(tones, pile_, share, seed):
    """A crack through some stones, in from the top edge, light along its right side."""
    random = np.random.default_rng(seed)
    height, width = tones.shape
    out = tones.copy()
    for one in random.permutation(len(pile_['stones']))[:int(share * len(pile_['stones']))]:
        stone = pile_['stones'][one]
        x, y, lean = stone.x + random.uniform(-0.3, 0.3) * stone.wide, stone.y - stone.tall / 2 + 1, random.choice((-1, 1))
        for _ in range(int(random.uniform(0.35, 0.9) * stone.tall)):
            row, column = int(y) % height, int(x) % width
            if pile_['owner'][row, column] != one:
                break
            out[row, column] -= 2.2
            out[row, (column + 1) % width] += 0.7
            x += random.choice((0, 0, lean, lean, -lean * 0.5))
            y += 1

    return out


def tooled(tones, laid, share, seed):
    """Fresh cut faces keep the chisel's marks: short slanting strokes in uneven rows."""
    random = np.random.default_rng(seed)
    height, width = tones.shape
    out = tones.copy()
    for one, stone in enumerate(laid['stones']):
        if random.random() > share:
            continue
        for _ in range(int(stone.wide * stone.tall / 34)):
            x, y = int(stone.x + random.uniform(-0.42, 0.42) * stone.wide), int(stone.y + random.uniform(-0.3, 0.3) * stone.tall)
            for step in range(int(random.integers(2, 4))):
                row, column = (y + step) % height, (x - step) % width
                if laid['owner'][row, column] == one:
                    out[row, column] -= 0.9

    return out
