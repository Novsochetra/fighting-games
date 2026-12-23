"""Squared masonry, block by block: every stone is a box, painted as one stone with its own wear, so no joint
turns a corner and no two neighbours are lit alike. One block in three stands proud and takes the light along its
upper edge; the others meet in a tight dark joint."""
from dataclasses import dataclass

import numpy as np

from bm_kit_matter import noise


@dataclass
class Wall:
    """The tones of a wall, which stone every pixel is of, and the fields its wear is cut from, all as large as
    the picture."""
    tones: np.ndarray
    names: np.ndarray
    broad: np.ndarray
    small: np.ndarray
    bed: np.ndarray
    random: np.random.Generator


def wall_of(size, seed):
    width, height = size
    field = lambda lattice, by: noise((width, max(height, 32)), lattice, seed + by)[:height]

    return Wall(
        np.full((height, width), 0.3), np.full((height, width), -1), field((13, 8), 0), field((5, 3), 1), field((9, 2), 2), np.random.default_rng(seed),
    )


@dataclass(frozen=True)
class Place:
    """Where a block's pixels are in the wall, and in the block itself."""
    rows: np.ndarray
    columns: np.ndarray
    x: np.ndarray
    y: np.ndarray
    wide: int
    tall: int

    @property
    def across(self):
        return self.x / max(1, self.wide - 1) * 2 - 1

    @property
    def down(self):
        return self.y / max(1, self.tall - 1) * 2 - 1


def place_of(wall, box):
    left, top, wide, tall = box
    height, width = wall.tones.shape
    y, x = np.mgrid[0:tall, 0:wide]
    inside = (y + top >= 0) & (y + top < height)
    rows, columns = (y + top)[inside], ((x + left) % width)[inside]

    return Place(rows, columns, x[inside], y[inside], wide, tall)


def eaten(at, ragged, random):
    """Eaten away along its bed, a dark ragged hem with a last light over it."""
    line = 0.5 + at.across * random.uniform(-0.3, 0.3) + ragged * 0.4

    return np.where(at.down > line, -1.1, np.where(at.down > line - 2.4 / at.tall, 0.5, 0))


def scaled(at, ragged, random):
    """A scale of the face came off: its broken edge throws a thin shade on the fresh stone."""
    line = random.choice((-1, 1)) * at.across * 0.7 + at.down * random.uniform(-0.5, 0.9) + ragged * 0.35 - random.uniform(-0.1, 0.35)

    return np.where(line > 0.16, 0.8, np.where(line > 0, -1.2, 0))


def turned(at, ragged, random):
    """A whole side of a long face weathered a step away from the rest."""
    way = random.uniform(0, 2 * np.pi)
    side = np.cos(way) * at.across + np.sin(way) * at.down + ragged * 0.5

    return np.where(side > random.uniform(0, 0.5), random.choice((-0.9, 0.9)), 0)


def split(at, ragged, random):
    """A crack from the upper edge down, the lip on its right in the light."""
    line = random.uniform(-0.4, 0.4) * at.wide / 2 + at.wide / 2 + np.round(ragged * 1.2 + at.y * random.uniform(-0.35, 0.35))

    return np.select([at.x == np.round(line), at.x == np.round(line) + 1], [-2.6, 0.9], 0)


WEAR = (eaten, scaled, turned, split, turned)


def block(wall, box, look):
    """One stone. `look`: its `base` tone, how far `own` tones stray, the share that stand `proud`, how much
    `light` those take, and the share of worn faces (`wear`)."""
    random, at = wall.random, place_of(wall, box)
    spot = at.rows, at.columns
    wall.names[spot] = wall.names.max() + 1
    ragged = wall.small[spot] + wall.broad[spot] * 0.5
    level = wall.broad[spot] + wall.small[spot] * 0.45
    base = look['base'] + np.clip(random.normal(0, look['own']), -1, 1)
    face = base + np.select([level > 0.6, level < -0.7], [0.8, -0.8], 0)
    if at.wide > 10 and at.tall > 7 and random.random() < look['wear']:
        face = face + WEAR[random.integers(len(WEAR))](at, ragged, random)

    proud = random.random() < look['proud']
    whole = wall.bed[spot] + wall.small[spot] * 0.5 > -0.35
    lit = (at.y == 0) & (at.x > 0) & (at.x < at.wide - 2)
    face = np.where(lit & whole, base + (look['light'] if proud else 0.55), face)
    face = np.where((at.y == at.tall - 2) & (at.tall > 6), face - 0.9, face)
    joint = (at.x == at.wide - 1) | (at.y == at.tall - 1)
    corner = ((at.x == 0) | (at.x == at.wide - 2)) & (at.y == 0)
    tight = 0.4 if proud else random.choice((0.4, 1.3))
    wall.tones[spot] = np.where(joint, tight, np.where(corner, np.minimum(face, base) - 0.8, face))
    chipped(wall, at, random)


def chipped(wall, at, random):
    """A corner knocked off now and then, always aslant."""
    if at.wide < 9 or random.random() > 0.22:
        return

    deep, long = int(random.integers(2, 5)), int(random.integers(2, 6))
    right, low = random.random() < 0.5, random.random() < 0.6
    x = at.wide - 2 - at.x if right else at.x
    y = at.tall - 2 - at.y if low else at.y
    gone = (y >= 0) & (x >= 0) & (x < np.round(long * (1 - y / deep))) & (y < deep)
    edge = (y >= 0) & (x == np.round(long * (1 - y / deep))) & (y < deep)
    wall.tones[at.rows[gone], at.columns[gone]] = 0.7
    if not right:
        wall.tones[at.rows[edge], at.columns[edge]] += 0.9
