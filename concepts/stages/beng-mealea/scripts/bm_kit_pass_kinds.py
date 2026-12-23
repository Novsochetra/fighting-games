"""The ways a stone's face has worn: each gives what it adds to the face's tone, pixel by pixel. `stone`
knows where its pixels lie in it (bm_kit_pass_faces.py), `ragged` is the wall's own noise there."""
import numpy as np


def eaten(stone, ragged, random):
    """Eaten away along its bed, where the wet stands: a dark ragged hem with a last light over it."""
    x, y = stone.across()
    line = 0.45 + x * random.uniform(-0.35, 0.35) + ragged * 0.4

    return np.where(y > line, -1.0, np.where(y > line - 2.4 / stone.tall, 0.55, 0))


def scaled(stone, ragged, random):
    """A scale of the face has come off: its broken edge throws a thin shade on the fresh stone."""
    x, y = stone.across()
    side = random.choice((-1, 1))
    line = side * x * 0.7 + y * random.uniform(-0.5, 0.9) + ragged * 0.35 - random.uniform(-0.1, 0.35)

    return np.where(line > 0.16, 0.7, np.where(line > 0, -1.4, 0))


def two_toned(stone, ragged, random):
    """No long face is one flat tone: a whole side of it has weathered a step away from the rest."""
    x, y = stone.across()
    turn = random.uniform(0, 2 * np.pi)
    side = np.cos(turn) * x + np.sin(turn) * y + ragged * 0.5

    return np.where(side > random.uniform(-0.05, 0.45), random.choice((-0.95, 0.95)), 0)


def pocked(stone, ragged, random):
    out = np.zeros(len(stone.x))
    for _ in range(int(random.integers(2, 5))):
        if stone.wide < 9 or stone.tall < 9:
            break

        column, row = random.integers(3, stone.wide - 4), random.integers(3, stone.tall - 4)
        long = random.integers(1, 3)
        pit = (stone.y == row) & (stone.x >= column) & (stone.x <= column + long)
        lip = (stone.y == row + 1) & (stone.x >= column) & (stone.x <= column + long)
        out = np.where(pit, -2.0, np.where(lip, 0.9, out))

    return out
